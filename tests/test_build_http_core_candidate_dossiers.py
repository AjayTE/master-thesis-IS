from __future__ import annotations

import csv
import json
import subprocess
from pathlib import Path

import pytest

from scripts.build_http_core_candidate_dossiers import (
    extract_changed_lines,
    extract_patch_sections,
    keyword_counts,
    make_dossier_markdown,
    run,
    split_files,
)


def test_split_files_keeps_only_xml_paths():
    assert split_files("a.xml;b.xml;notes.md;folder\\c.XML") == [
        "a.xml", "b.xml", "folder/c.XML"
    ]


def test_extract_changed_lines_and_uppercase_bcp14_terms():
    patch = """diff --git a/a.xml b/a.xml
--- a/a.xml
+++ b/a.xml
@@ -1,2 +1,2 @@
- A client MUST generate a body.
+ A client SHOULD NOT generate a body.
"""
    added, removed = extract_changed_lines(patch)
    assert added == [" A client SHOULD NOT generate a body."]
    assert removed == [" A client MUST generate a body."]
    assert keyword_counts(added) == {"SHOULD NOT": 1}
    assert keyword_counts(removed) == {"MUST": 1}


def test_extract_patch_sections_captures_context():
    patch = """diff --git a/a.xml b/a.xml
index 111..222 100644
--- a/a.xml
+++ b/a.xml
@@ -1,3 +1,3 @@
 context line
-old requirement
+new requirement
 more context
"""
    sections = extract_patch_sections(patch)
    assert len(sections) == 1
    assert sections[0]["file"] == "a.xml"
    assert sections[0]["added_lines"] == ["new requirement"]
    assert sections[0]["removed_lines"] == ["old requirement"]
    assert " context line" in sections[0]["patch_lines"]


def test_make_dossier_markdown_escapes_issue_hint_pipe():
    metadata = {
        "candidate_id": "PR123-MERGE-test",
        "pr_number": "123",
        "pr_url": "https://github.com/httpwg/http-core/pull/123",
        "merge_commit_sha": "abc123",
        "merge_date_author": "2020-01-01T00:00:00Z",
        "merge_subject": "Merge pull request #123",
        "first_parent": "first123",
        "second_parent": "second123",
        "spec_files": ["draft-ietf-httpbis-semantics-latest.xml"],
        "issue_hints": [{"issue_number": "456", "source": "commit_subject", "detail": "one | two"}],
        "patch_bytes": 42,
        "patch_sha256": "deadbeef",
        "added_bcp14_terms": {},
        "removed_bcp14_terms": {},
        "all_ancestry_commit_count": 1,
        "spec_ancestry_commit_count": 1,
        "spec_ancestry_commits": [],
    }
    markdown = make_dossier_markdown(metadata, [], "net_merge.patch")
    assert "| #456 | commit_subject | one \\| two |" in markdown


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip()


def commit_file(repo: Path, filename: str, content: str, message: str) -> None:
    path = repo / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    git(repo, "add", filename)
    git(repo, "commit", "-m", message)


