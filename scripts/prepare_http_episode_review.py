#!/usr/bin/env python3
"""Prepare a human-review packet from the HTTP episode source collection.

Reads the normalized records produced by collect_http_episode.py. It does not
modify raw API responses, the Git clone, or the original dossier.

Run from the thesis project root:
    python scripts/prepare_http_episode_review.py
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

TEXT_TYPES = {
    "issue", "issue_comment", "pull_request", "pr_comment", "pr_review", "pr_review_comment"
}
ANNOTATION_FIELDS = [
    "annotation_id", "source_record_type", "source", "record_id", "created_at",
    "author", "title", "body", "html_url", "discourse_function", "position_or_stance",
    "target_method", "normative_proposition", "modal_term", "rationale_type",
    "linked_commit_sha", "evidence_quote", "annotator_notes", "adjudication_status",
]


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise RuntimeError(f"Invalid JSONL at {path}:{line_no}: {exc}") from exc
            if not isinstance(value, dict):
                raise RuntimeError(f"Expected an object at {path}:{line_no}")
            records.append(value)
    return records


def read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def safe_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def sort_key(record: dict[str, Any]) -> tuple[str, str, str]:
    return (
        safe_text(record.get("created_at")) or "9999",
        safe_text(record.get("source")),
        safe_text(record.get("record_id")),
    )


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def make_review_markdown(records: list[dict[str, Any]]) -> str:
    selected = [r for r in records if r.get("record_type") in TEXT_TYPES]
    selected.sort(key=sort_key)
    lines = [
        "# HTTP-EPISODE-001 — Human review packet",
        "",
        "This document is generated from the normalized public-source collection.",
        "It is a reading aid, not an annotation or interpretation of the discussion.",
        "Preserve the source links and quote exact wording when annotating.",
        "",
        f"Text-bearing source records: {len(selected)}",
        "",
        "## Discussion records",
        "",
    ]
    for index, record in enumerate(selected, 1):
        source = safe_text(record.get("source"))
        record_type = safe_text(record.get("record_type"))
        author = safe_text(record.get("author")) or "[author unavailable]"
        created = safe_text(record.get("created_at")) or "[date unavailable]"
        url = safe_text(record.get("html_url"))
        title = safe_text(record.get("title"))
        body = safe_text(record.get("body"))
        state = safe_text(record.get("state"))
        path = safe_text(record.get("path"))
        lines.extend([
            f"### D{index:03d} — {record_type} — {source}",
            "",
            f"- Date: {created}",
            f"- Author: {author}",
            f"- Record ID: {safe_text(record.get('record_id'))}",
        ])
        if state:
            lines.append(f"- State: {state}")
        if path:
            lines.append(f"- Review-comment file: `{path}`")
        if url:
            lines.append(f"- Source: {url}")
        if title:
            lines.extend(["", f"**Title:** {title}"])
        lines.extend(["", body if body else "[No text body in source record.]", "", "---", ""])
    return "\n".join(lines)


def make_timeline_csv(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    for record in records:
        if record.get("record_type") != "issue_timeline_event":
            continue
        raw = record.get("raw_event") or {}
        events.append({
            "source": record.get("source", ""),
            "created_at": record.get("created_at", ""),
            "actor": record.get("author", ""),
            "event": record.get("event", ""),
            "commit_id": record.get("commit_id", ""),
            "html_url": record.get("html_url", ""),
            "label_name": (raw.get("label") or {}).get("name", "") if isinstance(raw.get("label"), dict) else "",
            "assignee": (raw.get("assignee") or {}).get("login", "") if isinstance(raw.get("assignee"), dict) else "",
            "milestone": (raw.get("milestone") or {}).get("title", "") if isinstance(raw.get("milestone"), dict) else "",
            "referenced_issue_url": ((raw.get("source") or {}).get("issue") or {}).get("html_url", "") if isinstance(raw.get("source"), dict) else "",
        })
    events.sort(key=sort_key)
    return events


def build_codebook() -> str:
    return """# HTTP-EPISODE-001 — Annotation codebook (pilot)

