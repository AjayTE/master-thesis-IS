# NormTrace — canonical computational research package

This directory is the single canonical computational research package for the project. Reusable NLP/LLM code belongs in `src/normtrace/`; command-line interfaces belong in `scripts/`; tests belong in `tests/`.

## Research question

How reliably can an evidence-grounded computational framework reconstruct the evolution of normative requirements from distributed technical standards-development discussions and document histories?

The research programme combines evidence retrieval and provenance; discourse segmentation, proposition extraction, actor/stance and argument attribution; normative requirement decomposition; temporal proposition alignment and change reconstruction; evidence-grounded synthesis and traceability graphs; model comparisons, error analysis, ablations and episode-held-out evaluation.

The current implementation is a deterministic baseline and an expanding research framework, tested in the repository against two distinct episode source collections (subject to CI verification). It is **not yet** a completed LLM system or a validated benchmark.

## Package installation

From this directory:

```bash
python -m pip install -e ".[dev]"
```

The repository-root `requirements.txt` remains in place for the first-generation source collection tools and repository-wide tests.

## Run the HTTP-001 baseline

From the repository root:

```bash
python normative_change_lab/scripts/run_episode_pipeline.py \
  --episode-dir normative_change_lab/corpus/episodes/HTTP-001 \
  --source-jsonl data/processed/http_core/episode_001/complete_collection/discussion_records.jsonl \
  --output-dir normative_change_lab/results/runs/HTTP-001-baseline \
  --repository httpwg/http-core \
  --collection-id HTTP-EPISODE-001 \
  --top-k 10
```

The runner writes normalized GitHub source records, selected Git commit/patch records, evidence-to-source locator links, BCP 14 and RFCXML normative-language candidates, BM25 results for historical claims, a graph with commit-parent/source links, structural validation, a run summary and a hashed manifest.

A run manifest records input and output hashes and the code revision. The run is deterministic with respect to the same inputs, configuration and revision; its creation timestamp is expected to differ. Generated run outputs are not human reference annotations.

## Profile the existing corpus

From the repository root:

```bash
python normative_change_lab/scripts/profile_corpus_readiness.py --project normative_change_lab
```

This produces a per-episode inventory of claim/evidence/change counts, provenance statuses and recorded verification flags. It is not a semantic-quality score.

## Test

From the repository root:

```bash
python -m pytest -q tests normative_change_lab/tests
```

From this directory after editable installation:

```bash
python -m pytest -q
```

## Current corpus

- 9 structured HTTP Core episode bundles.
- 45 historical/interpretive claims.
- 49 curated evidence records.
- 12 candidate change records.
- HTTP-001 separately has 127 GitHub source records, 14 episode evidence items and a 44-record fresh independent annotation packet.

These are working corpus counts, not semantic validation or benchmark performance. The proposition seed file contains seven exact-span candidates with source-commit and evidence links; none is human-adjudicated. Separate source-history snapshots now exist for HTTP-001 (127 discussion records and 16 selected history patches) and HTTP-002 (92 discussion records and 3 target-file patches).

## Integrity rules

- Preserve raw records and human annotation submissions.
- Distinguish source records from curated evidence and evidence-to-claim judgements.
- A locator match does not establish semantic support.
- BCP 14 surface terms generate candidates; contextual interpretation is required.
- Do not infer consensus from issue closure, PR merge or a single participant report.
- Keep model predictions and run outputs separate from human reference data.
- Split evaluation by episode and account for related/sibling episodes.

See `docs/pipeline_architecture_v1.md`, `docs/schema_crosswalk_v1.md`, `research/implementation_roadmap_v1.md` and `research/implementation_log.md`.

## LLM extraction runner

The provider-neutral LLM runner and exact-span safeguards are documented in docs/llm_extraction_pipeline_v1.md. It uses environment-based credentials and has offline fake-provider tests; CI never calls an external model.
