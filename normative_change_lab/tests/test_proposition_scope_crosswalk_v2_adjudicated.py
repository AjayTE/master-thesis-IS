import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"
CROSSWALK = AUDIT / "proposition_scope_crosswalk_v2_adjudicated.jsonl"
DECISIONS = AUDIT / "proposition_scope_review_decisions_v2_ratified.jsonl"
GOLD = ROOT / "corpus" / "annotations" / "adjudicated_propositions_v4.jsonl"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_ratified_scope_crosswalk_covers_original_sixteen_without_rewriting_gold():
    rows = read_jsonl(CROSSWALK)
    gold = read_jsonl(GOLD)
    ids = {x["proposition_id"] for x in gold if x["episode_id"] in {"HTTP-003", "HTTP-004"}}
    assert len(rows) == 16
    assert {x["proposition_id"] for x in rows} == ids
    assert all(x["scope_adjudication_status"] == "researcher_ratified" for x in rows)
    assert len(gold) == 46


def test_ratified_evaluation_split_is_seven_focal_and_nine_contextual():
    rows = read_jsonl(CROSSWALK)
    focal = [x for x in rows if x["evaluation_stratum"] == "focal_requirement_change"]
    contextual = [x for x in rows if x["evaluation_stratum"] == "adjacent_or_contextual_control"]
    assert len(focal) == 7
    assert len(contextual) == 9
    assert all(x["scope_decision_ids"] for x in rows)


def test_all_sixteen_keep_full_snapshot_blob_and_exact_span_provenance():
    rows = read_jsonl(CROSSWALK)
    for row in rows:
        anchor = row["version_source_anchor"]
        assert anchor["git_blob_sha1"]
        assert anchor["source_document_sha256"]
        assert anchor["source_document_uri"].startswith("https://github.com/httpwg/http-core/blob/")
        assert anchor["source_start"] is not None
        assert anchor["source_end"] > anchor["source_start"]
        assert anchor["surface_sha256"]
        assert anchor["alignment_status"] == "exact_match_in_pinned_raw_rfcxml"
        assert anchor["version_context_snapshot_record"]["snapshot_is_commit_pinned"] is True


def test_curated_excerpt_coverage_is_not_confused_with_full_snapshot_coverage():
    rows = read_jsonl(CROSSWALK)
    assert sum(x["version_source_anchor"]["target_span_covered_by_curated_context_excerpt"] for x in rows) == 11
    assert sum(not x["version_source_anchor"]["target_span_covered_by_curated_context_excerpt"] for x in rows) == 5


def test_five_existing_episode_level_evidence_and_source_gaps_remain_explicit():
    rows = read_jsonl(CROSSWALK)
    missing = {
        "HTTP-003-PROP-57fde11878ca3553a5cb",
        "HTTP-004-PROP-d9075c4df6d62fbc607b",
        "HTTP-004-PROP-7783be8876a8c5421d4b",
        "HTTP-004-PROP-e7bc4a1941cd7da3b4af",
        "HTTP-004-PROP-bb802417e90a0d55fe5f",
    }
    for row in rows:
        if row["proposition_id"] in missing:
            assert row["existing_evidence_ids"] == []
            assert row["existing_source_record_ids"] == []
            assert row["version_source_anchor"]["git_blob_sha1"]


def test_http003_context_propositions_are_paired_with_focal_stored_response_nodes():
    rows = {x["proposition_id"]: x for x in read_jsonl(CROSSWALK)}
    pairs = [
        ("HTTP-003-PROP-460406779f2804f2833e", "HTTP-003-PROP-bb3b51ed7ad9689f7e69"),
        ("HTTP-003-PROP-86c4acf9193ec661d892", "HTTP-003-PROP-0a3f994fe34424d00a6f"),
        ("HTTP-003-PROP-e383eba8204c2d830c19", "HTTP-003-PROP-310c1475d8c6eef8b0eb"),
        ("HTTP-003-PROP-220981d5f9aa705a101b", "HTTP-003-PROP-1d9a46c5b2823070ad53"),
    ]
    for context_id, focal_id in pairs:
        assert rows[context_id]["scope_role"] == "necessary_conditional_context"
        assert rows[context_id]["context_for_proposition_ids"] == [focal_id]
        assert rows[context_id]["evaluation_stratum"] == "adjacent_or_contextual_control"
        assert rows[focal_id]["evaluation_stratum"] == "focal_requirement_change"


def test_five_ratification_decisions_are_recorded_and_linked():
    decisions = read_jsonl(DECISIONS)
    rows = read_jsonl(CROSSWALK)
    assert len(decisions) == 5
    assert all(x["status"] == "researcher_ratified" for x in decisions)
    assert all(x["ratification"]["ratified_on"] == "2027-01-01" for x in decisions)
    allowed = {x["decision_id"] for x in decisions}
    assert all(set(row["scope_decision_ids"]).issubset(allowed) for row in rows)
