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

## Current multi-case research portfolio

The original screening corpus contained nine working HTTP Core case candidates. The current contrastive deep-dive portfolio adds HTTP-010 as an informative-only negative control and now has five analysed episodes:

| Episode | Role | Discussion units | Version contexts | Annotation status |
|---|---|---:|---:|---|
| HTTP-007 | Positive scope-narrowing anchor | 41 | 3 | 41 discourse units dual annotated; five focal proposition references researcher-ratified across five versions |
| HTTP-006 | Conditional applicability / no modification date | 16 | 11 | Dual annotated; researcher-led, AI-assisted adjudication complete |
| HTTP-004 | URI recommendation scope generalisation; modal retained | 20 | 8 | Dual annotated; researcher-led, AI-assisted adjudication complete |
| HTTP-010 | Informative-only negative control | 37 | 4 | Dual annotated; 12 unchanged-rule proposition references researcher-ratified across three families and four versions |
| HTTP-003 | Sparse-discourse non-monotonic version-history stress case | 4 | 9 | Version history analysed; not used for discourse-reliability estimates |

The four discourse-rich cases comprise **114 text-bearing contributions**, all with completed independent A/B annotation and researcher-led, AI-assisted adjudication. HTTP-003 contributes four text-bearing records but is intentionally excluded from discourse-reliability comparisons because the captured discussion is too sparse.

Across the five cases, **39 source-context excerpts** are now represented: 37 immutable commit-pinned version-context rows plus two published-standard text excerpts (the RFC 7234 predecessor for HTTP-007 and RFC 9110 for HTTP-010). The machine-readable selection matrix is [case_selection_matrix_v1.json](corpus/case_selection_matrix_v1.json), and the cross-case sampling and evaluation rationale is in [multi_case_evaluation_design_v2.md](docs/multi_case_evaluation_design_v2.md). The frozen four-case discourse annotation analysis is in [cross_case_annotation_analysis_v1.md](docs/cross_case_annotation_analysis_v1.md), with a machine-readable [summary](corpus/experiments/discourse_annotation_cross_case_v1/summary.json), [row-level disagreement inventory](corpus/experiments/discourse_annotation_cross_case_v1/disagreement_inventory_v1.jsonl), and [reproduction script](scripts/analyze_discourse_annotation_agreement.py). The cross-case proposition/evidence reference audit is in [cross_case_proposition_reference_audit_v1.md](docs/cross_case_proposition_reference_audit_v1.md), with machine-readable [coverage](corpus/experiments/proposition_reference_audit_v1/coverage.json), [proposition-scope crosswalk](corpus/experiments/proposition_reference_audit_v1/proposition_scope_crosswalk_v1.jsonl), [20-record candidate review queue](corpus/experiments/proposition_reference_audit_v1/candidate_review_queue_v1.jsonl), and [HTTP-010 negative-control reference](corpus/experiments/proposition_reference_audit_v1/negative_control_reference_v1.json). The cumulative [46-record v4 adjudicated proposition set](corpus/annotations/adjudicated_propositions_v4.jsonl) preserves the 34-record v3 set (including the 29-record v2 baseline, 13 HTTP-006 and five HTTP-007 records) and adds twelve researcher-ratified HTTP-010 unchanged-rule propositions. The [v4 reference manifest](corpus/annotations/adjudicated_proposition_reference_set_v4_manifest.json), [HTTP-007 source provenance](corpus/annotations/http007_adjudicated_source_provenance_v1.jsonl), [four HTTP-007 version-relation edges](corpus/annotations/http007_proposition_relations_v1.jsonl), and [five researcher decisions](corpus/annotations/http007_researcher_decisions_v1.jsonl) preserve the adjudication trail. The five [HTTP-007 contextual-force candidates](corpus/experiments/proposition_reference_audit_v1/http007_contextual_force_reference_v1.jsonl) and [method note](docs/http007_contextual_force_reference_note_v1.md) record the inherited-force target/context distinction. HTTP-010 has 12 researcher-ratified unchanged-rule propositions (three BCP 14 requirement families across PR base, head, merge and RFC 9110), with nine temporal lineage edges, five explicit researcher decisions and a source-provenance sidecar. Its grammar comparison and informative-warning documentary change remain separate from normative proposition gold.

This is a purposive contrastive sample from one IETF working group, not a random sample of all standards activity. It supports exploratory within-repository evaluation, not cross-standards-body generalisation. The original nine-episode discovery corpus and its aggregate readiness/profile counts remain documented separately; consult the corpus profiler rather than treating historical aggregate counts as current benchmark size.

Detailed case analyses:
- [HTTP-007 — status-code understanding scope narrowing](corpus/episodes/HTTP-007/analysis/case_study_analysis_v1.md)
- [HTTP-006 — If-Unmodified-Since applicability](corpus/episodes/HTTP-006/analysis/case_study_analysis_v1.md)
- [HTTP-004 — URI-length recommendation scope generalisation](corpus/episodes/HTTP-004/analysis/case_study_analysis_v1.md)
- [HTTP-010 — informative-only negative control](corpus/episodes/HTTP-010/analysis/case_study_analysis_v1.md)
- [HTTP-003 — non-monotonic commit lineage](corpus/episodes/HTTP-003/analysis/case_study_analysis_v1.md)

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


