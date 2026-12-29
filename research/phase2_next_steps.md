# Phase 2 Next Steps

## Current position

The source inventory is complete enough to select HTTP Core as the primary pilot candidate. Raw API acquisition is not complete. A manual summary exists but is not yet a gold-standard annotation.

## Step 1 — Acquire original records

Run from the repository root:

```bash
python -m src.ingestion.github_http_core
python -m src.ingestion.ietf_documents
```

If GitHub returns HTTP 429, do not repeatedly rerun immediately. The downloader now performs bounded backoff and reports rate-limit timing. Consider setting `GITHUB_TOKEN` in the process environment to increase the public API rate limit.

## Step 2 — Inspect acquisition manifests

Review:
- `data/raw/github/http-core/manifest.json`
- `data/raw/ietf/http-semantics/manifest.json`

Confirm that all expected endpoints and files are present. Read error fields in the manifests. A successful script exit is not sufficient if an endpoint returned an empty or incomplete record set unexpectedly.

## Step 3 — Create checksums

```bash
python -m src.ingestion.hash_manifest data/raw
```

## Step 4 — Reconstruct from raw records

Use `research/phase2_issue_episode_001.md` only as a guide. Verify every event and relationship against exact source fields and comments. Record precise JSON paths, comment IDs, commit SHAs, file paths and draft sections in `data/reference/`.

## Step 5 — Build the source packet

Populate `data/pilot/source_packet_template.json` with acquired original text and evidence records. Do not copy researcher summaries into `content_text`. Mark source content as acquired only when the original data has been retrieved and preserved.

## Step 6 — Build experiment packets

After the packet is complete:

```bash
python -m src.experiments.build_packets data/pilot/acquired_source_packet.json --out data/processed/experiment_packets
```

Manually inspect Condition B for masking errors before running any model.

## Step 7 — Actual LLM inference

The repository currently contains prompt templates but not a provider-specific model runner. Choose a provider/model only after the source packet and evaluation protocol are ready. Record exact model identifier, prompt hash, input hash, output hash, temperature, token limits, errors, retries and cost.
