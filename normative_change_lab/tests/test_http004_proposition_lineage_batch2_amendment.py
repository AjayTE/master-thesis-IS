import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_batch_two_accepts_three_edges_and_supersedes_direct_publication_edge():
    adjudicated = read_jsonl(AUDIT / "http004_proposition_lineage_relations_v1_adjudicated.jsonl")
    decisions = read_jsonl(AUDIT / "http004_proposition_lineage_batch2_decisions_v1.jsonl")
    assert {row["relation_id"] for row in adjudicated} == {
        f"HTTP-004-LREL-{i:03d}" for i in range(1, 9)
    } | {"HTTP-004-LREL-010", "HTTP-004-LREL-011"}
    by_id = {row["relation_id"]: row for row in decisions}
    assert by_id["HTTP-004-LREL-006"]["status"] == "researcher_ratified"
    assert by_id["HTTP-004-LREL-007"]["status"] == "researcher_ratified"
    assert by_id["HTTP-004-LREL-008"]["status"] == "researcher_ratified"
    assert by_id["HTTP-004-LREL-009"]["status"] == "superseded_by_revised_proposal"


def test_draft19_proposal_is_preserved_and_two_replacement_edges_are_ratified():
    nodes = read_jsonl(AUDIT / "http004_proposition_lineage_candidates_v2_proposed.jsonl")
    proposal = read_jsonl(AUDIT / "http004_proposition_lineage_relations_v2_amendment_proposed.jsonl")
    adjudicated = read_jsonl(AUDIT / "http004_proposition_lineage_relations_v1_adjudicated.jsonl")
    decisions = read_jsonl(AUDIT / "http004_proposition_lineage_amendment1_decisions_v1.jsonl")
    node_ids = {row["proposition_id"] for row in nodes}
    assert "HTTP-004-PROP-I-D-19-URI-8000" in node_ids
    assert len(proposal) == 2
    assert all(row["status"] == "pending_researcher_ratification" for row in proposal)
    by_id = {row["relation_id"]: row for row in adjudicated}
    for relation_id in ("HTTP-004-LREL-010", "HTTP-004-LREL-011"):
        assert by_id[relation_id]["status"] == "researcher_ratified"
        assert by_id[relation_id]["source_proposition_id"] in node_ids
        assert by_id[relation_id]["target_proposition_id"] in node_ids
    assert {row["relation_id"] for row in decisions} == {"HTTP-004-LREL-010", "HTTP-004-LREL-011"}
    assert all(row["status"] == "researcher_ratified" for row in decisions)


def test_draft19_provenance_does_not_claim_unavailable_raw_hashes_or_episode_evidence():
    provenance = read_jsonl(AUDIT / "http004_proposition_lineage_draft19_source_provenance_v1.jsonl")
    assert len(provenance) == 1
    row = provenance[0]
    assert row["raw_offsets_available"] is False
    assert row["full_document_sha256"] is None
    assert row["git_blob_sha1"] is None
