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


def test_existing_requirement_family_ids_and_polarity_are_preserved():
    candidates = read_jsonl(AUDIT / "http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl")
    expected = {
        "EVALUATE": ("HTTP-006-FAM-EVALUATE", "positive"),
        "PROHIBITION": ("HTTP-006-FAM-PROHIBITION", "negative"),
        "RESPONSE": ("HTTP-006-FAM-RESPONSE", "positive"),
        "VALIDATOR": ("HTTP-006-FAM-VALIDATOR", "negative"),
    }
    for row in candidates:
        family = next((name for name in expected if f"PROP-{name}-" in row["proposition_id"]), None)
        if family:
            assert (row["requirement_family_id"], row["polarity"]) == expected[family]
    anomaly = [row for row in candidates if "ANOMALY" in row["proposition_id"]]
    assert len(anomaly) == 4
    assert all(row["requirement_family_id"] is None for row in anomaly)
    assert all("If-Modified-Since header field" in row["surface_text"] for row in anomaly)
    assert all("If-Unmodified-Since header field" not in row["surface_text"] for row in anomaly)
    assert all(row["actor"] is None for row in anomaly)


def test_core_families_cover_versions_003_through_006():
    candidates = read_jsonl(AUDIT / "http006_intermediate_proposition_span_candidates_v1_adjudicated.jsonl")
    families = ("EVALUATE", "PROHIBITION", "RESPONSE", "VALIDATOR")
    for version_order in range(2, 6):
        rows = [row for row in candidates if row["version_order"] == version_order and "ANOMALY" not in row["proposition_id"]]
        assert len(rows) == 4
        for family in families:
            assert any(row["proposition_id"] == f"HTTP-006-PROP-{family}-V{version_order:03d}" for row in rows)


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
    audit = json.loads((AUDIT / "http006_intermediate_span_audit_manifest_v2.json").read_text(encoding="utf-8"))
    assert audit["counts"]["ratified_candidate_spans"] == 20
    assert audit["counts"]["pending_candidate_spans"] == 16
    assert audit["source_integrity"]["all_20_ratified_candidate_spans_exact_in_pinned_rfcxml"] is True
    assert audit["checksum_correction"]["cross_check"]["match"] is True
    v5_manifest = json.loads((ANNOTATIONS / "adjudicated_proposition_reference_set_v5_manifest.json").read_text(encoding="utf-8"))
    assert v5_manifest["counts"]["http006_researcher_decisions"] == 11
