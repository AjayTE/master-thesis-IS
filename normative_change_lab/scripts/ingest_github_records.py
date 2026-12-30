#!/usr/bin/env python3
"""Normalize flattened GitHub collector JSONL into provenance-preserving source records."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.github_ingest import ingest_github_jsonl


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Original discussion_records.jsonl")
    parser.add_argument("--output", required=True, help="Normalized source-record JSONL")
    parser.add_argument("--episode-id", required=True, help="Stable episode identifier, e.g. HTTP-001")
    parser.add_argument("--repository", default="httpwg/http-core")
    parser.add_argument("--collection-id", default=None)
    parser.add_argument("--manifest", default=None, help="Optional JSON manifest output path")
    args = parser.parse_args()

    manifest = ingest_github_jsonl(
        args.input,
        args.output,
        episode_id=args.episode_id,
        repository=args.repository,
        collection_id=args.collection_id,
        manifest_path=args.manifest,
    )
    print(json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
