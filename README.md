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

The repository retains the original nine-episode HTTP Core discovery corpus and now has a five-case contrastive analysis portfolio: HTTP-007 (positive scope narrowing), HTTP-006 (conditional applicability), HTTP-004 (scope generalisation with modal continuity), HTTP-010 (informative-only negative control), and HTTP-003 (sparse-discourse version-history stress case).

The four discourse-rich cases contain **114 text-bearing contributions**. HTTP-007 and HTTP-006 have completed dual annotation and researcher-led, AI-assisted adjudication for 57 units in total. The remaining two batches contain **57 units awaiting first-pass A/B annotation** (HTTP-004 and HTTP-010). HTTP-003 has four text-bearing contributions and is excluded from discourse-reliability estimates.

The five cases contain **34 exact version-context snapshots** with commit-pinned source excerpts and locators. The [multi-case evaluation design](normative_change_lab/docs/multi_case_evaluation_design_v1.md) explains the contrastive sampling logic, evaluation layers and inference limits; the [case-selection matrix](normative_change_lab/corpus/case_selection_matrix_v1.json) records the current case inventory.

This is still a purposive sample from one IETF working group. It is not a representative sample of standards development generally. In particular, it does not yet support cross-standards-body generalisation, and no live LLM inference or model-performance score is available.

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
