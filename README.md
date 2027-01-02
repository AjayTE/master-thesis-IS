# NormTrace-Evo

**A research programme for evidence-grounded reconstruction of evolving requirements and knowledge, built around a reusable computational backbone.**

This branch is the clean research workspace, separated from the historical development branch `research/end-to-end-pipeline`. The original branch remains unchanged as the archive of earlier work.

## Research question

> How reliably can an evidence-grounded computational framework reconstruct the evolution of normative requirements from distributed technical standards-development discussions and document histories?

The project combines LLM/NLP extraction, proposition-level semantic change analysis, temporal knowledge graphs, evidence retrieval and computational analysis of how discussion and documentary change relate.

## What is here

- `src/normtrace/`: reusable source, provenance, proposition, alignment, graph, retrieval, pipeline and LLM modules carried forward from the original project.
- `scripts/normtrace/`: operational commands for extraction, alignment, retrieval and evaluation. Manual annotation-batch builders are deliberately excluded.
- `data/real/http_core/`: 14 source-derived HTTP Core episode bundles: five seed histories plus nine additional cases (HTTP-011–019), including issue/PR discussions, reviews, commit patches, version contexts and a discussion-only control.
- `benchmarks/neh8d/`: integrated NEH-8D benchmark source package, regeneration instructions, release manifest and reproducibility entry point.
- `docs/normtrace/`: architecture, LLM extraction contract, proposition alignment and multi-case evaluation notes needed to interpret the inherited real-data work.
- `prompts/` and `schemas/`: the shared proposition reconstruction task contract.
- `paper/`: the research framing and planned empirical contribution.

## Computational backbone

1. Ingest discussions, documents, revisions, reviews, decisions and implementation records.
2. Extract actors, claims, normative force, actions, scope, conditions, exceptions, stance and exact evidence spans.
3. Align propositions across versions and classify semantic changes.
4. Link discussion contributions to documentary revisions and evidence.
5. Build a temporal graph of propositions, versions, actors, discussions and revisions.
6. Evaluate extraction, retrieval, change classification, lineage reconstruction, temporal consistency and cross-domain transfer.

The shared source, evidence, version, temporal-lineage and evaluation machinery is designed for domain adapters. Potential follow-on applications include digital twins, digital humanities, policy and regulation, scientific knowledge, and software/API governance.

## NEH-8D benchmark release

NEH-8D v2.0.0 contains 1,200 longitudinal histories, 4,800 proposition families, 19,200 discussion threads, 83,200 messages and 19,200 revision events across eight domains. Its generator records known transition histories for controlled method evaluation.

The benchmark source code, generator, tests, schemas, prompts and paper materials are integrated under `benchmarks/neh8d/`. The raw JSONL data is distributed separately as a versioned data release and can be regenerated exactly from the included generator. The source archive does not duplicate the large generated tables or result/figure outputs.

The reported benchmark scores are controlled-benchmark NLP results, not scores on real IETF standards. The reconstruction prompt and provider runner define the LLM experiment, but no live LLM inference score is claimed.

See [the benchmark restore and run guide](benchmarks/neh8d/README.md).

## Fixed first-paper plan

The original first-paper research question and five subquestions are restored in [Research Plan v1.1](docs/RESEARCH_PLAN_v1.md). The broader reusable-backbone programme and RQ6/RQ7 extensions are explicit additions, not replacements. The superseded v1.0 plan is preserved in [the archive](docs/archive/RESEARCH_PLAN_v1.0.md).

## Stage 1 validation

**M1 is complete.** The benchmark source restored, 5 benchmark tests and 56 NormTrace tests passed, the 1,200-history dataset regenerated and audited, the 148,000-node/292,000-edge graph rebuilt, NLP and global retrieval baselines reproduced, and the deterministic HTTP-004 real-data pipeline ran with valid structural checks.

