from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os


REPO_ROOT = Path(__file__).resolve().parents[2]


def load_env_file(path: Path | None = None) -> None:
    env_path = path or REPO_ROOT / ".env"
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()

        if value and value[0] == value[-1] and value[0] in {'"', "'"}:
            value = value[1:-1]

        os.environ.setdefault(key, value)


@dataclass(frozen=True)
class Config:
    base_url: str
    api_key: str
    project_id: str
    timeout_seconds: int
    poll_interval_seconds: float
    max_wait_seconds: int
    default_locale_id: str | None = None

    @classmethod
    def from_env(cls) -> "Config":
        load_env_file()

        def required(name: str) -> str:
            value = os.getenv(name, "").strip()
            if not value:
                raise RuntimeError(
                    f"Missing required environment variable '{name}'. "
                    f"Populate it in {REPO_ROOT / '.env'} first."
                )
            return value

        return cls(
            base_url=required("COGNIGY_BASE_URL").rstrip("/"),
            api_key=required("COGNIGY_API_KEY"),
            project_id=required("COGNIGY_PROJECT_ID"),
            timeout_seconds=int(os.getenv("COGNIGY_TIMEOUT_SECONDS", "60")),
            poll_interval_seconds=float(os.getenv("COGNIGY_POLL_INTERVAL_SECONDS", "3")),
            max_wait_seconds=int(os.getenv("COGNIGY_MAX_WAIT_SECONDS", "900")),
            default_locale_id=os.getenv("COGNIGY_DEFAULT_LOCALE_ID", "").strip() or None,
        )

    @property
    def headers(self) -> dict[str, str]:
        return {
            "Accept": "application/json",
            "X-API-Key": self.api_key,
        }

