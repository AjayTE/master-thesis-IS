# Phase 1.6 — HTTP Core candidate evidence dossiers (v1.0.1)

## Purpose

Build a reproducible evidence dossier for every candidate in the Phase 1.5 `review_batch.csv` (normally 60 candidates). The script uses the existing local Git clone and does not access GitHub or modify the repository.

This phase creates evidence for human screening. It does **not** decide whether a PR made a normative change.

## Installation

Extract/merge the package into the root of the existing `thesis` project. It adds:

```text
thesis/
├── scripts/
│   └── build_http_core_candidate_dossiers.py
├── tests/
│   └── test_build_http_core_candidate_dossiers.py
└── README_PHASE1_6.md
```

Do not replace any existing research scripts. The new script has a distinct filename.

## Run

From PowerShell in the `thesis` project root:

```powershell
python -m pytest -q
python scripts/build_http_core_candidate_dossiers.py
```

The full test suite should include the five new tests in addition to the existing tests. The script prints progress for each candidate. The package does not replace existing `scripts/__init__.py` or `tests/__init__.py` files.

## Default inputs

- Local repository: `data/raw/github/http-core/repo`
- Review batch: `data/processed/http_core/corpus_discovery/phase1_5/review_batch.csv`
- Phase 1.5 evidence: `data/processed/http_core/corpus_discovery/phase1_5/candidate_evidence.jsonl`

The script validates the actual CSV schema before starting. Paths can be overridden with `--repo`, `--input`, `--evidence`, and `--output`.

## Output

```text
data/processed/http_core/corpus_discovery/phase1_6/
├── dossiers/
│   ├── PR153/
│   │   ├── README.md
│   │   ├── metadata.json
│   │   ├── net_merge.patch
│   │   ├── changed_sections.md
│   │   ├── ancestry_commits_all.csv
│   │   └── ancestry_commits_spec_files.csv
│   └── ...
├── candidate_screening_index.csv
├── screening_decisions_template.csv
├── phase1_6_errors.csv
├── phase1_6_manifest.json
├── phase1_6_report.md
└── phase1_6_review_bundle.zip
```

Each `net_merge.patch` is the complete first-parent net diff for the specification XML paths listed in the Phase 1.5 candidate row, subject to the 25 MB safety limit. The patch SHA-256 is recorded in `metadata.json` and the manifest.

`ancestry_commits_all.csv` lists commits reachable from the PR's second parent but not its first parent. `ancestry_commits_spec_files.csv` lists commits in that ancestry that touch the candidate's specification XML paths. Merge integration diffs and branch ancestry are distinct evidence views; neither alone reconstructs every review decision.

## Safety and reproducibility

- No GitHub API calls or network access are made.
- The local Git repository is read-only.
- Existing Phase 1 and Phase 1.5 outputs are not overwritten.
- The script refuses to write into a non-empty Phase 1.6 output directory unless `--force` is provided.
- A Git operation has a 180-second default timeout.
- A patch larger than 25 MB is recorded as an error rather than silently truncated. Increase the limit with `--max-patch-mb 60` if justified.
- Use `--timeout 360` if the local disk is unusually slow.
- Errors are recorded per candidate; a partial run returns exit code 2.

To rebuild an existing output directory:

```powershell
python scripts/build_http_core_candidate_dossiers.py --force
```

Review the generated output before using `--force`; it rewrites matching files but does not delete unrelated stale files from the output directory.

## Human screening rules

For each candidate, review the PR's full net patch, changed sections, ancestry records, issue-reference hints, and (in the next collection phase) the relevant discussion records. The reviewer should record:

- whether the candidate is an eligible episode;
- whether a substantive normative proposition changed;
- the best-supported change type (or editorial-only / no normative change);
- whether discussion evidence is sufficient;
- whether the issue reference has been verified;
- a concise rationale with source evidence.

Candidate priority, BCP 14 keyword changes, triage scores, and issue references are retrieval signals only. Do not treat them as model predictions, probabilities, verified issue links, or normative-change labels. PR approval/merge is not proof of working-group consensus.

## Validation performed on this package

The package includes six tests covering path parsing, changed-line and uppercase BCP 14 extraction, patch-hunk context capture, safe Markdown escaping of issue-reference details, a synthetic Git PR-merge end-to-end run, and the non-empty-output safety guard. The v1.0.1 release fixes a Python 3.11 syntax issue in issue-hint rendering. These tests passed in the package build environment. The first run against the user's full local HTTP Core clone is the integration test.
