from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "discover_http_core_episodes.py"
if not SCRIPT.exists():
    SCRIPT = Path(__file__).resolve().parents[1] / "discover_http_core_episodes.py"
spec = importlib.util.spec_from_file_location("discover_http_core_episodes", SCRIPT)
module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = module
spec.loader.exec_module(module)


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return result.stdout.strip()


def commit(repo: Path, message: str) -> None:
    git(repo, "add", ".")
    git(repo, "commit", "-m", message)


def make_repo(tmp_path: Path) -> tuple[Path, str, str]:
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", str(repo)], check=True, capture_output=True)
    git(repo, "config", "user.name", "Test Author")
    git(repo, "config", "user.email", "test@example.org")

    (repo / "draft-ietf-httpbis-test.xml").write_text(
        "<section>Client SHOULD send request.</section>\n", encoding="utf-8"
    )
    commit(repo, "Initial specification")
    base = git(repo, "rev-parse", "HEAD")

    git(repo, "checkout", "-b", "feature")
    (repo / "draft-ietf-httpbis-test.xml").write_text(
        "<section>Client MUST send request.</section>\n", encoding="utf-8"
    )
    commit(repo, "Strengthen wording (fixes #42)")
    feature = git(repo, "rev-parse", "HEAD")

    git(repo, "checkout", "-b", "main", base)
    git(repo, "merge", "--no-ff", "feature", "-m", "Merge pull request #123 from test/feature")
    return repo, base, feature


def test_discovers_xml_change_pr_merge_and_issue_reference(tmp_path: Path) -> None:
    repo, _base, _feature = make_repo(tmp_path)
    output = tmp_path / "output"
    manifest = module.run_discovery(repo, output)

    assert manifest["pr_merge_candidate_count"] == 1
    assert manifest["pr_candidates_with_net_spec_xml_change"] == 1
    assert manifest["commit_count_likely_spec_xml"] >= 2

    pr_rows = module.read_csv(output / "pr_episode_candidates.csv")
    assert pr_rows[0]["pr_number"] == "123"
    assert pr_rows[0]["issue_refs_candidate"] == "42"
    assert pr_rows[0]["possible_bcp14_keyword_change"] == "True"
    assert pr_rows[0]["patch_analysis_status"] == "deferred_until_candidate_shortlisted"

    issue_rows = module.read_csv(output / "issue_linked_commit_candidates.csv")
    assert any(row["issue_number_candidate"] == "42" for row in issue_rows)


def test_merge_and_non_merge_xml_commits_are_scanned_in_single_inventory(tmp_path: Path) -> None:
    repo, _base, feature = make_repo(tmp_path)
    records = module.scan_xml_commits(repo)
    heads = git(repo, "rev-parse", "HEAD")
    assert feature in records
    assert heads in records
    assert len(records[heads]["parents"]) == 2
    assert "draft-ietf-httpbis-test.xml" in records[heads]["xml_files"]


def test_candidate_building_defers_full_patch_generation(tmp_path: Path, monkeypatch) -> None:
    repo, _base, _feature = make_repo(tmp_path)
    commits = module.build_inventory(repo, module.scan_bcp14_signal_commits(repo))

    def forbidden_patch(*_args, **_kwargs):
        raise AssertionError("Phase 1 must not generate full patches during broad discovery")

    monkeypatch.setattr(module, "commit_patch", forbidden_patch)
    pr_rows, issue_rows = module.build_episode_candidates(repo, commits)
    assert pr_rows
    assert issue_rows
    assert pr_rows[0]["patch_analysis_status"] == "deferred_until_candidate_shortlisted"


def test_keyword_search_is_a_retrieval_signal_only() -> None:
    repo = None
    # The helper is deliberately lexical: it returns added/removed strings and
    # does not assign a normative-effect class.
    added, removed = module.modal_diff_signals(
        "- Client SHOULD send.\n+ Client MUST send.\n"
    )
    assert added == ["MUST"]
    assert removed == ["SHOULD"]
