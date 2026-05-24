from __future__ import annotations

from pathlib import Path
import mimetypes
import time
from typing import Any
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

import requests

from cognigy_repo.config import Config


class CognigyApiError(RuntimeError):
    def __init__(self, status_code: int, message: str) -> None:
        super().__init__(message)
        self.status_code = status_code


class CognigyClient:
    def __init__(self, config: Config) -> None:
        self.config = config
        self.session = requests.Session()
        self.session.headers.update(config.headers)

    def _url(self, path: str) -> str:
        if path.startswith("http://") or path.startswith("https://"):
            return path
        return f"{self.config.base_url}{path}"

    def request(self, method: str, path: str, **kwargs: Any) -> Any:
        response = self.session.request(
            method=method,
            url=self._url(path),
            timeout=self.config.timeout_seconds,
            **kwargs,
        )

        if not response.ok:
            try:
                payload = response.json()
            except ValueError:
                payload = response.text

            raise CognigyApiError(
                response.status_code,
                f"Cognigy API request failed: {method.upper()} {self._url(path)}\n"
                f"Status: {response.status_code}\n"
                f"Response: {payload}",
            )

        if kwargs.get("stream"):
            return response

        if response.status_code == 204 or not response.text:
            return None

        content_type = response.headers.get("Content-Type", "")
        if "application/json" in content_type or response.text[:1] in {"{", "["}:
            return response.json()

        return response.text

    def get(self, path: str, **kwargs: Any) -> Any:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> Any:
        return self.request("POST", path, **kwargs)

    def patch(self, path: str, **kwargs: Any) -> Any:
        return self.request("PATCH", path, **kwargs)

    def get_all(self, path: str, params: dict[str, Any] | None = None, page_size: int = 100) -> list[dict[str, Any]]:
        collected: list[dict[str, Any]] = []
        base_params = dict(params or {})
        skip = int(base_params.pop("skip", 0))
        next_cursor: str | None = None

        while True:
            current_params = dict(base_params)
            current_params["limit"] = min(page_size, int(current_params.get("limit", page_size)))

            if next_cursor:
                current_params["next"] = next_cursor
            else:
                current_params["skip"] = skip

            data = self.get(path, params=current_params)

            if isinstance(data, list):
                collected.extend(data)
                if len(data) < current_params["limit"]:
                    break
                skip += current_params["limit"]
                continue

            items = data.get("items", [])
            collected.extend(items)

            next_cursor = data.get("nextCursor")
            if next_cursor:
                continue

            if len(items) < current_params["limit"]:
                break

            skip += current_params["limit"]
            if not items:
                break

        return collected

    def wait_for_task(self, task_id: str) -> dict[str, Any]:
        started = time.time()

        while True:
            task = self.get(f"/v2.0/tasks/{task_id}")
            status = task.get("status")

            if status == "done":
                return task

            if status in {"error", "cancelled"}:
                reason = task.get("failReason") or task.get("message") or "No failure reason was provided."
                raise RuntimeError(f"Task {task_id} failed with status '{status}': {reason}")

            if time.time() - started > self.config.max_wait_seconds:
                raise TimeoutError(
                    f"Task {task_id} did not finish within {self.config.max_wait_seconds} seconds."
                )

            time.sleep(self.config.poll_interval_seconds)

    def download_file(self, url: str, output_path: Path) -> Path:
        response = self.session.get(
            url,
            stream=True,
            timeout=self.config.timeout_seconds,
            headers={"Accept": "*/*", "X-API-Key": self.config.api_key},
        )

        if response.status_code == 401:
            response.close()
            retry_url = self._url_with_api_key(url)
            response = self.session.get(
                retry_url,
                stream=True,
                timeout=self.config.timeout_seconds,
                headers={"Accept": "*/*", "X-API-Key": self.config.api_key},
            )

        if not response.ok:
            try:
                payload = response.json()
            except ValueError:
                payload = response.text

            raise CognigyApiError(
                response.status_code,
                f"Cognigy file download failed: {self._sanitize_url(response.url)}\n"
                f"Status: {response.status_code}\n"
                f"Response: {payload}",
            )

        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open("wb") as handle:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    handle.write(chunk)

        return output_path

    def _url_with_api_key(self, url: str) -> str:
        parsed = urlparse(url)
        query = dict(parse_qsl(parsed.query, keep_blank_values=True))
        query.setdefault("api_key", self.config.api_key)
        return urlunparse(parsed._replace(query=urlencode(query)))

    @staticmethod
    def _sanitize_url(url: str) -> str:
        parsed = urlparse(url)
        query = []
        for key, value in parse_qsl(parsed.query, keep_blank_values=True):
            if key == "api_key":
                query.append((key, "***"))
            else:
                query.append((key, value))
        return urlunparse(parsed._replace(query=urlencode(query)))

    def upload_file(self, path: str, file_path: Path, form_data: dict[str, Any]) -> Any:
        mime_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
        with file_path.open("rb") as handle:
            files = {"file": (file_path.name, handle, mime_type)}
            return self.post(path, data=form_data, files=files)
