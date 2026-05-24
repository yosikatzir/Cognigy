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
from cognigy_repo.importer import backup_before_upload, upload_intents_csv


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Import intents from CSV after taking a snapshot backup."
    )
    parser.add_argument("flow_id", help="Target Cognigy Flow ID.")
    parser.add_argument("csv_path", type=Path, help="Path to the CSV file to import.")
    parser.add_argument(
        "--locale-id",
        help="Locale ID to use for the import. Falls back to COGNIGY_DEFAULT_LOCALE_ID if omitted.",
    )
    parser.add_argument(
        "--mode",
        default="skip",
        help="Import mode forwarded to Cognigy. Default: skip.",
    )
    args = parser.parse_args()

    config = Config.from_env()
    locale_id = args.locale_id or config.default_locale_id
    if not locale_id:
        raise RuntimeError("Provide --locale-id or set COGNIGY_DEFAULT_LOCALE_ID in .env.")

    client = CognigyClient(config)
    backup = backup_before_upload(client, config, f"intents-csv-{args.flow_id}")
    task = upload_intents_csv(client, args.flow_id, args.csv_path, locale_id, args.mode)

    print(f"Backup downloaded to {backup['zip_path']}")
    print(f"Intent import task completed with status {task['status']}")


if __name__ == "__main__":
    main()

