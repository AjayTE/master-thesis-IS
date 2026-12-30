# Phase 1 — HTTP Core corpus discovery

This package performs an **offline, read-only census** of the local `httpwg/http-core` Git clone. It does not call GitHub, modify the clone, overwrite the existing episode dossier, or decide whether a textual change is normatively substantive.

## Install

Copy:

- `discover_http_core_episodes.py` into the project's `scripts/` folder.
- `test_discover_http_core_episodes.py` into the project's `tests/` folder.

Expected layout:

```text
thesis/
├── scripts/
│   └── discover_http_core_episodes.py
├── tests/
│   └── test_discover_http_core_episodes.py
└── data/
    └── raw/github/http-core/repo/
```

The script uses only the Python standard library. The test uses pytest, which is already part of the project's test setup.

## Run

From the project root in PowerShell:

```powershell
python -m pytest -q
python scripts/discover_http_core_episodes.py
```

If the clone is in a different location:

```powershell
python scripts/discover_http_core_episodes.py --repo "C:\path\to\http-core\repo"
```

## Output

By default, output is written to:

```text
data/processed/http_core/corpus_discovery/phase1/
```

Files:

- `xml_commit_inventory.csv` — commits changing XML, with likely HTTPbis specification files flagged.
- `xml_file_inventory.csv` — XML paths observed in history, commit counts and date bounds.
- `pr_episode_candidates.csv` — PR integration merge candidates, net changed specification XML, second-parent ancestry counts and issue-reference hints.
- `issue_linked_commit_candidates.csv` — specification-XML commits with issue-number references in commit messages.
- `corpus_discovery.json` — machine-readable copy of the inventories and manifest.
- `phase1_discovery_report.md` — summary, counts and methodological cautions.

## Important interpretation rules

1. `draft-ietf-httpbis-*.xml` is a discovery heuristic for likely specification source files, not a complete guarantee. Inspect `xml_file_inventory.csv` for other relevant source XML files.
2. A generic `#123` in a commit message is a candidate issue reference, not a verified issue association. Pull-request numbers are excluded from the generic issue-reference pass when detected as PR merge references.
3. PR candidates are derived from merge commits whose subjects or messages identify a pull request. Squash merges, rebase merges, unmerged PRs and PRs without explicit merge metadata may require GitHub API discovery in a later phase.
4. First-parent merge diffs capture the net tree change brought into the target branch. They do not reconstruct every intermediate proposal or reviewer decision.
5. Uppercase BCP 14 keyword additions/removals are retrieval hints only. They are **not** normative-effect classifications. Semantic interpretation requires comparison of actor, modality, action, object, scope, conditions and context.
6. The script inventories candidates. It does not automatically declare an episode eligible, establish consensus, or select the final evaluation set.

## Tests

The included tests build a temporary Git repository and verify XML-change discovery, PR merge identification, issue-reference extraction and modal-keyword signal extraction. They do not substitute for running the script against the user's full local clone.
