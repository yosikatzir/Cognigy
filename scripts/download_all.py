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
from cognigy_repo.exporter import Exporter


def main() -> None:
    parser = argparse.ArgumentParser(description="Download Cognigy resources into local folders.")
    parser.add_argument(
        "--skip-packages",
        action="store_true",
        help="Skip per-resource package ZIP exports and only download JSON/metadata.",
    )
    args = parser.parse_args()

    config = Config.from_env()
    client = CognigyClient(config)
    exporter = Exporter(client, config)
    exporter.export_all(include_packages=not args.skip_packages)

    print("Downloaded Cognigy resources into the repository folders.")


if __name__ == "__main__":
    main()

