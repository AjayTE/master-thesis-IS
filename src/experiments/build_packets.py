"""Build evidence-rich and relationship-masked packets from acquired source records.

The packet builder intentionally refuses missing or summary-only content. Review
Condition B manually because automatic masking can remove useful text or miss
unusual cross-references.
"""
from __future__ import annotations
import argparse
import copy
import json
import re
from pathlib import Path
from typing import Any

RELATION_KEYS = {
    "explicit_relationships", "relationships", "linked_issues", "parent_issue",
    "parent_issue_id", "fixes", "closes", "resolved_by", "cross_references",
    "issue_number", "pull_request_number", "linked_issue_numbers", "gold_links",
    "ground_truth", "known_relationships", "evidence_relationships"
}
PATTERNS = [
    (re.compile(r"https?://github\.com/[^\s)]+/(issues|pull)/\d+", re.I), "[REDACTED_GITHUB_RECORD_URL]"),
    (re.compile(r"\b(?:fix(?:es|ed)?|close[sd]?|resolve[sd]?|split\s+from)\s+#\d+\b", re.I), "[REDACTED_EXPLICIT_RELATIONSHIP]"),
    (re.compile(r"(?<![A-Za-z0-9])#\d+\b"), "[REDACTED_RECORD_REFERENCE]"),
]

def mask_text(text: str) -> str:
    for pattern, replacement in PATTERNS:
        text = pattern.sub(replacement, text)
    return text

def strip_relationship_fields(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: strip_relationship_fields(item) for key, item in value.items() if key.lower() not in RELATION_KEYS}
    if isinstance(value, list):
        return [strip_relationship_fields(item) for item in value]
    if isinstance(value, str):
        return mask_text(value)
    return value

def load_packet(path: Path) -> dict[str, Any]:
    packet = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(packet, dict) or not isinstance(packet.get("sources"), list):
        raise ValueError("Input must be a JSON object containing a 'sources' list.")
    missing = []
    for source in packet["sources"]:
        sid = source.get("source_id", "<unknown>")
        if not source.get("content_text"):
            missing.append(f"{sid} (no content_text)")
        if source.get("content_status") not in {"content_acquired", "content_verified"}:
            missing.append(f"{sid} (not marked acquired)")
    if missing:
        raise ValueError("Refusing to build model packets because original source content is missing or not marked acquired: " + ", ".join(missing))
    return packet

def build_packets(packet: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    base = copy.deepcopy(packet)
    for key in ("gold_relationships", "reference_annotations", "gold_dispositions"):
        base.pop(key, None)
    rich = copy.deepcopy(base)
    rich["condition"] = "A_EVIDENCE_RICH"
    rich["task_note"] = "Explicit source references and relationship metadata are retained. Information-rich baseline, not the primary inference condition."
    masked = strip_relationship_fields(base)
    masked["condition"] = "B_RELATIONSHIP_MASKED"
    masked["task_note"] = "Direct relationship metadata and explicit record-number references have been masked. Neutral source IDs, chronology and substantive content are retained."
    for source in masked.get("sources", []):
        for key in ("canonical_url", "api_url", "web_url", "record_number"):
            source.pop(key, None)
    return rich, masked

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Acquired source packet JSON")
    parser.add_argument("--out", type=Path, default=Path("data/processed/experiment_packets"))
    args = parser.parse_args()
    rich, masked = build_packets(load_packet(args.input))
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "condition_A_evidence_rich.json").write_text(json.dumps(rich, ensure_ascii=False, indent=2), encoding="utf-8")
    (args.out / "condition_B_relationship_masked.json").write_text(json.dumps(masked, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Created experiment packets in {args.out.resolve()}")

if __name__ == "__main__":
    main()
