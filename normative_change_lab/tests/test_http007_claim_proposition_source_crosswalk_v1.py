import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"
ANNOTATIONS = ROOT / "corpus" / "annotations"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_crosswalk_proposal_and_decisions_cover_all_eight_claims_and_remain_pending():
    rows = read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    decisions = read_jsonl(AUDIT / "http007_claim_proposition_source_decisions_v1_proposed.jsonl")
    assert len(rows) == len(decisions) == 8
    expected = {f"HTTP-007-C{i:02d}" for i in range(1, 9)}
    assert {row["claim_id"] for row in rows} == expected
    assert {row["claim_id"] for row in decisions} == expected
    assert all(row["status"] == "pending_researcher_review" for row in rows)
    assert all(row["decision"] == "pending" for row in decisions)
    assert all(row["status"] == "pending_researcher_ratification" for row in decisions)


def test_direct_links_are_exact_shared_evidence_pointers_to_ratified_v6_propositions():
    rows = read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    gold = {p["proposition_id"]: p for p in read_jsonl(ANNOTATIONS / "adjudicated_propositions_v6.jsonl")
            if p["episode_id"] == "HTTP-007"}
    provenance = {p["proposition_id"]: p for p in read_jsonl(ANNOTATIONS / "http007_adjudicated_source_provenance_v1.jsonl")}
    assert sum(len(row["proposed_proposition_links"]) for row in rows) == 7
    for row in rows:
        claim_evidence = set(row["episode_evidence_ids"])
        for link in row["proposed_proposition_links"]:
            prop = gold[link["proposition_id"]]
            source = provenance[link["proposition_id"]]
            assert source["adjudication_status"] == "researcher_ratified"
            assert link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim"
            assert link["evidence_id_overlap"]
            assert set(link["evidence_id_overlap"]).issubset(claim_evidence)
            assert set(link["evidence_id_overlap"]).issubset(set(prop["evidence_ids"]))
            assert link["version_id"] == prop["version_id"] == source["version_id"]
            assert link["version_order"] == prop["version_order"] == source["version_order"]
            assert link["version_role"] == source["version_role"]
            assert link["version_context_id"] == source["version_context_id"]
            assert link["source_record_ids"] == prop["source_record_ids"]
            assert link["source_span_sha256"] == source["document_span"]["surface_sha256"]
            assert link["source_surface_sha256"] == prop["surface_sha256"]
            assert link["git_blob_sha1"] == source["git_blob_sha1"]
            assert link["source_document_sha256"] == source["source_document_sha256"]


def test_contextual_links_are_separate_and_have_no_evidence_overlap():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v1_proposed.jsonl")}
    contextual = [link for row in rows.values() for link in row["proposed_contextual_proposition_links"]]
    assert len(contextual) == 2
    assert all(link["evidence_id_overlap"] == [] for link in contextual)
    assert [x["proposition_id"] for x in rows["HTTP-007-C01"]["proposed_contextual_proposition_links"]] == [
        "HTTP-007-PROP-STATUS-UNDERSTANDING-V000"
    ]
    assert [x["proposition_id"] for x in rows["HTTP-007-C07"]["proposed_contextual_proposition_links"]] == [
        "HTTP-007-PROP-STATUS-UNDERSTANDING-V002"
    ]


def test_claim_link_distribution_and_unmapped_evidence_are_conservative():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v1_proposed.jsonl")}
    direct = {claim: len(row["proposed_proposition_links"]) for claim, row in rows.items()}
    contextual = {claim: len(row["proposed_contextual_proposition_links"]) for claim, row in rows.items()}
    assert direct == {
        "HTTP-007-C01": 0, "HTTP-007-C02": 1, "HTTP-007-C03": 1, "HTTP-007-C04": 0,
        "HTTP-007-C05": 2, "HTTP-007-C06": 2, "HTTP-007-C07": 0, "HTTP-007-C08": 1
    }
    assert contextual == {
        "HTTP-007-C01": 1, "HTTP-007-C02": 0, "HTTP-007-C03": 0, "HTTP-007-C04": 0,
        "HTTP-007-C05": 0, "HTTP-007-C06": 0, "HTTP-007-C07": 1, "HTTP-007-C08": 0
    }
    assert rows["HTTP-007-C01"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E01"]
    assert rows["HTTP-007-C04"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E04"]
    assert rows["HTTP-007-C07"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E08"]
    assert all(not row["evidence_ids_without_shared_proposition_pointer"] for claim, row in rows.items()
               if claim not in {"HTTP-007-C01", "HTTP-007-C04", "HTTP-007-C07"})


def test_base_head_merge_and_published_versions_are_not_collapsed():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v1_proposed.jsonl")}
    base, head = rows["HTTP-007-C06"]["proposed_proposition_links"]
    merge = rows["HTTP-007-C08"]["proposed_proposition_links"][0]
    assert base["version_role"] == "pr_base"
    assert head["version_role"] == "pr_head"
    assert merge["version_role"] == "merge_result"
    assert len({base["version_id"], head["version_id"], merge["version_id"]}) == 3
    assert rows["HTTP-007-C02"]["proposed_proposition_links"][0]["version_role"] == "published_predecessor_standard"
    assert rows["HTTP-007-C03"]["proposed_proposition_links"][0]["version_role"] == "published_standard"


def test_discussion_aggregate_is_context_only_and_workflow_metadata_is_not_normative():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http007_claim_proposition_source_crosswalk_v1_proposed.jsonl")}
    c07 = rows["HTTP-007-C07"]
    assert c07["proposed_proposition_links"] == []
    assert len(c07["proposed_contextual_proposition_links"]) == 1
    assert c07["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-007-E08"]
    c04 = rows["HTTP-007-C04"]
    assert c04["proposed_proposition_links"] == []
    assert c04["proposed_contextual_proposition_links"] == []
