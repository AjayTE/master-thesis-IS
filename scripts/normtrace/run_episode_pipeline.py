#!/usr/bin/env python3
"""Run the deterministic NormTrace baseline for one episode."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from normtrace.pipeline import run_baseline_pipeline


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--episode-dir", required=True, help="Directory containing episode.json, claims.json, evidence.jsonl and changes.json")
    parser.add_argument("--source-jsonl", required=True, help="Flattened GitHub collector discussion_records.jsonl")
    parser.add_argument("--output-dir", required=True, help="Directory for immutable run outputs")
    parser.add_argument("--repository", default="httpwg/http-core")
    parser.add_argument("--collection-id", default=None)
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--git-inventory-json", default=None, help="Optional selected Git commit inventory JSON")
    parser.add_argument("--git-patches-dir", default=None, help="Optional directory containing the inventory patch files")
    parser.add_argument("--git-revision", default=None)
    args = parser.parse_args()

    manifest = run_baseline_pipeline(
        episode_dir=args.episode_dir,
        source_jsonl=args.source_jsonl,
        output_dir=args.output_dir,
        repository=args.repository,
        collection_id=args.collection_id,
        top_k=args.top_k,
        git_inventory_json=args.git_inventory_json,
        git_patches_dir=args.git_patches_dir,
        git_revision=args.git_revision,
    )
    print(json.dumps({
        "run_id": manifest["run_id"],
        "episode_id": manifest["episode_id"],
        "summary": manifest["summary"],
        "manifest_path": str(Path(args.output_dir) / "run_manifest.json"),
        "git_history": manifest["summary"]["git_history"],
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
