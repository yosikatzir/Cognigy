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
from cognigy_repo.importer import backup_before_upload, upload_package


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Upload a Cognigy package ZIP after taking a snapshot backup."
    )
    parser.add_argument("package_path", type=Path, help="Path to the package ZIP file.")
    parser.add_argument(
        "--manifest",
        type=Path,
        help="Path to the package manifest JSON. Defaults to the sibling .manifest.json file.",
    )
    parser.add_argument(
        "--no-merge",
        action="store_true",
        help="Upload the package without calling the merge endpoint.",
    )
    args = parser.parse_args()

    config = Config.from_env()
    client = CognigyClient(config)
    backup = backup_before_upload(client, config, f"package-{args.package_path.stem}")
    result = upload_package(
        client,
        args.package_path,
        merge=not args.no_merge,
        manifest_path=args.manifest,
    )

    print(f"Backup downloaded to {backup['zip_path']}")
    print(f"Package upload finished with task status {result['uploadTask']['status']}")
    if "mergeTask" in result:
        print(f"Package merge finished with task status {result['mergeTask']['status']}")


if __name__ == "__main__":
    main()
