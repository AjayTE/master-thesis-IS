# Branch scope and cleanup decisions

## Purpose

This branch is a focused research workspace, not a deletion or rewrite of the historical project. `research/end-to-end-pipeline` remains the complete development archive.

## Retained

| Area | Why it remains |
|---|---|
| `src/normtrace/` | Reusable source ingestion, evidence/provenance, proposition extraction, alignment, graph, retrieval, evaluation and LLM code. |
| Selected operational scripts | They run substantive extraction, alignment, retrieval and evaluation. |
| Five HTTP Core episode bundles | Real, source-derived standards histories and a bridge to the original research question. |
| Latest adjudicated proposition set and provenance sidecars | The current real reference material without every intermediate annotation draft. |
| Selected architecture and evaluation documents | These explain the data model, task boundaries and inherited implementation. |
| NEH-8D benchmark companion release | A controlled multi-domain environment for the broader experiments. |

## Left in the historical branch

- Earlier project maps, planning documents, implementation diaries and duplicated roadmaps.
- First-generation root `src/`, `scripts/` and root `tests/` prototypes.
- One-off annotation-batch builders and manual annotation preparation utilities.
- Intermediate, superseded annotation versions and review queues where a latest reference set is retained.
- Notebooks and temporary exploratory outputs.
- The 79 MB `http-core.bundle` archive and unrelated acquisition snapshots.
- Old phase-specific README files, setup patch artefacts and CI workflow files.

None of this is deleted from the original branch. The goal is to stop every new experiment from inheriting the entire history of scaffolding.

## Data handling

The five curated HTTP Core episode bundles and latest proposition reference are retained with their source context and provenance. The generated NEH-8D corpus is delivered as a companion versioned data archive rather than as a large binary in this Git tree. Its manifest records file sizes and SHA-256 digests.

## Scope boundary

This cleanup does not claim that a full end-to-end LLM benchmark run has already happened. The inherited LLM extraction runner supports proposition candidate extraction; the companion NEH-8D package adds a broader reconstruction prompt/contract and provider runner. The numerical baseline results are not live LLM scores.