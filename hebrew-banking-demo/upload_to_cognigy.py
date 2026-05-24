#!/usr/bin/env python3
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse
import argparse
import json
import os
import re
import secrets
import time

import requests


REPO_ROOT = Path(__file__).resolve().parents[1]
DEMO_DIR = Path(__file__).resolve().parent
FLOW_BASE_NAME = "Hebrew Mock Banking Demo"
ENDPOINT_BASE_NAME = "Hebrew_Banking_Demo"
FLOW_DESCRIPTION = "Self contained Hebrew mock banking demo for text and voice user testing."


@dataclass(frozen=True)
class Config:
    base_url: str
    api_key: str
    project_id: str
    default_locale_id: str | None
    timeout_seconds: int
    poll_interval_seconds: float
    max_wait_seconds: int


class CognigyApiError(RuntimeError):
    def __init__(self, status_code: int, message: str) -> None:
        super().__init__(message)
        self.status_code = status_code


class CognigyClient:
    def __init__(self, config: Config) -> None:
        self.config = config
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json", "X-API-Key": config.api_key})

    def url(self, path: str) -> str:
        if path.startswith(("https://", "http://")):
            return path
        return f"{self.config.base_url}{path}"

    def request(self, method: str, path: str, **kwargs: Any) -> Any:
        response = self.session.request(method, self.url(path), timeout=self.config.timeout_seconds, **kwargs)
        if not response.ok:
            try:
                payload: Any = response.json()
            except ValueError:
                payload = response.text
            raise CognigyApiError(
                response.status_code,
                f"{method.upper()} {self.url(path)} failed with status {response.status_code}: {payload}",
            )
        if kwargs.get("stream"):
            return response
        if response.status_code == 204 or not response.text:
            return None
        if "application/json" in response.headers.get("Content-Type", "") or response.text[:1] in "{[":
            return response.json()
        return response.text

    def get(self, path: str, **kwargs: Any) -> Any:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> Any:
        return self.request("POST", path, **kwargs)

    def patch(self, path: str, **kwargs: Any) -> Any:
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> Any:
        return self.request("DELETE", path, **kwargs)

    def get_all(self, path: str, params: dict[str, Any] | None = None, page_size: int = 100) -> list[dict[str, Any]]:
        collected: list[dict[str, Any]] = []
        base_params = dict(params or {})
        skip = int(base_params.pop("skip", 0))
        next_cursor: str | None = None
        while True:
            current = dict(base_params)
            current["limit"] = min(page_size, int(current.get("limit", page_size)))
            if next_cursor:
                current["next"] = next_cursor
            else:
                current["skip"] = skip
            data = self.get(path, params=current)
            if isinstance(data, list):
                collected.extend(data)
                if len(data) < current["limit"]:
                    return collected
                skip += current["limit"]
                continue
            items = data.get("items", [])
            collected.extend(items)
            next_cursor = data.get("nextCursor")
            if next_cursor:
                continue
            if len(items) < current["limit"]:
                return collected
            skip += current["limit"]

    def wait_for_task(self, task_id: str) -> dict[str, Any]:
        started = time.time()
        while True:
            task = self.get(f"/v2.0/tasks/{task_id}")
            status = task.get("status")
            if status == "done":
                return task
            if status in {"error", "cancelled"}:
                reason = task.get("failReason") or task.get("message") or "No failure reason was provided."
                raise RuntimeError(f"Task {task_id} failed with status {status}: {reason}")
            if time.time() - started > self.config.max_wait_seconds:
                raise TimeoutError(f"Task {task_id} did not complete within {self.config.max_wait_seconds} seconds.")
            time.sleep(self.config.poll_interval_seconds)

    def download_file(self, url: str, output_path: Path) -> None:
        response = self.session.get(url, stream=True, timeout=self.config.timeout_seconds, headers={"Accept": "*/*"})
        if response.status_code == 401:
            response.close()
            response = self.session.get(self.url_with_api_key(url), stream=True, timeout=self.config.timeout_seconds, headers={"Accept": "*/*"})
        if not response.ok:
            raise CognigyApiError(response.status_code, f"Download failed with status {response.status_code}: {response.text}")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("wb") as handle:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    handle.write(chunk)

    def url_with_api_key(self, url: str) -> str:
        parsed = urlparse(url)
        query = dict(parse_qsl(parsed.query, keep_blank_values=True))
        query.setdefault("api_key", self.config.api_key)
        return urlunparse(parsed._replace(query=urlencode(query)))


