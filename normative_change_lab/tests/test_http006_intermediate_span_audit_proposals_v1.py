import json
from pathlib import Path

BASE = Path(__file__).parents[1] / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path: Path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_http006_intermediate_span_candidate_inventory_is_complete_and_pending():
    rows = read_jsonl(BASE / "http006_intermediate_proposition_span_candidates_v1.jsonl")
    assert len(rows) == 36
    assert len({row["proposition_id"] for row in rows}) == 36
    assert {row["version_order"] for row in rows} == set(range(2, 10))
    assert all(row["annotation_status"] == "unresolved" for row in rows)
    assert all(row["confidence"] is None for row in rows)


def test_four_core_requirement_families_are_present_at_each_context():
    rows = read_jsonl(BASE / "http006_intermediate_proposition_span_candidates_v1.jsonl")
    families = ("EVALUATE", "PROHIBITION", "RESPONSE", "VALIDATOR")
    for version_order in range(2, 10):
        ids = {row["proposition_id"] for row in rows if row["version_order"] == version_order}
        for family in families:
            assert f"HTTP-006-PROP-{family}-V{version_order:03d}" in ids


def test_field_name_anomaly_is_literal_and_limited_to_versions_004_through_007():
    rows = read_jsonl(BASE / "http006_intermediate_proposition_span_candidates_v1.jsonl")
    anomaly = [row for row in rows if "PROP-ANOMALY-IFMS-" in row["proposition_id"]]
    assert len(anomaly) == 4
    assert {row["version_order"] for row in anomaly} == {3, 4, 5, 6}
    assert all("If-Modified-Since header field" in row["surface_text"] for row in anomaly)
    assert all("If-Unmodified-Since header field" not in row["surface_text"] for row in anomaly)
    assert all(row["actor"] is None for row in anomaly)


def test_provenance_rows_join_one_to_one_and_remain_pending():
    candidates = read_jsonl(BASE / "http006_intermediate_proposition_span_candidates_v1.jsonl")
    provenance = read_jsonl(BASE / "http006_intermediate_span_provenance_v1_proposed.jsonl")
    assert len(provenance) == len(candidates) == 36
    indexed = {row["proposition_id"]: row for row in candidates}
    assert len(indexed) == 36
    for source in provenance:
        candidate = indexed[source["proposition_id"]]
        span = source["document_span"]
        assert source["adjudication_status"] == "pending_researcher_review"
        assert span["surface_text"] == candidate["surface_text"]
        assert span["surface_sha256"] == candidate["surface_sha256"]
        assert span["source_start"] < span["source_end"]
        assert span["line_start"] <= span["line_end"]
        assert span["offset_unit"] == "python_unicode_codepoint"
        assert span["alignment_status"] == "exact_match_in_pinned_raw_rfcxml"


def test_candidate_decision_bundles_cover_each_candidate_once_and_are_pending():
    candidates = read_jsonl(BASE / "http006_intermediate_proposition_span_candidates_v1.jsonl")
    decisions = read_jsonl(BASE / "http006_intermediate_span_decisions_v1_proposed.jsonl")
    assert len(decisions) == 9
    covered = [candidate_id for decision in decisions for candidate_id in decision["candidate_proposition_ids"]]
    assert len(covered) == 36
    assert len(set(covered)) == 36
    assert set(covered) == {row["proposition_id"] for row in candidates}
    assert all(decision["decision_status"] == "pending_researcher_review" for decision in decisions)
    assert [sum(d["batch_number"] == batch for d in decisions) for batch in (1, 2)] == [5, 4]


def test_verified_raw_anchor_is_used_for_pr_base_and_upstream_sync_candidates():
    rows = read_jsonl(BASE / "http006_intermediate_proposition_span_candidates_v1.jsonl")
    for version_order in (8, 9):
        subset = [row for row in rows if row["version_order"] == version_order]
        assert len(subset) == 4
        assert all(row["section"] == "field.if-unmodified-since" for row in subset)
