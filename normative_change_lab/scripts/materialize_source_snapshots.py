#!/usr/bin/env python3
"""Materialize one or more source snapshot JSON files into a collection directory."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from normtrace.snapshot_materializer import materialize_source_snapshots


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--snapshot", action="append", required=True,
        help="Snapshot JSON input; pass more than once for linked partial collections.",
    )
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    manifest = materialize_source_snapshots(args.snapshot, args.output_dir)
    print(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