Use this codebook for a first-pass human annotation. Do not infer consensus from a merged pull request or issue closure. Leave a field blank when the source does not support a judgment; use `unclear` only when the field is applicable but ambiguous.

## Annotation fields

- `discourse_function`: `proposal`, `objection`, `support`, `clarification`, `technical_rationale`, `evidence_or_experience`, `decision_or_summary`, `procedural`, `other`.
- `position_or_stance`: `supports`, `opposes`, `conditional_or_mixed`, `descriptive_no_position`, `unclear`.
- `target_method`: `GET`, `DELETE`, `OTHER`, `MULTIPLE`, `NONE`, `UNCLEAR`.
- `normative_proposition`: concise statement of the requirement or recommendation being discussed. Quote the exact proposed wording in `evidence_quote` when available. Do not turn a general concern into a requirement.
- `modal_term`: exact normative modal if present, such as `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`; otherwise `NONE` or leave blank if not applicable. Distinguish normative use from casual use.
- `rationale_type`: one or more of `interoperability`, `security`, `semantics`, `implementation_experience`, `use_case`, `consistency`, `editorial_clarity`, `process`, `other`.
- `linked_commit_sha`: enter a commit only where the record directly references it or the relationship is independently supported by a source. Do not infer a link solely from nearby dates.
- `evidence_quote`: short verbatim excerpt that supports the annotation.
- `adjudication_status`: leave blank for initial annotation; later use `unreviewed`, `agreed`, or `adjudicated`.

## General rules

1. Annotate what the record says, not what you think the participant must have meant.
2. A proposal, an objection, an editor's action, a PR merge and working-group consensus are different event types.
3. Keep GET and DELETE propositions separate unless the source explicitly discusses both.
4. A change from explanatory prose to `SHOULD NOT` is substantively different from moving or rephrasing a paragraph.
5. Record uncertainty rather than resolving disagreements yourself.
6. Retain the source URL for every annotation.

