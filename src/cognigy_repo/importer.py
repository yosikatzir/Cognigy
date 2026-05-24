from __future__ import annotations

from pathlib import Path
from typing import Any

from cognigy_repo.backup import create_snapshot_backup
from cognigy_repo.client import CognigyApiError, CognigyClient
from cognigy_repo.config import Config
from cognigy_repo.utils import read_json


def _exact_name_match(items: list[dict[str, Any]], name: str) -> dict[str, Any] | None:
    exact = [item for item in items if item.get("name") == name]
    if not exact:
        return None
    if len(exact) > 1:
        raise RuntimeError(f"Multiple remote resources matched the name '{name}'. Resolve the ambiguity manually.")
    return exact[0]


def _remote_or_none(client: CognigyClient, path: str) -> dict[str, Any] | None:
    try:
        return client.get(path)
    except CognigyApiError as exc:
        if exc.status_code == 404:
            return None
        raise


def _resolve_project_resource_id(
    client: CognigyClient,
    config: Config,
    list_path: str,
    detail_path_template: str,
    resource_id: str | None,
    resource_name: str,
    extra_params: dict[str, Any] | None = None,
) -> str | None:
    if resource_id:
        remote = _remote_or_none(client, detail_path_template.format(resource_id=resource_id))
        if remote:
            return remote["_id"]

    params = {"projectId": config.project_id, "filter": resource_name}
    if extra_params:
        params.update(extra_params)

    match = _exact_name_match(client.get_all(list_path, params=params), resource_name)
    return match["_id"] if match else None


def backup_before_upload(client: CognigyClient, config: Config, label: str) -> dict[str, Any]:
    return create_snapshot_backup(client, config, label)


def upsert_project_resource(
    client: CognigyClient,
    config: Config,
    resource_type: str,
    document_path: Path,
) -> tuple[str, dict[str, Any] | None]:
    document = read_json(document_path)
    resource = document["resource"]
    payload = dict(document["uploadPayload"])
    name = document["resourceName"]
    resource_id = document.get("resourceId")

    if resource_type == "ai_agent":
        remote_id = _resolve_project_resource_id(
            client,
            config,
            "/v2.0/aiagents",
            "/v2.0/aiagents/{resource_id}",
            resource_id,
            name,
        )
        if remote_id:
            client.patch(f"/v2.0/aiagents/{remote_id}", json=payload)
            return remote_id, None

        payload["projectId"] = config.project_id
        created = client.post("/v2.0/aiagents", json=payload)
        return created["_id"], created

    if resource_type == "flow":
        remote_id = _resolve_project_resource_id(
            client,
            config,
            "/v2.0/flows",
            "/v2.0/flows/{resource_id}",
            resource_id,
            name,
        )
        if remote_id:
            client.patch(f"/v2.0/flows/{remote_id}", json=payload)
            return remote_id, None

        payload["projectId"] = config.project_id
        created = client.post("/v2.0/flows", json=payload)
        return created["_id"], created

    if resource_type == "endpoint":
        remote_id = _resolve_project_resource_id(
            client,
            config,
            "/v2.0/endpoints",
            "/v2.0/endpoints/{resource_id}",
            resource_id,
            name,
        )
        if remote_id:
            client.patch(f"/v2.0/endpoints/{remote_id}", json=payload)
            return remote_id, None

        payload["projectId"] = config.project_id
        created = client.post("/v2.0/endpoints", json=payload)
        return created["_id"], created

    if resource_type == "lexicon":
        remote_id = _resolve_project_resource_id(
            client,
            config,
            "/v2.0/lexicons",
            "/v2.0/lexicons/{resource_id}",
            resource_id,
            name,
        )
        if remote_id:
            client.patch(f"/v2.0/lexicons/{remote_id}", json=payload)
        else:
            payload["projectId"] = config.project_id
            created = client.post("/v2.0/lexicons", json=payload)
            remote_id = created["_id"]

        existing_entries = client.get_all(
            f"/v2.0/lexicons/{remote_id}/entries",
            params={"projectId": config.project_id},
        )
        entries_by_id = {entry["_id"]: entry for entry in existing_entries}
        entries_by_name = {entry["mainKeyphrase"]: entry for entry in existing_entries}

        for entry in document.get("entries", []):
            entry_payload = dict(entry["uploadPayload"])
            entry_id = entry.get("resourceId")
            existing = entries_by_id.get(entry_id) or entries_by_name.get(entry_payload["mainKeyphrase"])

            if existing:
                client.patch(
                    f"/v2.0/lexicons/{remote_id}/entries/{existing['_id']}",
                    json=entry_payload,
                )
            else:
                client.post(f"/v2.0/lexicons/{remote_id}/entries", json=entry_payload)

        return remote_id, None

    raise RuntimeError(f"Unsupported resource type '{resource_type}'.")