The [HTTP-010 negative-control review brief](docs/http010_proposition_reference_review_v1.md) documents the three unchanged BCP 14 requirement families, the unchanged grammar production, and the separately recorded informative warning. Its twelve version-specific propositions are researcher-ratified in cumulative v4 (46 records total); full five-case evidence-chain crosswalks remain in progress.


The original 16 HTTP-003/HTTP-004 proposition records now have a separate [source-anchored scope audit proposal](docs/original_16_proposition_scope_audit_v1.md) and [machine-readable v2 scope crosswalk](corpus/experiments/proposition_reference_audit_v1/proposition_scope_crosswalk_v2_proposed.jsonl). It proposes seven focal and nine contextual/control records; five explicit decisions remain pending researcher ratification, and cumulative v4 gold is unchanged.


## Researcher-ratified proposition scope

The original HTTP-003/HTTP-004 proposition-scope review is now ratified. The 16-row [adjudicated scope crosswalk](corpus/experiments/proposition_reference_audit_v1/proposition_scope_crosswalk_v2_adjudicated.jsonl) contains seven focal and nine contextual/control propositions; the 46 proposition-span records in cumulative v4 are unchanged. See [the ratification note](docs/original_16_proposition_scope_ratification_v1.md). Full discussion-to-claim-to-proposition-to-source crosswalks remain outstanding.


## Current proposition reference set — v5 (2027-01-01)

The current cumulative [v5 adjudicated proposition set](corpus/annotations/adjudicated_propositions_v5.jsonl) contains 66 records across the five selected cases. It preserves the frozen [46-record v4 predecessor snapshot](corpus/annotations/adjudicated_propositions_v4.jsonl) and adds 20 researcher-ratified HTTP-006 intermediate-version spans: 16 core requirement-family spans across VERSION-003–006 and four literal If-Modified-Since anomaly occurrences across VERSION-004–007. HTTP-006 now has 33 records (8 focal, 21 companion and 4 anomaly-only); 16 core spans across VERSION-007–010 remain pending. The [v5 manifest](corpus/annotations/adjudicated_proposition_reference_set_v5_manifest.json) and [corrected adjudicated provenance](corpus/annotations/http006_intermediate_span_provenance_v1_adjudicated.jsonl) record the current status. Original v1 proposal files are preserved as review history; their SHA-256 fields are superseded for adjudicated use by the corrected provenance and audit manifest v2.

## Current five-case evaluation protocol — 2027-01-01

The current canonical protocol is [multi_case_evaluation_design_v2.md](docs/multi_case_evaluation_design_v2.md), with the hash-pinned [machine-readable plan](corpus/experiments/cross_case_evaluation_v1/evaluation_plan_v1.json), [schema](schemas/cross_case_evaluation_plan.schema.json), and [integrity tests](tests/test_cross_case_evaluation_plan_v1.py). The earlier v1 design is preserved as a historical snapshot; some status text in it predates the final HTTP-010 crosswalk and the v6 proposition reference.

Current inventory: five selected cases, 37 claims, 49 episode evidence records, 82 researcher-ratified proposition references (partial, not exhaustive), 39 source-context excerpts, 135 direct and eight contextual claim-to-source pointers, 36 discussion-to-claim units with 39 links across HTTP-004/HTTP-006 only, and 32 ratified proposition-lineage edges across four cases. All five claim-to-proposition/source crosswalks are ratified. Discussion-to-claim mappings remain incomplete for HTTP-007 and HTTP-010; HTTP-003 remains deliberately sparse.

The evaluation is task-based, not a single composite score. Proposition-span performance remains diagnostic until independent proposition-span annotation reliability is established. The five-case set is purposive and retrospectively curated, not a held-out test sample. No new model run or live LLM inference has been performed under this protocol; no paid API use is assumed.
## Independent proposition-span annotation package — 2027-01-01

The blind proposition annotation package is now built at [proposition_annotation_v1](corpus/experiments/proposition_annotation_v1/README.md), with the [independent annotation protocol](docs/independent_proposition_annotation_protocol_v1.md), [response schema](schemas/independent_proposition_annotation.schema.json), [packet builder](scripts/build_independent_proposition_annotation_batch.py), and [package integrity tests](tests/test_independent_proposition_annotation_package_v1.py).

The package contains 42 annotation units: 39 embedded text windows (37 commit-pinned and two published-standard excerpts) plus three official RFC locator-only tasks. All 82 current proposition references align to a source window (80 exact embedded-text matches and two locator-only matches). The v6 reference set remains partial, and independent first-pass proposition-span agreement has not yet been measured.

Distribute only the separate annotator A/B packet files. The source master, alignment key and researcher manifest are not annotator materials. The repository is public, so blinding is operational rather than access-controlled.