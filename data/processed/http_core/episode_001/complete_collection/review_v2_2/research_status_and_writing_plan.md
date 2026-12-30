# HTTP-EPISODE-001 — Research status and writing plan

**Status date:** 30 December 2026

## Where the project stands

### Working or substantially completed

- Local Git clone of `httpwg/http-core`.
- Reconstructed Git dossier for the GET/DELETE episode.
- Commit classification field and regression tests.
- Public GitHub issue/PR collection for issues #202/#258 and PRs #250/#300.
- 127 normalized source records and collection manifest.
- Nine commits changing the target XML recovered through PR ancestry, including `4972b14d`.
- Review packet containing 56 text-bearing records and 58 timeline events.
- First collaborative human–LLM calibration on 12 purposively selected records.
- Independent second-annotator submission for the same 12 records.
- Codebook revisions through v2.2.

### Not yet completed

- Independent two-human annotation on a fresh sample.
- Unit-segmentation agreement analysis and categorical reliability analysis.
- Adjudicated human reference dataset.
- Annotation of the remaining 44 text-bearing records.
- Expansion to additional standards-development episodes or a second corpus.
- LLM extraction and evidence-linking system.
- Conventional retrieval/classification baselines.
- Quantitative evaluation, error analysis, ablation studies, and generalization tests.
- Final paper narrative and submission package.

## How to describe the existing annotations

The first 12-record annotation set was produced collaboratively by the primary researcher and an LLM. A second human independently annotated the same source records. This is useful as a calibration exercise and as an exploratory comparison between an AI-assisted annotation workflow and an independent human annotator.

It should not be described as a clean two-human independent reliability study. The primary researcher can become a conventional independent human annotator on a fresh sample by annotating that sample without LLM suggestions or discussion before submitting their labels. The second human should do the same, independently.

## Recommended next phases

1. Freeze codebook v2.2.
2. Select a fresh, varied sample from the remaining 44 records. A small initial sample can test the revised rules; if feasible, expand the double-coded subset for more stable agreement estimates.
3. Have two humans independently identify units and labels without sharing answers or consulting an LLM on the selected records.
4. Preserve raw submissions, align unit spans, calculate suitable agreement statistics, and adjudicate disagreements.
5. Apply the frozen rules to the full 56-record corpus; maintain an adjudication log.
6. Expand to additional HTTP Core episodes selected by transparent inclusion criteria. A second standards-development corpus would strengthen generalization if scope and resources allow.
7. Build the LLM-assisted pipeline and evaluate it against adjudicated human references, with conventional baselines and error analysis.
8. Conduct ablation and held-out episode tests before making generalization claims.

## When to write

Writing should begin before the experiments are finished, but the final manuscript should not be frozen yet.

**Can be drafted now:**
- Introduction: problem motivation and research gap, subject to a proper related-work review.
- Research questions and scope.
- Background on HTTP standards development and the selected case.
- Data sources and initial collection/reconstruction pipeline.
- Initial case chronology as a motivating example.

**Should wait for completed methods and results:**
- Final annotation methodology and reliability claims.
- LLM system and experimental design.
- Results, comparative performance, ablations and error analysis.
- Discussion, threats to validity, conclusion and abstract.

## Progress estimate

Any percentage is only a planning heuristic. The project has a functioning data-collection pilot and a detailed first case, but the central computational method and its evaluation have not yet been built. It is therefore still in the early-to-middle research stage, not near final submission. A reasonable rough estimate is around one quarter of the total research effort, with substantial uncertainty. The manuscript's introductory and data/motivation sections can begin now; the results-driven final writing phase comes after annotation, expansion and evaluation.