def _resolve_flow_id(client: CognigyClient, config: Config, flow_ref: dict[str, Any]) -> str:
    flow_id = _resolve_project_resource_id(
        client,
        config,
        "/v2.0/flows",
        "/v2.0/flows/{resource_id}",
        flow_ref.get("_id"),
        flow_ref["name"],
    )
    if not flow_id:
        raise RuntimeError(f"Flow '{flow_ref['name']}' does not exist in the target project.")
    return flow_id


def _resolve_intent_id(client: CognigyClient, flow_id: str, intent_ref: dict[str, Any]) -> str | None:
    if intent_ref.get("_id"):
        remote = _remote_or_none(client, f"/v2.0/flows/{flow_id}/intents/{intent_ref['_id']}")
        if remote:
            return remote["_id"]

    intents = client.get_all(f"/v2.0/flows/{flow_id}/intents", params={"filter": intent_ref["name"]})
    match = _exact_name_match(intents, intent_ref["name"])
    return match["_id"] if match else None


def upsert_intent_document(client: CognigyClient, config: Config, document_path: Path) -> str:
    document = read_json(document_path)
    flow_id = _resolve_flow_id(client, config, document["flow"])
    payload = dict(document["uploadPayload"])

    remote_id = _resolve_intent_id(client, flow_id, document["resource"])
    if remote_id:
        client.patch(f"/v2.0/flows/{flow_id}/intents/{remote_id}", json=payload)
        return remote_id

    created = client.post(f"/v2.0/flows/{flow_id}/intents", json=payload)
    return created["_id"]


def upsert_example_sentences_document(client: CognigyClient, config: Config, document_path: Path) -> int:
    document = read_json(document_path)
    flow_id = _resolve_flow_id(client, config, document["flow"])
    intent_id = _resolve_intent_id(client, flow_id, document["intent"])

    if not intent_id:
        raise RuntimeError(
            f"Intent '{document['intent']['name']}' does not exist in Flow '{document['flow']['name']}'."
        )

    existing_sentences = client.get_all(f"/v2.0/flows/{flow_id}/intents/{intent_id}/sentences")
    by_id = {sentence["_id"]: sentence for sentence in existing_sentences}
    by_text = {sentence["text"]: sentence for sentence in existing_sentences}

    changed = 0
    for sentence in document["sentences"]:
        payload = dict(sentence["uploadPayload"])
        existing = by_id.get(sentence.get("resourceId")) or by_text.get(payload["text"])

        if existing:
            client.patch(
                f"/v2.0/flows/{flow_id}/intents/{intent_id}/sentences/{existing['_id']}",
                json=payload,
            )
        else:
            client.post(f"/v2.0/flows/{flow_id}/intents/{intent_id}/sentences", json=payload)
        changed += 1

    return changed


def upload_intents_csv(
    client: CognigyClient,
    flow_id: str,
    csv_path: Path,
    locale_id: str,
    mode: str,
) -> dict[str, Any]:
    task = client.upload_file(
        f"/v2.0/flows/{flow_id}/intents/import",
        csv_path,
        {"localeId": locale_id, "mode": mode},
    )
    return client.wait_for_task(task["_id"])


def upload_package(
    client: CognigyClient,
    package_path: Path,
    merge: bool = True,
    manifest_path: Path | None = None,
) -> dict[str, Any]:
    task = client.upload_file(
        "/v2.0/packages/upload",
        package_path,
        {"projectId": client.config.project_id},
    )
    upload_task = client.wait_for_task(task["_id"])

    if not merge:
        return {"uploadTask": upload_task}

    manifest = read_json(manifest_path or package_path.with_suffix(".manifest.json"))
    package_name = manifest["packageName"]
    packages = client.get_all(
        "/v2.0/packages",
        params={"projectId": client.config.project_id, "filter": package_name},
    )
    match = _exact_name_match(packages, package_name)
    if not match:
        raise RuntimeError(
            f"Package '{package_name}' was uploaded but could not be resolved for merge. "
            "Retry with --no-merge and resolve it manually in Cognigy."
        )

    merge_task = client.post(
        f"/v2.0/packages/{match['_id']}/merge",
        json={"resourceIds": manifest["rootResourceIds"]},
    )
    merged = client.wait_for_task(merge_task["_id"])
    return {"uploadTask": upload_task, "mergeTask": merged, "package": match}