This is a pilot codebook. Revise it after independently annotating a small sample and recording disagreements.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    project_root = Path(__file__).resolve().parents[1]
    parser.add_argument(
        "--input-dir", type=Path,
        default=project_root / "data/processed/http_core/episode_001/complete_collection",
        help="Directory created by collect_http_episode.py",
    )
    parser.add_argument("--output-dir", type=Path, default=None,
                   help="Review output directory (default: INPUT_DIR/review)")
    args = parser.parse_args()

    input_dir = args.input_dir.resolve()
    output_dir = (args.output_dir or (input_dir / "review")).resolve()
    records_path = input_dir / "discussion_records.jsonl"
    if not records_path.exists():
        raise SystemExit(f"Cannot find {records_path}. Run collect_http_episode.py first.")

    records = read_jsonl(records_path)
    manifest = read_json(input_dir / "collection_manifest.json", {})
    commits = read_json(input_dir / "pr_target_file_commits.json", [])

    output_dir.mkdir(parents=True, exist_ok=True)
    textual = [r for r in records if r.get("record_type") in TEXT_TYPES]
    textual.sort(key=sort_key)
    annotation_rows: list[dict[str, Any]] = []
    for index, record in enumerate(textual, 1):
        annotation_rows.append({
            "annotation_id": f"D{index:03d}",
            "source_record_type": record.get("record_type", ""),
            "source": record.get("source", ""),
            "record_id": record.get("record_id", ""),
            "created_at": record.get("created_at", ""),
            "author": record.get("author", ""),
            "title": record.get("title", ""),
            "body": record.get("body", ""),
            "html_url": record.get("html_url", ""),
        })

    write_csv(output_dir / "annotation_template.csv", annotation_rows, ANNOTATION_FIELDS)
    (output_dir / "discussion_review.md").write_text(make_review_markdown(records), encoding="utf-8")
    event_rows = make_timeline_csv(records)
    event_fields = ["source", "created_at", "actor", "event", "commit_id", "html_url", "label_name", "assignee", "milestone", "referenced_issue_url"]
    write_csv(output_dir / "timeline_events.csv", event_rows, event_fields)
    (output_dir / "annotation_codebook.md").write_text(build_codebook(), encoding="utf-8")

    type_counts = Counter(r.get("record_type", "unknown") for r in records)
    pr_commit_records = [r for r in records if r.get("record_type") == "pr_commit"]
    pr_shas = {safe_text(r.get("record_id")) for r in pr_commit_records}
    target_shas = {safe_text(r.get("commit_sha")) for r in commits if r.get("commit_sha")}
    missing_from_pr_metadata = sorted(target_shas - pr_shas)
    missing_target_file_patches = [
        row for row in commits if row.get("patch_file") and not (input_dir / row["patch_file"]).exists()
    ]
    pr_counts = Counter(safe_text(row.get("pr_number")) for row in commits if row.get("commit_sha"))
    manifest_count = manifest.get("discussion_record_count")
    audit_lines = [
        "# HTTP-EPISODE-001 — Collection audit",
        "",
        f"- Normalized records read: {len(records)}",
        f"- Manifest record count: {manifest_count}",
        f"- Text-bearing records prepared for review: {len(textual)}",
        f"- Timeline events exported: {len(event_rows)}",
        f"- PR target-file commit rows: {len(commits)}",
        f"- PR commit records in discussion collection: {len(pr_commit_records)}",
        "",
        "## Record counts by type",
        "",
        "| Record type | Count |",
        "|---|---:|",
    ]
    for record_type, count in sorted(type_counts.items()):
        audit_lines.append(f"| `{record_type}` | {count} |")
    audit_lines.extend([
        "",
        "## PR target-file commit coverage",
        "",
        "| PR | Target-file commits |",
        "|---|---:|",
    ])
    for pr in ("250", "300"):
        audit_lines.append(f"| #{pr} | {pr_counts.get(pr, 0)} |")
    audit_lines.extend([
        "",
        f"- Target-file commit SHAs absent from PR commit metadata: {len(missing_from_pr_metadata)}",
        f"- Patch files declared but missing on disk: {len(missing_target_file_patches)}",
        "",
    ])
    if missing_from_pr_metadata:
        audit_lines.append("### SHAs absent from PR commit metadata")
        audit_lines.extend(f"- `{sha}`" for sha in missing_from_pr_metadata)
        audit_lines.append("")
    if missing_target_file_patches:
        audit_lines.append("### Missing patch files")
        audit_lines.extend(f"- `{row.get('patch_file')}`" for row in missing_target_file_patches)
        audit_lines.append("")
    if manifest_count != len(records):
        audit_lines.append("> **Warning:** normalized record count does not match the manifest.")
    if missing_from_pr_metadata or missing_target_file_patches:
        audit_lines.append("> **Warning:** investigate coverage gaps before annotation.")
    else:
        audit_lines.append("> **File-level audit:** all PR target-file commit SHAs are present in PR commit metadata, and all declared patch files exist. This does not prove that the API collection is semantically complete.")
    (output_dir / "collection_audit.md").write_text("\n".join(audit_lines), encoding="utf-8")

    print("Human-review packet created.")
    print(f"Text-bearing source records: {len(textual)}")
    print(f"Timeline events exported: {len(event_rows)}")
    print(f"PR target-file commits: {len(commits)}")
    print(f"Target-file commits absent from PR metadata: {len(missing_from_pr_metadata)}")
    print(f"Declared patch files missing: {len(missing_target_file_patches)}")
    print(f"Output: {output_dir}")
    print("Files: discussion_review.md, annotation_template.csv, timeline_events.csv, annotation_codebook.md, collection_audit.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
