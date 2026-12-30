# Phase 2 — Local Git reconstruction tool

The script `scripts/reconstruct_http_episode.py` analyses the local clone of `httpwg/http-core` without making GitHub API requests.

## Run

From the project root:

```cmd
python scripts/reconstruct_http_episode.py
```

Optional repository and output paths:

```cmd
python scripts/reconstruct_http_episode.py --repo data/raw/github/http-core/repo --out data/processed/http_core/episode_001/git_dossier
```

## Outputs

- `data/processed/http_core/episode_001/git_dossier/commit_inventory.json`
- `data/processed/http_core/episode_001/git_dossier/commit_inventory.csv`
- `data/processed/http_core/episode_001/git_dossier/reconstruction_report.md`
- `data/processed/http_core/episode_001/git_dossier/patches/*.patch`

The script records known commit prefixes from the manual investigation and discovers additional commits whose subjects reference issues #202, #258 or #300, or the relevant development branches. It also inventories all commits touching the target semantics XML within the configured date window.

The script is read-only with respect to the cloned repository. It does not acquire GitHub issue comments or pull-request review comments, and it does not infer issue resolution from commit messages. Those records must be acquired and annotated separately.

## Reproducibility note

The generated dossier records the local repository HEAD, author and committer timestamps, parent commits, changed files and patch files. Re-run after a repository update to regenerate the dossier.
