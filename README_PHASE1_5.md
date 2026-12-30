# HTTP Core Phase 1.5 — Candidate Triage

## Purpose

This package screens the 433 PR integration candidates from Phase 1 and creates a bounded human-review batch. It is designed to avoid the expensive full-patch generation that caused the first discovery script to run slowly.

**Important:** triage scores, BCP 14 matches and scope-language matches are retrieval signals only. The script does not determine whether a change is normative. Human inspection and source verification remain necessary.

## Install

Extract the package into the root of the existing `thesis` project. Merge the `scripts` and `tests` folders. The new files are:

```text
scripts/triage_http_core_candidates.py
tests/test_triage_http_core_candidates.py
```

No existing research files need to be replaced.

## Run

From PowerShell in the `thesis` project root:

```powershell
python -m pytest -q
python scripts/triage_http_core_candidates.py
```

Default input:

```text
data/processed/http_core/corpus_discovery/phase1/pr_episode_candidates.csv
```

Default local repository:

```text
data/raw/github/http-core/repo
```

Default output:

```text
data/processed/http_core/corpus_discovery/phase1_5
```

If your paths differ, pass `--repo`, `--input` or `--output` explicitly.

## Outputs

- `candidate_triage.csv`: all PR candidates plus derived retrieval features and screening scores.
- `review_batch.csv`: up to 60 candidates selected across four strata.
- `not_in_review_batch.csv`: all remaining candidates. They are **not excluded** from the corpus.
- `candidate_evidence.jsonl`: bounded changed-line evidence for candidates with matching lines or errors.
- `selection_manifest.json`: deterministic sampling seed, selection design, counts and cautions.
- `triage_errors.csv`: failed or truncated Git operations requiring attention.
- `phase1_5_report.md`: summary and highest-ranked candidates.

## Triage method

For each candidate, the script compares the PR merge commit to its first parent, restricted to the specification files listed in the Phase 1 candidate inventory. It first obtains a lightweight `--numstat` summary, then streams a filtered `git diff -G` result containing changes to uppercase BCP 14 terms and selected scope/actor/technical terms. Output is capped per candidate to protect memory and avoid unbounded merge diffs.

The review batch includes up to:

1. 30 candidates with uppercase BCP 14 terms changed in the net first-parent diff;
2. 15 candidates with an ancestry BCP 14 signal that is not visible in the net integration diff;
3. 10 candidates with non-keyword scope or semantic text signals;
4. a deterministic stratified audit sample across specification file families and years.

The exact counts may be lower if a stratum contains fewer candidates; the script tops up from the ranked remainder.

## Interpretation safeguards

- A changed `MUST` or `SHOULD` is not automatically a change in normative meaning.
- Normative meaning can change without uppercase BCP 14 terms changing.
- A first-parent net diff captures the integrated result, not every intermediate proposal or review.
- Candidate issue references are unverified hints.
- Scores are ranks for inspection, not probabilities or semantic classifications.
- The review batch is a screening aid, not a statistically representative final sample.
- Candidates outside `review_batch.csv` are not excluded from future analysis.

## Provenance

The script preserves the complete Phase 1 candidate CSV as its input and appends derived fields in new output files. It does not modify the Git repository, raw collection or Phase 1 outputs.
