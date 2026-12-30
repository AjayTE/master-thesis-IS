from __future__ import annotations

import os
import subprocess
from pathlib import Path

from scripts.reconstruct_http_episode import (
    parse_log_records,
    resolve_prefix,
    run_git,
    write_outputs,
)


def git(repo: Path, *args: str) -> None:
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = "2019-09-03T10:00:00+00:00"
    env["GIT_COMMITTER_DATE"] = "2019-09-03T10:00:00+00:00"
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, env=env)


def test_parse_log_records_preserves_fields_and_subject_delimiters():
    raw = "abc123\x1fparent1 parent2\x1fAuthor\x1fauthor@example.com\x1f2019-09-03T10:00:00+10:00\x1f2019-09-03T10:01:00+10:00\x1fFix issue | clarify wording"
    records = parse_log_records(raw)
    assert len(records) == 1
    assert records[0]["full_hash"] == "abc123"
    assert records[0]["parents"] == "parent1 parent2"
    assert records[0]["subject"] == "Fix issue | clarify wording"


def test_run_git_uses_repo_and_returns_output(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", str(repo)], check=True, capture_output=True)
    result = run_git(repo, ["rev-parse", "--is-inside-work-tree"])
    assert result.strip() == "true"


def test_reconstruction_writes_inventory_and_patch(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init")
    git(repo, "config", "user.name", "Test Author")
    git(repo, "config", "user.email", "test@example.com")

    target = repo / "draft-ietf-httpbis-semantics-latest.xml"
    target.write_text("<section>Original wording</section>\n", encoding="utf-8")
    git(repo, "add", target.name)
    git(repo, "commit", "-m", "Initial specification")

    target.write_text("<section>Revised wording for #202</section>\n", encoding="utf-8")
    git(repo, "add", target.name)
    git(repo, "commit", "-m", "Clarify GET body wording for #202")

    out = tmp_path / "out"
    summary = write_outputs(repo, out)

    assert (out / "commit_inventory.json").exists()
    assert (out / "commit_inventory.csv").exists()
    assert (out / "reconstruction_report.md").exists()
    assert summary["path_commit_count"] >= 1
    assert summary["selected_commit_count"] >= 1
    assert summary["patch_count"] >= 1


def test_missing_repo_fails_clearly(tmp_path: Path):
    missing = tmp_path / "not-a-repo"
    try:
        write_outputs(missing, tmp_path / "out")
    except RuntimeError as exc:
        assert "Repository not found" in str(exc)
    else:
        raise AssertionError("Expected a clear error for a missing repository")
