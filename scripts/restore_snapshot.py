#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import argparse
import json
import sys
import time
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cognigy_repo.backup import create_snapshot_backup
from cognigy_repo.client import CognigyClient
from cognigy_repo.config import Config


def list_project_snapshots(client: CognigyClient, config: Config) -> list[dict[str, Any]]:
    return client.get_all(
        "/v2.0/snapshots",
        params={"projectId": config.project_id},
        page_size=100,
    )


def resolve_snapshot_input(snapshot_path: Path) -> tuple[Path, dict[str, Any] | None]:
    if not snapshot_path.exists():
        raise FileNotFoundError(f"Snapshot input does not exist: {snapshot_path}")

    if snapshot_path.suffix.lower() != ".json":
        return snapshot_path, None

    metadata = json.loads(snapshot_path.read_text())
    downloaded = metadata.get("downloadedFile")
    if not downloaded:
        raise ValueError(
            f"Snapshot metadata file does not contain 'downloadedFile': {snapshot_path}"
        )

    zip_path = Path(downloaded)
    if not zip_path.exists():
        raise FileNotFoundError(
            f"Snapshot file referenced by metadata does not exist: {zip_path}"
        )

    return zip_path, metadata


def find_uploaded_snapshot(
    client: CognigyClient,
    config: Config,
    existing_ids: set[str],
    started_at: int,
    metadata: dict[str, Any] | None,
) -> dict[str, Any]:
    snapshots = list_project_snapshots(client, config)

    new_candidates = [
        item
        for item in snapshots
        if item.get("_id") not in existing_ids and int(item.get("createdAt", 0)) >= started_at - 5
    ]
    if new_candidates:
        return max(new_candidates, key=lambda item: item.get("createdAt", 0))

    metadata_name = ((metadata or {}).get("snapshot") or {}).get("name")
    if metadata_name:
        named = [item for item in snapshots if item.get("name") == metadata_name]
        if named:
            return max(named, key=lambda item: item.get("createdAt", 0))

    raise RuntimeError(
        "Upload finished, but the newly uploaded snapshot could not be identified in the project."
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Upload a local Cognigy snapshot package and restore it into the configured project."
    )
    parser.add_argument(
        "snapshot_path",
        type=Path,
        help="Path to a local snapshot package (.zip/.csnap) or its sibling metadata .json file.",
    )
    parser.add_argument(
        "--skip-backup",
        action="store_true",
        help="Do not create a fresh pre-restore backup snapshot before restoring.",
    )
    args = parser.parse_args()

    config = Config.from_env()
    client = CognigyClient(config)

    local_snapshot_path, metadata = resolve_snapshot_input(args.snapshot_path)

    backup = None
    if not args.skip_backup:
        backup = create_snapshot_backup(client, config, f"restore-{local_snapshot_path.stem}")

    existing_snapshot_ids = {item["_id"] for item in list_project_snapshots(client, config)}
    upload_started_at = int(time.time())

    upload_task = client.upload_file(
        "/v2.0/snapshots/upload",
        local_snapshot_path,
        {"projectId": config.project_id},
    )
    client.wait_for_task(upload_task["_id"])

    uploaded_snapshot = find_uploaded_snapshot(
        client,
        config,
        existing_snapshot_ids,
        upload_started_at,
        metadata,
    )

    restore_task = client.post(
        f"/v2.0/snapshots/{uploaded_snapshot['_id']}/restore",
        json={"projectId": config.project_id},
    )
    client.wait_for_task(restore_task["_id"])

    if backup:
        print(f"Pre-restore backup downloaded to {backup['zip_path']}")
    print(f"Uploaded snapshot package: {local_snapshot_path}")
    print(f"Uploaded snapshot id: {uploaded_snapshot['_id']}")
    print(f"Uploaded snapshot name: {uploaded_snapshot.get('name')}")
    print(f"Restore task finished with status done")


if __name__ == "__main__":
    main()
