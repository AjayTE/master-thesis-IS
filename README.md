# NormTrace-Evo

**A focused research workspace for computational reconstruction of evolving normative knowledge.**

This branch is the clean research workspace, separated from the historical development branch `research/end-to-end-pipeline`. The original branch remains unchanged as the archive of earlier work.

## Research question

> How reliably can computational systems reconstruct the evolution of normative knowledge from distributed, conflicting and versioned evidence, including how requirements emerge, change, persist, split, merge and acquire new conditions?

The project combines LLM/NLP extraction, proposition-level semantic change analysis, temporal knowledge graphs, evidence retrieval and computational analysis of how discussion and documentary change relate.

## What is here

- `src/normtrace/`: reusable source, provenance, proposition, alignment, graph, retrieval, pipeline and LLM modules carried forward from the original project.
- `scripts/normtrace/`: operational commands for extraction, alignment, retrieval and evaluation. Manual annotation-batch builders are deliberately excluded.
- `data/real/http_core/`: five curated source-derived HTTP Core histories (HTTP-003, 004, 006, 007 and 010), selected source snapshots and the latest adjudicated proposition reference with provenance.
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

The same architecture supports standards, public policy, scientific peer review, software/API governance, clinical guidelines, platform governance and environmental regulation.

## NEH-8D benchmark release

NEH-8D v2.0.0 contains 1,200 longitudinal histories, 4,800 proposition families, 19,200 discussion threads, 83,200 messages and 19,200 revision events across eight domains. Its generator records known transition histories for controlled method evaluation. The source package is integrated under `benchmarks/neh8d/`; the full generated JSONL data is distributed separately and can also be deterministically regenerated using the included generator. See [the benchmark release guide](benchmarks/neh8d/README.md).

The reported benchmark scores are controlled-benchmark NLP results, not scores on real IETF standards. The reconstruction prompt and provider runner define the LLM experiment, but no live LLM inference score is claimed.

## Fixed first-paper plan

The first-paper research question, contribution, experiment matrix, milestones and scope-change rules are fixed in [Research Plan v1.0](docs/RESEARCH_PLAN_v1.md). This is the project's scope baseline: no extra workstreams or material changes without an explicit update.

## Install the retained NormTrace source package

Python 3.10+ is required:

```bash
python -m pip install -e ".[dev]"
PYTHONPATH=src pytest -q
```

The scripts are under `scripts/normtrace/`; inspect each command with `--help` before running it. The source-derived HTTP Core bundles are under `data/real/http_core/`.

To restore the separate NEH-8D source package:

```bash
python scripts/unpack_neh8d_source.py
cd benchmarks/neh8d/package
python -m pip install -e ".[dev]"
PYTHONPATH=src pytest -q
```

## Branch policy

- This is the clean research branch.
- `research/end-to-end-pipeline` remains the historical archive and is not modified.
- Preserve original source snapshots and adjudicated references.
- Keep generated predictions separate from source-derived reference records.
- Use `[skip ci]` on commits; no CI workflow is included here.

See [branch scope](docs/BRANCH_SCOPE.md), [research backbone](docs/RESEARCH_BACKBONE.md), and [paper framing](paper/RESEARCH_FRAMING.md).
