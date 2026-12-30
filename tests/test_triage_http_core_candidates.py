import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "triage_http_core_candidates.py"
spec = importlib.util.spec_from_file_location("triage_http_core_candidates", SCRIPT)
triage = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(triage)


def test_parse_numstat():
    text = "12\t4\tdraft-a.xml\n-\t-\timage.bin\n3\t8\tdraft-b.xml\n"
    assert triage.parse_numstat(text) == (15, 12, 3)


def test_changed_lines_ignores_file_headers():
    diff = "--- a/file.xml\n+++ b/file.xml\n-old SHOULD text\n+new MUST text\n context\n"
    additions, deletions = triage.changed_lines(diff)
    assert additions == ["new MUST text"]
    assert deletions == ["old SHOULD text"]


def test_modal_terms_capture_compound_terms_once():
    values = triage.modal_terms(["A client SHOULD NOT send this.", "The server MUST act."])
    assert values == ["SHOULD NOT", "MUST"]


def test_split_paths():
    assert triage.split_paths("a.xml;b.xml;; c.xml ") == ["a.xml", "b.xml", "c.xml"]


def _candidate(cid, score, net=False, ancestry=False, scope=False, year="2020", file="semantics"):
    return {
        "candidate_id": cid,
        "triage_score": score,
        "net_bcp14_text_signal": net,
        "possible_bcp14_keyword_change": "True" if ancestry else "False",
        "scope_terms_in_changed_lines": ["only"] if scope else [],
        "subject_relevance_clues": [],
        "merge_date_author": year + "-01-01",
        "changed_spec_files_net_merge": f"draft-ietf-httpbis-{file}-latest.xml",
    }


def test_review_batch_is_deterministic_and_unique():
    rows = [
        _candidate("a", 12, net=True),
        _candidate("b", 8, ancestry=True),
        _candidate("c", 6, scope=True, file="cache"),
        _candidate("d", 2, year="2018", file="messaging"),
        _candidate("e", 1, year="2021", file="cache"),
    ]
    first = triage.select_review_batch(rows, target_size=5, seed=7)
    second = triage.select_review_batch(rows, target_size=5, seed=7)
    assert [r["candidate_id"] for r in first] == [r["candidate_id"] for r in second]
    assert len({r["candidate_id"] for r in first}) == len(first)
    assert len(first) == 5


def test_candidate_scoring_does_not_call_it_a_normative_change():
    # The score is a retrieval priority. The result uses evidence_tier/priority, not
    # a normative_change=true classification.
    row = {
        "candidate_id": "PR1-MERGE-abc",
        "merge_commit_sha": "a" * 40,
        "first_parent": "b" * 40,
        "changed_spec_files_net_merge": "draft-ietf-httpbis-semantics-latest.xml",
        "possible_bcp14_keyword_change": "False",
        "issue_refs_candidate": "12",
        "spec_commits_in_second_parent_ancestry": "1",
        "merge_subject": "Clarify request semantics",
    }
    # Mock Git calls by patching module functions.
    old_git_text = triage.git_text
    old_git_diff = triage.git_diff_filtered
    triage.git_text = lambda *a, **k: ("2\t1\tdraft-ietf-httpbis-semantics-latest.xml\n", "")
    triage.git_diff_filtered = lambda *a, **k: ("@@ -1 +1 @@\n-old request body\n+new request body only\n", "")
    try:
        feature, _ = triage.candidate_features(row, Path("."))
        assert feature["review_priority"] in {"high", "medium", "exploratory"}
        assert "normative_change" not in feature
        assert feature["evidence_tier"] == "scope_or_semantic_retrieval_signal"
    finally:
        triage.git_text = old_git_text
        triage.git_diff_filtered = old_git_diff
