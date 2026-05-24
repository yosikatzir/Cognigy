from __future__ import annotations

from pathlib import Path
from datetime import datetime, timezone
import json
import re
from typing import Any


META_KEYS = {
    "_id",
    "createdAt",
    "lastChanged",
    "createdBy",
    "lastChangedBy",
    "feedbackReport",
    "isTrainingOutOfDate",
    "intentTrainGroupReference",
    "referenceId",
    "hash",
}


def timestamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def slugify(value: str, max_length: int = 64) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    cleaned = cleaned or "unnamed"
    return cleaned[:max_length].rstrip("-")


def file_key(name: str, resource_id: str) -> str:
    return f"{slugify(name)}__{resource_id}"


def ensure_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_json(path: Path, payload: Any) -> None:
    ensure_dir(path.parent)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def pick_fields(payload: dict[str, Any], fields: list[str]) -> dict[str, Any]:
    return {field: payload[field] for field in fields if field in payload and payload[field] is not None}

