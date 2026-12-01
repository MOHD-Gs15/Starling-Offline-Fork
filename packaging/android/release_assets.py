#!/usr/bin/env python3
"""Require every architecture APK before creating the release's shared assets."""
import argparse
from pathlib import Path

from build_apk import ROOT, TARGETS, zip_folder


def prepare(folder, version, visuals, abis=None):
    version = version.removeprefix("v")
    required = list(abis) if abis else list(TARGETS)
    missing = [abi for abi in required if not (folder / f"starling-{version}-{abi}.apk").is_file()]
    if missing:
        raise ValueError("Missing release APKs: " + ", ".join(missing))
    zip_folder(visuals, folder / "StarlingVisuals.zip")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--output", type=Path, default=ROOT / "target/android")
    parser.add_argument("--abis", default="", help="Comma-separated ABIs to require (default: every one)")
    args = parser.parse_args()
    try:
        prepare(args.output, args.version, ROOT / "packaging/shaderpacks/starling-visuals",
                [abi for abi in args.abis.split(",") if abi])
    except ValueError as error:
        parser.exit(1, str(error) + "\n")
