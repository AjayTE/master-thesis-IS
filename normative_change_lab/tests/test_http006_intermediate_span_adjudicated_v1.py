import json
from pathlib import Path

ROOT = Path(__file__).parents[1]
ANNOTATIONS = ROOT / "corpus" / "annotations"
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path: Path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_v5_preserves_v4_and_adds_only_twenty_unique_http006_spans():
    v4 = read_jsonl(ANNOTATIONS / "adjudicated_propositions_v4.jsonl")
    v5 = read_jsonl(ANNOTATIONS / "adjudicated_propositions_v5.jsonl")
    assert len(v4) == 46
    assert len(v5) == 66
    assert [row["proposition_id"] for row in v5[:46]] == [row["proposition_id"] for row in v4]
    additions = v5[46:]
    assert len(additions) == 20
    assert all(row["episode_id"] == "HTTP-006" for row in additions)
    assert len({row["proposition_id"] for row in v5}) == 66


def test_batch_one_candidate_and_provenance_rows_are_researcher_ratified():
    candidates = read_jsonl(AUDIT / "http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl")
    provenance = read_jsonl(ANNOTATIONS / "http006_intermediate_span_provenance_v1_adjudicated.jsonl")
    decisions = read_jsonl(AUDIT / "http006_intermediate_span_decisions_v1_adjudicated.jsonl")
    assert len(candidates) == len(provenance) == 20
    assert len(decisions) == 5
    assert all(row["annotation_status"] == "adjudicated" for row in candidates)
    assert all(row["adjudication_status"] == "researcher_ratified" for row in provenance)
    assert all(row["decision_status"] == "researcher_ratified" for row in decisions)
    assert sum(row["candidate_count"] for row in decisions) == 20


def test_core_families_and_literal_anomaly_remain_separate():
    candidates = read_jsonl(AUDIT / "http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl")
    core_families = ("EVALUATE", "PROHIBITION", "RESPONSE", "VALIDATOR")
    for version_order in range(2, 6):
        rows = [row for row in candidates if row["version_order"] == version_order and "ANOMALY" not in row["proposition_id"]]
        assert len(rows) == 4
        for family in core_families:
            assert any(row["proposition_id"] == f"HTTP-006-PROP-{family}-V{version_order:03d}" for row in rows)
    anomalies = [row for row in candidates if "ANOMALY" in row["proposition_id"]]
    assert len(anomalies) == 4
    assert {row["version_order"] for row in anomalies} == {3, 4, 5, 6}
    assert all("If-Modified-Since header field" in row["surface_text"] for row in anomalies)
    assert all("If-Unmodified-Since header field" not in row["surface_text"] for row in anomalies)
    assert all(row["actor"] is None for row in anomalies)


def test_adjudicated_source_provenance_uses_exact_surface_and_corrected_hashes():
    candidates = read_jsonl(AUDIT / "http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl")
    provenance = read_jsonl(ANNOTATIONS / "http006_intermediate_span_provenance_v1_adjudicated.jsonl")
    indexed = {row["proposition_id"]: row for row in candidates}
    assert len(indexed) == 20
    for source in provenance:
        candidate = indexed[source["proposition_id"]]
        assert source["document_span"]["surface_text"] == candidate["surface_text"]
        assert source["document_span"]["surface_sha256"] == candidate["surface_sha256"]
        assert source["source_document_sha256"]
        assert source["git_blob_sha1"]
        assert source["document_span"]["alignment_status"] == "exact_match_in_immutable_commit_pinned_raw_rfcxml"
        assert source["adjudication_status"] == "researcher_ratified"


def test_v2_integrity_manifest_records_corrected_hash_check_and_batch_status():
    manifest = json.loads((AUDIT / "http006_intermediate_span_audit_manifest_v2.json").read_text(encoding="utf-8"))
    assert manifest["counts"]["ratified_candidate_spans"] == 20
    assert manifest["counts"]["pending_candidate_spans"] == 16
    assert manifest["source_integrity"]["all_20_ratified_candidate_spans_exact_in_pinned_rfcxml"] is True
    assert manifest["checksum_correction"]["cross_check"]["match"] is True