def test_end_to_end_builds_dossier_without_modifying_repository(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", str(repo)], capture_output=True, check=True)
    git(repo, "config", "user.name", "Test User")
    git(repo, "config", "user.email", "test@example.com")

    commit_file(repo, "draft-ietf-httpbis-semantics-latest.xml", "<p>A client MAY send a body.</p>\n", "initial specification")
    main_branch = git(repo, "branch", "--show-current")

    git(repo, "switch", "-c", "feature/example")
    commit_file(repo, "draft-ietf-httpbis-semantics-latest.xml", "<p>A client SHOULD NOT send a body.</p>\n", "Clarify request body handling")
    second_parent = git(repo, "rev-parse", "HEAD")

    git(repo, "switch", main_branch)
    commit_file(repo, "README.md", "independent mainline change\n", "unrelated mainline change")
    first_parent = git(repo, "rev-parse", "HEAD")
    git(repo, "merge", "--no-ff", "feature/example", "-m", "Merge pull request #123 from example/feature")
    merge_sha = git(repo, "rev-parse", "HEAD")

    input_csv = tmp_path / "review_batch.csv"
    fields = [
        "candidate_id", "pr_number", "merge_commit_sha", "merge_date_author", "merge_date_committer",
        "merge_subject", "first_parent", "second_parent", "issue_refs_candidate", "issue_ref_source_commits",
        "changed_spec_files_net_merge", "spec_commits_in_second_parent_ancestry", "all_second_parent_ancestry_commits",
        "possible_bcp14_keyword_change", "bcp14_signal_commits", "patch_analysis_status", "candidate_status",
        "interpretation_warning", "pr_url", "net_added_lines", "net_deleted_lines", "net_changed_spec_files",
        "added_modal_terms", "removed_modal_terms", "scope_terms_in_changed_lines", "condition_terms_in_changed_lines",
        "actor_scope_terms_in_changed_lines", "subject_relevance_clues", "editorial_title_clues", "net_bcp14_text_signal",
        "evidence_tier", "triage_score", "review_priority", "triage_reasons", "diff_status", "triage_errors",
        "screening_stratum",
    ]
    row = {
        "candidate_id": "PR123-MERGE-test",
        "pr_number": "123",
        "merge_commit_sha": merge_sha,
        "merge_date_author": "2020-01-01T00:00:00Z",
        "merge_date_committer": "2020-01-01T00:00:00Z",
        "merge_subject": "Merge pull request #123 from example/feature",
        "first_parent": first_parent,
        "second_parent": second_parent,
        "issue_refs_candidate": "456",
        "issue_ref_source_commits": "",
        "changed_spec_files_net_merge": "draft-ietf-httpbis-semantics-latest.xml",
        "spec_commits_in_second_parent_ancestry": "1",
        "all_second_parent_ancestry_commits": "1",
        "possible_bcp14_keyword_change": "True",
        "bcp14_signal_commits": second_parent[:12],
        "patch_analysis_status": "deferred",
        "candidate_status": "review_required",
        "interpretation_warning": "test",
        "pr_url": "https://github.com/httpwg/http-core/pull/123",
        "net_added_lines": "1",
        "net_deleted_lines": "1",
        "net_changed_spec_files": "1",
        "added_modal_terms": "SHOULD NOT",
        "removed_modal_terms": "MAY",
        "scope_terms_in_changed_lines": "client;body",
        "condition_terms_in_changed_lines": "",
        "actor_scope_terms_in_changed_lines": "client",
        "subject_relevance_clues": "request",
        "editorial_title_clues": "",
        "net_bcp14_text_signal": "True",
        "evidence_tier": "net_bcp14_text_signal",
        "triage_score": "10",
        "review_priority": "high",
        "triage_reasons": "keyword signal",
        "diff_status": "ok",
        "triage_errors": "",
        "screening_stratum": "net_bcp14_text_signal",
    }
    with input_csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(row)

    evidence = tmp_path / "candidate_evidence.jsonl"
    evidence.write_text(json.dumps({"candidate_id": "PR123-MERGE-test", "added_changed_lines": ["A client SHOULD NOT send a body."]}) + "\n", encoding="utf-8")
    output = tmp_path / "phase1_6"

    original_head = git(repo, "rev-parse", "HEAD")
    code = run(tmp_path, repo, input_csv, output, evidence, 30, 5, False)
    assert code == 0
    assert git(repo, "rev-parse", "HEAD") == original_head

    dossier = output / "dossiers" / "PR123"
    assert (dossier / "net_merge.patch").is_file()
    assert (dossier / "README.md").is_file()
    assert (dossier / "metadata.json").is_file()
    assert (dossier / "ancestry_commits_all.csv").is_file()
    assert (dossier / "ancestry_commits_spec_files.csv").is_file()
    patch = (dossier / "net_merge.patch").read_text(encoding="utf-8")
    assert "SHOULD NOT" in patch
    report = (output / "phase1_6_report.md").read_text(encoding="utf-8")
    assert "Dossiers generated successfully: 1" in report


def test_rejects_nonempty_output_directory_without_force(tmp_path: Path):
    # The guard is exercised through the run() input validation; a missing repo
    # or input file should fail before touching existing output content.
    output = tmp_path / "existing"
    output.mkdir()
    (output / "keep.txt").write_text("preserve", encoding="utf-8")
    repo = tmp_path / "repo"
    (repo / ".git").mkdir(parents=True)
    input_csv = tmp_path / "review_batch.csv"
    input_csv.write_text("candidate_id,pr_number,merge_commit_sha,merge_subject,first_parent,second_parent,changed_spec_files_net_merge,pr_url\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="Output directory is not empty"):
        run(tmp_path, repo, input_csv, output, None, 10, 5, False)
    assert (output / "keep.txt").read_text(encoding="utf-8") == "preserve"
