"""Validate an episode JSON file against the Pydantic schema."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from pydantic import ValidationError
from src.schemas.traceability import TraceabilityEpisode

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json_file", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.json_file.read_text(encoding="utf-8"))
        episode = TraceabilityEpisode.model_validate(payload)
    except (OSError, json.JSONDecodeError, ValidationError, ValueError) as exc:
        print(f"VALIDATION FAILED\n{exc}")
        return 1
    print(f"VALIDATION PASSED: {episode.episode_id}")
    print(f"Issues: {len(episode.issues)} | Relationships: {len(episode.relationships)} | Evidence: {len(episode.evidence)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
