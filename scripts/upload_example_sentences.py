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
from cognigy_repo.importer import backup_before_upload, upsert_example_sentences_document


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Upload example sentences from an exported JSON file after taking a snapshot backup."
    )
    parser.add_argument("path", type=Path, help="Path to an exported example sentences JSON file.")
    args = parser.parse_args()

    config = Config.from_env()
    client = CognigyClient(config)
    backup = backup_before_upload(client, config, f"example-sentences-{args.path.stem}")
    changed = upsert_example_sentences_document(client, config, args.path)

    print(f"Backup downloaded to {backup['zip_path']}")
    print(f"Upserted {changed} example sentences")


if __name__ == "__main__":
    main()

