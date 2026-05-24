from __future__ import annotations

from pathlib import Path
from typing import Any

from cognigy_repo.client import CognigyClient
from cognigy_repo.config import Config, REPO_ROOT
from cognigy_repo.utils import ensure_dir, slugify, timestamp, write_json


def _find_snapshot_by_name(client: CognigyClient, config: Config, name: str) -> dict[str, Any]:
    snapshots = client.get_all(
        "/v2.0/snapshots",
        params={"projectId": config.project_id, "filter": name},
    )
    exact = [snapshot for snapshot in snapshots if snapshot.get("name") == name]
    if not exact:
        raise RuntimeError(f"Could not find snapshot '{name}' after creation.")
    return max(exact, key=lambda item: item.get("createdAt", 0))


def _list_project_snapshots(client: CognigyClient, config: Config) -> list[dict[str, Any]]:
    return client.get_all(
        "/v2.0/snapshots",
        params={"projectId": config.project_id},
        page_size=100,
    )


def _delete_snapshot(client: CognigyClient, snapshot_id: str) -> None:
    task = client.request("DELETE", f"/v2.0/snapshots/{snapshot_id}")
    client.wait_for_task(task["_id"])


def _prune_oldest_automated_snapshot(client: CognigyClient, config: Config) -> dict[str, Any] | None:
    snapshots = _list_project_snapshots(client, config)
    automated = [
        snapshot
        for snapshot in snapshots
        if str(snapshot.get("name", "")).startswith("pre-upload-")
    ]
    if not automated:
        return None

    oldest = min(automated, key=lambda item: item.get("createdAt", 0))
    _delete_snapshot(client, oldest["_id"])
    return oldest


def create_snapshot_backup(client: CognigyClient, config: Config, label: str) -> dict[str, Any]:
    snapshot_name = f"pre-upload-{slugify(label, 32)}-{timestamp()}"
    description = f"Automated backup before upload: {label}"

    snapshot_task_payload = {
        "name": snapshot_name,
        "description": description,
        "projectId": config.project_id,
    }

    while True:
        task = client.post("/v2.0/snapshots", json=snapshot_task_payload)
        try:
            client.wait_for_task(task["_id"])
            break
        except RuntimeError as error:
            message = str(error)
            if "Limit of allowed Snapshots" not in message:
                raise

            pruned = _prune_oldest_automated_snapshot(client, config)
            if not pruned:
                raise RuntimeError(
                    f"{message} Automatic pruning could not continue because no old "
                    "pre-upload snapshots were available to delete."
                ) from error

    snapshot = _find_snapshot_by_name(client, config, snapshot_name)

    package_task = client.post(f"/v2.0/snapshots/{snapshot['_id']}/package")
    client.wait_for_task(package_task["_id"])

    download_link = client.post(
        f"/v2.0/snapshots/{snapshot['_id']}/downloadlink",
        json={"projectId": config.project_id},
    )

    snapshots_dir = ensure_dir(REPO_ROOT / "snapshots")
    zip_path = snapshots_dir / f"{snapshot_name}.zip"
    metadata_path = snapshots_dir / f"{snapshot_name}.json"

    client.download_file(download_link["downloadLink"], zip_path)
    write_json(
        metadata_path,
        {
            "label": label,
            "snapshot": snapshot,
            "downloadedFile": str(zip_path),
        },
    )

    return {
        "snapshot": snapshot,
        "zip_path": zip_path,
        "metadata_path": metadata_path,
    }
