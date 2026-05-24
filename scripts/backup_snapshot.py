#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import argparse
import sys


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cognigy_repo.backup import create_snapshot_backup
from cognigy_repo.client import CognigyClient
from cognigy_repo.config import Config


def main() -> None:
    parser = argparse.ArgumentParser(description="Create and download a Cognigy snapshot backup.")
    parser.add_argument("--label", default="manual-backup", help="Human-readable label for the snapshot.")
    args = parser.parse_args()

    config = Config.from_env()
    client = CognigyClient(config)
    backup = create_snapshot_backup(client, config, args.label)

    print(f"Snapshot backup downloaded to {backup['zip_path']}")
    print(f"Snapshot metadata written to {backup['metadata_path']}")


if __name__ == "__main__":
    main()

