# Real HTTP Core corpus

This directory contains the source-derived HTTP Core case corpus for the first NormTrace-Evo paper.

## Episode inventory

The five seed episodes are:
- HTTP-003
- HTTP-004
- HTTP-006
- HTTP-007
- HTTP-010

The first corpus expansion added nine cases:
- HTTP-011 — issue #904 / PR #906, request content and method semantics
- HTTP-012 — issue #788 / PR #812, URI normalisation responsibility
- HTTP-013 — issue #687 / PR #787, semantic conformance and workarounds
- HTTP-014 — issue #53 / PR #299, whitespace semantics
- HTTP-015 — issue #165 / PR #337, cache storage and header updates
- HTTP-016 — issue #16 / PR #219, trailer-field semantics
- HTTP-017 — issue #980 / PR #985, Accept-Encoding and identity coding
- HTTP-018 — issue #1113, discussion-only Content-Length/Transfer-Encoding clarification control
- HTTP-019 — issue #836 / PR #557, field-line recombination and message abstraction

This yields 14 episode bundles in total. The nine newly acquired cases contain 345 flattened public source records, 31 AI-assisted structured claims, 43 evidence locator records, 13 change records and 21 selected commit patch snapshots.

## Directory structure

For each episode:
- `episodes/<ID>/episode.json`: episode metadata and screening status.
- `episodes/<ID>/claims.json`: structured proposition/claim interpretations.
- `episodes/<ID>/evidence.jsonl`: source-linked evidence records.
- `episodes/<ID>/changes.json`: reconstructed change events.
- `episodes/<ID>/versioned_requirement_contexts_v1.jsonl`: before/after contexts derived from exact commit patches.
- `source_collections/<ID>/collection.json`: captured issue, discussion, PR, reviews and commit metadata.
- `source_snapshots/<ID>/complete_collection/`: flattened source records and acquisition manifest.
- `source_snapshots/<ID>/git_dossier/selected_commit_inventory.json`: exact selected immutable commit patches and parent metadata, where a specification change exists.

The HTTP-018 discussion-only control intentionally has an empty change record set and no commit inventory.

## Execution

Run the deterministic pipeline from the repository root:

```bash
PYTHONPATH=src python scripts/normtrace/run_episode_pipeline.py \
  --episode-dir data/real/http_core/episodes/HTTP-011 \
  --source-jsonl data/real/http_core/source_snapshots/HTTP-011/complete_collection/discussion_records.jsonl \
  --output-dir /tmp/normtrace-http011 \
  --repository httpwg/http-core \
  --top-k 10
```

For episodes with a commit inventory, also pass:

```bash
--git-inventory-json data/real/http_core/source_snapshots/HTTP-011/git_dossier/selected_commit_inventory.json
```

Use a fresh output directory for each run. The pipeline refuses to overwrite a non-empty output directory.

## Interpretation notes

The original issue and PR discussion records are source material. The claims and change records are AI-assisted interpretations tied to those sources. The pipeline's lexical candidates and BM25 rankings are candidate outputs, not independently scored relevance or semantic judgements. Exact locator matching validates source connection, not the semantic support of a claim.