See the [Stage 1 reproducibility report](results/STAGE1_REPRODUCIBILITY_2027-01-02.md) and [executed GitHub Actions run](https://github.com/AjayTE/master-thesis-IS/actions/runs/53333615605). No paid model calls or live LLM inference were used.

## Stage 2 — real standards corpus expansion

**Initial corpus expansion is complete.** The real HTTP Core dataset now contains 14 episode bundles: five seed histories plus nine new cases (HTTP-011–019). The new batch contains 345 public source records, 31 AI-assisted claims, 43 evidence locators, 13 change records and 21 selected commit patches. All nine new cases completed the NormTrace pipeline and passed structural validation; 56/56 tests passed.

See the [Stage 2 corpus and execution report](results/STAGE2_REAL_HTTP_CORE_CORPUS_2027-01-02.md), the [corpus guide](data/real/http_core/README.md), and the [executed Stage 2 Actions run](https://github.com/AjayTE/master-thesis-IS/actions/runs/53337556244). The per-episode outputs are available in the linked research run artifact. No paid model API calls were used.

## Stage 3 — initial retrieval and extraction experiments

**Initial deterministic baselines executed.** The Stage 3 run passed 62 tests, reran all nine new HTTP Core source pipelines, and evaluated 31 evidence-retrieval queries, rule-based cue recovery against the 82-proposition reference set, 57 before/after patch contexts and candidate recall against 22 adjudicated lineage edges.

Text-only BM25 achieved MRR 0.378 and Recall@5 0.242. Fielded BM25 achieved MRR 0.387 but Recall@5 0.218, so the metadata boost was not a consistent improvement. The positive-span-conditioned rule diagnostic achieved F1 0.893 with lowercase/prose cues and F1 0.892 using uppercase BCP 14 cues only. The lexical aligner recovered 11/22 stored relation edges at candidate depth 5. These are bounded diagnostics, not held-out generalization scores. No live LLM inference or paid API calls were used.

See the [Stage 3 experiment report](results/STAGE3_EXPERIMENTS_2027-01-02.md), [frozen protocol](docs/normtrace/stage3_experiment_protocol_v1.md), [aggregate results](results/stage3_2027-01-02/summary.json), and [successful Actions execution](https://github.com/AjayTE/master-thesis-IS/actions/runs/53342457991). Full per-query and per-candidate outputs are in the run artifact.

## Stage 4 — first requirement-change reconstruction baseline

**First M4 diagnostic executed.** A deterministic proposition-change classifier was added and tested, then run against all 22 currently adjudicated lineage pairs across HTTP-006, HTTP-007 and HTTP-010. The run passed 72 tests. The baseline identified 9 pairs with populated-dimension changes (8 condition changes and 1 multi-dimension change), 2 dimensionally stable pairs and 11 underdetermined pairs. Six pairs cross from draft documents into a published RFC. No direction was inferred for the 20 changed/underdetermined pairs; no force-direction case occurred in this sample.

These are descriptive classifier outputs, not accuracy or F1: the stored lineage relation labels are richer than the baseline's dimension-delta classes, and the 22 pairs are not an exhaustive labelled set of positive and negative candidate links. The output is preserved in the 30-day Actions artifact.

See the [Stage 4 implementation and results report](results/STAGE4_CHANGE_CLASSIFICATION_2027-01-02.md), [classifier module](src/normtrace/change_classification.py), [diagnostic runner](scripts/normtrace/run_stage4_change_classification.py), and [successful M4 Actions run](https://github.com/AjayTE/master-thesis-IS/actions/runs/53350882924). No live LLM inference or paid API calls were used.

## Install the retained NormTrace source package

Python 3.10+ is required:

```bash
python -m pip install -e ".[dev]"
PYTHONPATH=src pytest -q
```

The scripts are under `scripts/normtrace/`; inspect each command with `--help` before running it. The source-derived HTTP Core bundles are under `data/real/http_core/`.

## Restore and run the NEH-8D benchmark

From the repository root:

```bash
python scripts/unpack_neh8d_source.py
cd benchmarks/neh8d/package
python -m pip install -e ".[dev]"
PYTHONPATH=src pytest -q

# Regenerate the frozen dataset into a separate directory
PYTHONPATH=src python -m normative_evolution.generate \
  --episodes 1200 --seed 20270102 --out ./rebuild

# Run the corpus audit, graph build and baseline experiments
python -m normative_evolution.audit --root ./rebuild
python -m normative_evolution.graph --root ./rebuild
python -m normative_evolution.experiment --root ./rebuild
python -m normative_evolution.retrieval_global --root ./rebuild
```

The pre-generated `NEH-8D_v2.0.0_data.zip` is an alternative to regeneration. It expands under `normative_evolution_lab/data/`; copy that directory to `benchmarks/neh8d/package/data/` before using `--root .` for the audit and experiments. The exact steps are in the benchmark guide.

## Branch policy

- This is the clean research branch.
- `research/end-to-end-pipeline` remains the historical archive and is not modified.
- Preserve original source snapshots and adjudicated references.
- Keep generated predictions separate from source-derived reference records.
- Use `[skip ci]` on commits; no CI workflow is included here.

See [branch scope](docs/BRANCH_SCOPE.md), [research backbone](docs/RESEARCH_BACKBONE.md), and [paper framing](paper/RESEARCH_FRAMING.md).