def load_env() -> None:
    env_path = REPO_ROOT / ".env"
    if not env_path.exists():
        return
    for raw in env_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        os.environ.setdefault(key.strip(), value)


def config_from_env() -> Config:
    load_env()

    def required(name: str) -> str:
        value = os.getenv(name, "").strip()
        if not value:
            raise RuntimeError(f"Missing {name}. Populate {REPO_ROOT / '.env'} before uploading.")
        return value

    return Config(
        base_url=required("COGNIGY_BASE_URL").rstrip("/"),
        api_key=required("COGNIGY_API_KEY"),
        project_id=required("COGNIGY_PROJECT_ID"),
        default_locale_id=os.getenv("COGNIGY_DEFAULT_LOCALE_ID", "").strip() or None,
        timeout_seconds=int(os.getenv("COGNIGY_TIMEOUT_SECONDS", "60")),
        poll_interval_seconds=float(os.getenv("COGNIGY_POLL_INTERVAL_SECONDS", "3")),
        max_wait_seconds=int(os.getenv("COGNIGY_MAX_WAIT_SECONDS", "900")),
    )


def timestamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def slugify(value: str, max_length: int = 48) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")[:max_length].strip("-") or "upload"


def list_project_snapshots(client: CognigyClient, config: Config) -> list[dict[str, Any]]:
    return client.get_all("/v2.0/snapshots", params={"projectId": config.project_id}, page_size=100)


def prune_oldest_automated_snapshot(client: CognigyClient, config: Config) -> dict[str, Any] | None:
    automated = [item for item in list_project_snapshots(client, config) if str(item.get("name", "")).startswith("pre-upload-")]
    if not automated:
        return None
    oldest = min(automated, key=lambda item: item.get("createdAt", 0))
    task = client.delete(f"/v2.0/snapshots/{oldest['_id']}")
    if task and task.get("_id"):
        client.wait_for_task(task["_id"])
    return oldest


