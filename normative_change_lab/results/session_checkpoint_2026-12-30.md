# Session checkpoint — 2026-12-30

## Concrete outputs

- Independent workspace: `normative_change_lab/`.
- Structured empirical corpus: 9 episode bundles.
- Additional screening memos: 7 prospect records.
- Candidate screening frame: 48 records, 40 provisional linkage keys.
- Machine-readable exports: episodes, claims, evidence and changes in JSONL/CSV.
- Tested baseline modules: BCP 14 surface-form candidate extraction, BM25 retrieval, classification/span/evidence-link metrics, and claim-evidence-change graph validation.
- Research protocol, data dictionary, source catalogue, quality gates, annotation codebook/template, experiment plan and paper outline.
- Direct source verification addendum for seven issue/process topics (including the IETF 104 decision record).

## Reproducibility checks actually run in this session

Command: `python -m unittest discover -s tests -v`

Result: 20 tests passed.

Command: `python scripts/audit_corpus.py`

Result: 9 episode bundles; 9 structurally valid; 0 structural errors; 0 structural warnings.

Command: `python scripts/export_corpus.py`

Result: 9 episodes, 45 claims, 44 evidence records, 12 proposed change records; 8 flat export files.

## Interpretation limits

- Referential integrity does not prove semantic entailment between source and claim.
- The 48-row frame is a screening pool; 40 linkage keys are provisional, not 40 validated independent episodes.
- Several candidate records still rely on inherited prior-session Git reconstruction or issue/final-RFC comparison. Exact PR diffs and draft boundaries remain to be verified.
- No model performance, human agreement or generalisation metric has been measured.
- The 50-unit annotation packet should be built only after the selected episode set and primary-source spans are stable.
