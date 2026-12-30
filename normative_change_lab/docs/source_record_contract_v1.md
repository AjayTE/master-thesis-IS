# Source-record contract — GitHub collector adapter v1.0

## Purpose

This contract describes the intermediate records produced by `normtrace.github_ingest`. These records are the normalized index of collected source items. They are not human annotations and are not yet evidence items.

## Supported collector record types

| Collector `record_type` | Normalized `source_type` |
|---|---|
| `issue` | `issue` |
| `issue_comment` | `discussion_comment` |
| `issue_timeline_event` | `process_event` |
| `pull_request` | `pull_request` |
| `pr_comment` | `discussion_comment` |
| `pr_review` | `review` |
| `pr_review_comment` | `review_comment` |
| `pr_commit` | `commit` |

Unknown source types fail loudly rather than being silently discarded.

## Identity and provenance

- `source_record_id` is a deterministic hash-derived ID from episode ID, record type and upstream record ID (or canonical record hash when no upstream ID is present).
- `source_record_sha256` hashes the canonical JSON representation of the original flattened record.
- `thread_key` preserves the collector's thread identifier, e.g. `issue:202` or `pr:250`.
- `record_author` records the account that authored the GitHub record.
- `event_actor` is separately extracted from a timeline event's actor object.
- `canonical_url`, timestamps, state, event, commit/path/reply metadata are retained when present.
- `raw_record` retains the complete original flattened object so normalization is reversible and source details are not silently lost.

The adapter does not infer a stance, argument target, consensus decision, source reliability, claim support relation, or normative-change class. Every output is initially marked `collected_unreviewed`.

## Determinism and manifests

The JSONL output uses canonical key ordering. The manifest contains the input and output SHA-256 hashes, record counts and per-type counts. Duplicate stable source IDs, invalid JSON, non-object JSONL rows, invalid UTF-8 and unsupported source types raise explicit errors.

## Example

```bash
python scripts/ingest_github_records.py \
  --input ../data/processed/http_core/episode_001/complete_collection/discussion_records.jsonl \
  --output data/source_records/HTTP-001/github_source_records.jsonl \
  --episode-id HTTP-001 \
  --collection-id HTTP-EPISODE-001 \
  --manifest data/source_records/HTTP-001/ingest_manifest.json
```

Adjust paths to the repository root or use absolute paths. The original source JSONL must remain unchanged.

## Boundary with the evidence layer

A researcher or a separately evaluated curation component may promote a source record or a precise span within it into an evidence item. Promotion must explicitly record the locator, excerpt/paraphrase, verification status, and relation to claims. The promotion step is not implemented by this adapter.
