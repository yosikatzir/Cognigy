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
from cognigy_repo.importer import backup_before_upload, upsert_intent_document


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Upload a single exported intent JSON file after taking a snapshot backup."
    )
    parser.add_argument("path", type=Path, help="Path to an exported intent JSON file.")
    args = parser.parse_args()

    config = Config.from_env()
    client = CognigyClient(config)
    backup = backup_before_upload(client, config, f"intent-{args.path.stem}")
    intent_id = upsert_intent_document(client, config, args.path)

    print(f"Backup downloaded to {backup['zip_path']}")
    print(f"Uploaded intent with id {intent_id}")


if __name__ == "__main__":
    main()