def create_backup(client: CognigyClient, config: Config, label: str) -> dict[str, Any]:
    snapshot_name = f"pre-upload-{slugify(label, 32)}-{timestamp()}"
    payload = {
        "name": snapshot_name,
        "description": f"Automated backup before upload: {label}",
        "projectId": config.project_id,
    }
    while True:
        task = client.post("/v2.0/snapshots", json=payload)
        try:
            client.wait_for_task(task["_id"])
            break
        except RuntimeError as error:
            if "Limit of allowed Snapshots" not in str(error):
                raise
            if not prune_oldest_automated_snapshot(client, config):
                raise

    snapshots = client.get_all("/v2.0/snapshots", params={"projectId": config.project_id, "filter": snapshot_name})
    exact = [item for item in snapshots if item.get("name") == snapshot_name]
    if not exact:
        raise RuntimeError(f"Could not find created snapshot {snapshot_name}.")
    snapshot = max(exact, key=lambda item: item.get("createdAt", 0))

    package_task = client.post(f"/v2.0/snapshots/{snapshot['_id']}/package")
    client.wait_for_task(package_task["_id"])
    link = client.post(f"/v2.0/snapshots/{snapshot['_id']}/downloadlink", json={"projectId": config.project_id})

    zip_path = REPO_ROOT / "snapshots" / f"{snapshot_name}.zip"
    metadata_path = REPO_ROOT / "snapshots" / f"{snapshot_name}.json"
    client.download_file(link["downloadLink"], zip_path)
    metadata_path.write_text(
        json.dumps({"label": label, "snapshot": snapshot, "downloadedFile": str(zip_path)}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return {"snapshot": snapshot, "zip_path": str(zip_path), "metadata_path": str(metadata_path)}


def exact_name(items: list[dict[str, Any]], name: str) -> dict[str, Any] | None:
    matches = [item for item in items if item.get("name") == name]
    return matches[0] if matches else None


def unique_name(client: CognigyClient, config: Config, path: str, base_name: str) -> str:
    items = client.get_all(path, params={"projectId": config.project_id, "filter": base_name})
    if not exact_name(items, base_name):
        return base_name
    for index in range(2, 100):
        candidate = f"{base_name} {index}" if " " in base_name else f"{base_name}_{index}"
        items = client.get_all(path, params={"projectId": config.project_id, "filter": candidate})
        if not exact_name(items, candidate):
            return candidate
    raise RuntimeError(f"Could not find available name for {base_name}.")


def code_node_config(source: str) -> dict[str, Any]:
    return {"code": source.strip(), "hasError": False, "transpiled": ""}


def node_payload(node_type: str, label: str, config: dict[str, Any] | None = None) -> dict[str, Any]:
    return {
        "type": node_type,
        "extension": "@cognigy/basic-nodes",
        "label": label,
        "comment": "",
        "commentColor": "",
        "isEntryPoint": False,
        "isDisabled": False,
        "config": config or {},
        "mock": {"isEnabled": False, "code": ""},
    }


def create_flow(client: CognigyClient, config: Config, name: str) -> dict[str, Any]:
    return client.post(
        "/v2.0/flows",
        json={
            "name": name,
            "description": FLOW_DESCRIPTION,
            "context": {},
            "attachedFlows": [],
            "attachedLexicons": [],
            "img": "",
            "projectId": config.project_id,
        },
    )


def add_code_runtime_node(client: CognigyClient, flow: dict[str, Any]) -> dict[str, Any]:
    source = (DEMO_DIR / "cognigy-code-node.js").read_text(encoding="utf-8")
    nodes = client.get_all(f"/v2.0/flows/{flow['_id']}/chart/nodes")
    start = next((node for node in nodes if node.get("type") == "start"), None)
    if not start:
        raise RuntimeError(f"Could not find Start node for Flow {flow['_id']}.")
    payload = node_payload("code", "Bank Demo Runtime", code_node_config(source))
    payload["target"] = start["_id"]
    payload["mode"] = "append"
    return client.post(f"/v2.0/flows/{flow['_id']}/chart/nodes", json=payload)


def endpoint_template(flow: dict[str, Any], endpoint_name: str, config: Config) -> dict[str, Any]:
    locale_id = config.default_locale_id or ""
    token = secrets.token_hex(32)
    return {
        "channel": "webchat3",
        "flowId": flow["referenceId"],
        "customIcon": "",
        "entrypoint": config.project_id,
        "settings": {
            "colors": {
                "primaryColor": "#0057B8",
                "secondaryColor": "#102033",
                "chatInterfaceColor": "#FFFFFF",
                "botMessageColor": "#FFFFFF",
                "userMessageColor": "#E7F0FF",
                "textLinkColor": "#0057B8",
            },
            "layout": {
                "title": "דמו בנקאי בעברית",
                "logoUrl": "",
                "useOtherAgentLogo": False,
                "botAvatarName": "הבנקאי הדיגיטלי",
                "botLogoUrl": "",
                "agentAvatarName": "",
                "agentLogoUrl": "",
                "inputAutogrowMaxRows": 5,
                "enableInputCollation": False,
                "enablePersistentMenu": False,
                "persistentMenu": {"title": "", "menuItems": []},
                "inputCollationTimeout": 1000,
                "dynamicImageAspectRatio": False,
                "disableInputAutocomplete": False,
                "enableGenericHTMLStyling": True,
                "disableHtmlContentSanitization": False,
                "disableUrlButtonSanitization": False,
                "watermark": "default",
                "watermarkText": "Powered by Cognigy.AI",
                "watermarkUrl": "",
                "disableBotOutputBorder": False,
                "botOutputMaxWidthPercentage": 78,
                "chatWindowWidth": 460,
                "iconUrl": "",
                "iconAnimation": "none",
                "iconAnimationInterval": 5,
                "iconAnimationSpeed": 1,
            },
            "behavior": {
                "enableAIAgentNotice": False,
                "AIAgentNoticeText": "",
                "enableCollectMetadata": False,
                "enableTypingIndicator": True,
                "inputPlaceholder": "אפשר לכתוב למשל: מה היתרה שלי?",
                "enableSTT": True,
                "enableTTS": True,
                "focusInputAfterPostback": False,
                "enableConnectionStatusIndicator": False,
                "messageDelay": 350,
                "collateStreamedOutputs": False,
                "progressiveMessageRendering": False,
                "enableScrollButton": True,
                "renderMarkdown": True,
                "scrollingBehavior": "alwaysScroll",
            },
            "startBehavior": {
                "startBehavior": "none",
                "getStartedButtonText": "התחלה",
                "getStartedPayload": "GET_STARTED",
                "getStartedText": "שלום",
                "getStartedData": {},
            },
            "fileStorageSettings": {
                "enabled": False,
                "dropzoneText": "Drop to attach",
                "storageProvider": "azure",
                "awsConnection": "",
                "azureConnection": "",
                "googleCloudConnection": "",
            },
            "businessHours": {"enabled": False, "text": "", "timeZone": "Asia/Jerusalem", "times": [], "mode": "inform", "title": ""},
            "unreadMessages": {"enableIndicator": False, "enableBadge": False, "enablePreview": False, "enableSound": False},
            "homeScreen": {
                "enabled": True,
                "welcomeText": "שלום, אני הבנקאי הדיגיטלי. איך אפשר לעזור?",
                "background": {"imageUrl": "", "color": ""},
                "startConversationButtonText": "התחלת שיחה",
                "previousConversations": {"enabled": False, "headline": "", "subHeadline": ""},
            },
        },
        "handoverSettings": {},
        "translationSettings": {},
        "foreignId": "",
        "URLToken": token,
        "name": endpoint_name,
        "active": True,
        "nluConnectorId": "cognigy",
        "localeId": locale_id,
        "useContactProfiles": False,
        "useAnalytics": True,
        "storeDataPayload": True,
        "useConversations": True,
        "maskLogging": False,
        "maskIPAddress": False,
        "maskAnalytics": False,
        "useDashbotAnalytics": False,
        "dashbotApikey": "",
        "dashbotPlatform": "webchat",
        "disableInputSanitization": False,
        "disableSkipUriTags": False,
        "transformer": {},
        "fileStorageSettings": {},
        "sipConnectivityInfo": {},
        "webrtcWidgetConfig": {"webchatBundleUrl": ""},
        "enableMocking": False,
        "webrtcClient": False,
        "overrideSnapshotConnections": False,
    }


def create_endpoint(client: CognigyClient, config: Config, flow: dict[str, Any], endpoint_name: str) -> dict[str, Any]:
    payload = endpoint_template(flow, endpoint_name, config)
    payload["projectId"] = config.project_id
    return client.post("/v2.0/endpoints", json=payload)


def likely_webchat_url(config: Config, endpoint: dict[str, Any]) -> str:
    token = endpoint.get("URLToken") or endpoint.get("urlToken") or ""
    parsed = urlparse(config.base_url)
    host = parsed.netloc
    if host.startswith("api-"):
        webchat_host = "webchat-" + host[4:]
    elif host.startswith("api."):
        webchat_host = "webchat." + host[4:]
    else:
        webchat_host = host.replace("api", "webchat", 1)
    return f"{parsed.scheme}://{webchat_host}/v3/{token}"


def write_upload_result(result: dict[str, Any]) -> Path:
    output = DEMO_DIR / "upload-result.json"
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description="Upload the Hebrew mock banking demo Flow to Cognigy.")
    parser.add_argument("--no-endpoint", action="store_true", help="Create only the Flow and skip Webchat endpoint creation.")
    parser.add_argument("--endpoint-for-flow-id", help="Create a Webchat endpoint for an existing Flow _id and skip Flow creation.")
    args = parser.parse_args()

    config = config_from_env()
    client = CognigyClient(config)

    backup = create_backup(client, config, "hebrew-banking-demo-upload")
    if args.endpoint_for_flow_id:
        flow = client.get(f"/v2.0/flows/{args.endpoint_for_flow_id}")
        nodes = client.get_all(f"/v2.0/flows/{flow['_id']}/chart/nodes")
        runtime_node = next((node for node in nodes if node.get("label") == "Bank Demo Runtime"), {"label": "Bank Demo Runtime", "_id": None, "referenceId": None})
    else:
        flow_name = unique_name(client, config, "/v2.0/flows", FLOW_BASE_NAME)
        flow = create_flow(client, config, flow_name)
        runtime_node = add_code_runtime_node(client, flow)

    endpoint = None
    webchat_url = None
    if not args.no_endpoint:
        endpoint_name = unique_name(client, config, "/v2.0/endpoints", ENDPOINT_BASE_NAME)
        endpoint = create_endpoint(client, config, flow, endpoint_name)
        webchat_url = likely_webchat_url(config, endpoint)

    result = {
        "uploadedAt": timestamp(),
        "backup": backup,
        "flow": {"name": flow["name"], "_id": flow["_id"], "referenceId": flow["referenceId"]},
        "runtimeNode": {"label": runtime_node.get("label"), "_id": runtime_node.get("_id"), "referenceId": runtime_node.get("referenceId")},
        "endpoint": None if endpoint is None else {"name": endpoint["name"], "_id": endpoint["_id"], "URLToken": endpoint.get("URLToken"), "flowId": endpoint.get("flowId")},
        "webchatUrl": webchat_url,
    }
    output_path = write_upload_result(result)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"Saved upload result to {output_path}")


if __name__ == "__main__":
    main()
