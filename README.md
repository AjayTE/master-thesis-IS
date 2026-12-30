# NormTrace — evidence-grounded reconstruction of normative change

**Research programme:** *How reliably can an evidence-grounded computational framework reconstruct the evolution of normative requirements from distributed technical standards-development discussions and document histories?*

This repository is the empirical, computational and research workspace for the NormTrace project. The goal is a reproducible NLP/LLM research framework, a provenance-rich annotated dataset and benchmark, and a substantial comparative evaluation. It is not simply a system for summarising GitHub issues.

## Start here

1. **[Normative Change Lab](normative_change_lab/README.md)** — canonical computational research package, setup and executable baseline.
2. **[Pipeline architecture](normative_change_lab/docs/pipeline_architecture_v1.md)** — layered research architecture and implementation status.
3. **[Implementation roadmap](normative_change_lab/research/implementation_roadmap_v1.md)** — workstreams, empirical quality gates and target scope.
4. **[Schema crosswalk](normative_change_lab/docs/schema_crosswalk_v1.md)** — canonical data model decision and migration safeguards.
5. **[Research protocol](research/protocols/HTTP_Core_Research_Protocol_v1_0/phase0_protocol_v1/research_protocol_v1.0.md)** — research questions, sampling and evaluation protocol.
6. **[Implementation log](normative_change_lab/research/implementation_log.md)** — committed engineering milestones and verification state.

## Repository structure

| Location | Role |
|---|---|
| `normative_change_lab/` | **Canonical computational research package:** NormTrace code, episode bundles, annotations, experiments, results, documentation and tests. |
| `data/processed/http_core/` | Versioned HTTP Core discovery outputs, source collections, Git patches and review material. Treat original collection snapshots as immutable inputs. |
| `research/` | Earlier research specification, literature work, protocol, decision log and thesis planning. Retained as research history and linked to the canonical lab. |
| `src/`, `scripts/`, root `tests/` | First-generation HTTP Core ingestion, corpus discovery, reconstruction and validation utilities. Retained because they created or support existing research assets; they are not a second canonical NLP framework. |
| `configs/`, `prompts/` | Research configurations and versioned prompt material. |
| `thesis/` | Writing workspace. Full paper drafting follows corpus validation and experiments. |
| `http-core.bundle` | Tracked Git history archive; preserve as source material. |

See [PROJECT_MAP.md](PROJECT_MAP.md) for a more detailed map.

## Current empirical assets

The current structured HTTP Core corpus contains **9 working episode bundles, 45 historical/interpretive claims, 49 curated evidence records and 12 proposed change records**. These are working research data, not a fully validated benchmark.

The first detailed episode, **HTTP-001 — GET and DELETE request content**, has:
- a GitHub discussion collection of 127 records across 8 record types;
- 16 selected document-history commits with exact XML patch files, plus PR target-file commit inventory;
- 8 working claims, 14 curated evidence items and 3 change records;
- a separate 44-record independent annotation batch, excluding the 12-record calibration sample.

Provenance is mixed: some intermediate Git-history records in HTTP-001 are inherited reconstructions awaiting fresh source verification. Exact locator matching does not establish semantic support or consensus. See the [implementation log](normative_change_lab/research/implementation_log.md).

The second detailed episode, **HTTP-002 — Transfer-Encoding and HTTP/1.0**, now also has a 92-record discussion/timeline/PR snapshot and three target-file commit patches. The proposition seed set contains seven exact-span, source-linked machine candidates across HTTP-003 and HTTP-004; all remain unadjudicated. See the [proposition provenance record](normative_change_lab/docs/proposition_seed_provenance_v1.md). Its source inventory distinguishes an upstream-sync commit that did not touch the episode target XML from the three selected content/documentation/integration patches.

The wider research ambition remains approximately **30–50 well-evidenced episodes**, conditional on source coverage and the screening quality gate. This is a target, not a quota; weak or incomplete episodes should be excluded and documented.

## Run the deterministic HTTP-001 baseline

From the repository root, after installing the dependencies described in [Normative Change Lab](normative_change_lab/README.md):

```bash
python normative_change_lab/scripts/run_episode_pipeline.py \
  --episode-dir normative_change_lab/corpus/episodes/HTTP-001 \
  --source-jsonl data/processed/http_core/episode_001/complete_collection/discussion_records.jsonl \
  --output-dir normative_change_lab/results/runs/HTTP-001-baseline \
  --repository httpwg/http-core \
  --collection-id HTTP-EPISODE-001 \
  --top-k 10
```

This baseline performs discussion-source normalization, exact/unique evidence-locator linkage, RFCXML-aware BCP 14 candidate extraction over discussion records and Git patches, BM25 retrieval against existing claims, structural validation, Git-parent/source linkage in the graph and hashed run-manifest creation. It does **not** perform LLM inference or judge semantic entailment.

Generated run artefacts should remain separate from the human reference corpus. To profile all nine structured episodes and their recorded provenance/readiness flags, run `python normative_change_lab/scripts/profile_corpus_readiness.py --project normative_change_lab`. The repository's CI workflow exercises the baseline and corpus profiler.

## Research and data integrity rules

- Preserve original source collections, Git patches, source bundles and human submissions.
- Keep source records, curated evidence, annotations, historical claims, normative propositions, changes and model predictions as distinct objects.
- Never upgrade inherited or unreviewed evidence merely because a URL matches a collected source.
- Never equate PR merge, issue closure or an individual participant's report with Working Group consensus.
- Never equate a BCP 14 keyword change with semantic normative change; keyword extraction is a candidate-generation baseline.
- Keep author of a GitHub record, attributed speaker, normative actor and specification author distinct.
- Split evaluation by episode and group sibling/near-duplicate episodes to prevent leakage.
- Record code revision, model/version, prompt/configuration, inputs, outputs, hashes and failed runs.
- Never place access tokens, API keys or personal credentials in the repository.

## Verification status

GitHub Actions is configured to run the root and lab tests plus the HTTP-001 baseline smoke test. A committed workflow or test is not evidence that it passed: consult the [Actions runs](https://github.com/AjayTE/master-thesis-IS/actions) and the implementation log for the latest verified status.

No empirical LLM model scores or held-out evaluation results are claimed yet.
