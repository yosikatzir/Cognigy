#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import argparse
import sys


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cognigy_repo.client import CognigyClient
from cognigy_repo.config import Config
from cognigy_repo.importer import backup_before_upload, upsert_project_resource


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Upload a Cognigy JSON resource after taking a snapshot backup."
    )
    parser.add_argument(
        "resource_type",
        choices=["ai_agent", "flow", "endpoint", "lexicon"],
        help="Type of exported resource document.",
    )
    parser.add_argument("path", type=Path, help="Path to the exported JSON document.")
    args = parser.parse_args()

    config = Config.from_env()
    client = CognigyClient(config)
    backup = backup_before_upload(client, config, f"{args.resource_type}-{args.path.stem}")
    resource_id, created = upsert_project_resource(client, config, args.resource_type, args.path)

    print(f"Backup downloaded to {backup['zip_path']}")
    if created:
        print(f"Created {args.resource_type} with id {resource_id}")
    else:
        print(f"Updated {args.resource_type} with id {resource_id}")


if __name__ == "__main__":
    main()

