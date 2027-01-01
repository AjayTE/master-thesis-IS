import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"
ANNOTATIONS = ROOT / "corpus" / "annotations"
EPISODES = ROOT / "corpus" / "episodes"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_eight_claim_rows_and_decisions_are_pending_in_two_batches():
    rows = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    decisions = read_jsonl(AUDIT / "http004_claim_proposition_source_decisions_v1_proposed.jsonl")
    assert len(rows) == len(decisions) == 8
    expected = {f"HTTP-004-C{i:02d}" for i in range(1, 9)}
    assert {r["claim_id"] for r in rows} == expected
    assert {r["claim_id"] for r in decisions} == expected
    assert all(r["status"] == "pending_researcher_review" for r in rows)
    assert all(d["decision"] == "pending" and d["status"] == "pending_researcher_ratification" for d in decisions)
    assert {d["review_batch"] for d in decisions} == {"batch_1", "batch_2"}
    assert sum(d["review_batch"] == "batch_1" for d in decisions) == 5
    assert sum(d["review_batch"] == "batch_2" for d in decisions) == 3


def test_direct_links_have_exact_shared_evidence_overlap_and_source_state():
    rows = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    claims = {r["claim_id"]: r for r in json.loads((EPISODES / "HTTP-004" / "claims.json").read_text())}
    evidence = {r["evidence_id"]: r for r in read_jsonl(EPISODES / "HTTP-004" / "evidence.jsonl")}
    contexts = {r["input_id"]: r for r in read_jsonl(EPISODES / "HTTP-004" / "versioned_requirement_contexts_v1_1.jsonl")}
    gold = {r["proposition_id"]: r for r in read_jsonl(ANNOTATIONS / "adjudicated_propositions_v6.jsonl") if r["episode_id"] == "HTTP-004"}
    gold_prov = {r["proposition_id"]: r for r in read_jsonl(ANNOTATIONS / "adjudicated_proposition_span_provenance_v1.jsonl") if r["proposition_id"].startswith("HTTP-004-")}
    candidates = {r["proposition_id"]: r for r in read_jsonl(AUDIT / "http004_proposition_lineage_candidates_v2_proposed.jsonl")}
    published_sources = {r["proposition_id"]: r for r in read_jsonl(AUDIT / "http004_proposition_lineage_source_provenance_v1.jsonl")}
    assert sum(len(r["proposed_proposition_links"]) for r in rows) == 16

    for row in rows:
        source_claim = claims[row["claim_id"]]
        assert set(row["episode_evidence_ids"]) == set(source_claim["evidence_ids"])
        for link in row["proposed_proposition_links"]:
            overlap = set(link["evidence_id_overlap"])
            assert overlap and overlap.issubset(set(row["episode_evidence_ids"]))
            assert link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim"
            assert link["source_span_sha256"] == link["source_surface_sha256"]
            assert link["version_context_id"] in contexts if link["version_context_id"] else link["version_role"] == "published_standard"
            if link["source_node_status"] == "researcher_ratified_adjudicated_span":
                prop = gold[link["proposition_id"]]
                prov = gold_prov[link["proposition_id"]]
                assert overlap.issubset(set(prop["evidence_ids"]))
                assert link["version_id"] == prop["version_id"] == prov["commit_sha"]
                assert link["document_locator"] == prov["document_locator"]
                assert link["source_document_sha256"] == prov["source_document_sha256"]
                assert hashlib.sha256(prop["surface_text"].encode("utf-8")).hexdigest() == link["source_surface_sha256"]
                assert link["git_blob_sha1"] == contexts[link["version_context_id"]]["blob_sha"]
            else:
                candidate = candidates[link["proposition_id"]]
                assert candidate["proposal_status"] == "pending_researcher_ratification"
                assert candidate["version_id"] == link["version_id"]
                assert candidate["document_locator"] == link["document_locator"]
                assert candidate["document_uri"] == link["source_document_uri"]
                assert candidate["git_blob_sha1"] == link["git_blob_sha1"]
                if link["version_context_id"]:
                    assert candidate["source_context_id"] == link["version_context_id"]
                else:
                    assert link["version_role"] == "published_standard"
                    assert candidate["candidate_role"] == "published_standard_continuation"
                    assert candidate["source_context_id"] == "HTTP-004-E03"
                    assert candidate["source_record_ids"] == []
                assert overlap.issubset(set(candidate["evidence_ids"]))
                assert link["source_record_ids"] == candidate["source_record_ids"]
                assert hashlib.sha256(candidate["surface_text"].encode("utf-8")).hexdigest() == link["source_surface_sha256"]
                if link["version_role"] == "published_standard":
                    published_source = published_sources[link["proposition_id"]]
                    assert published_source["exact_surface"] == candidate["surface_text"]
                    assert hashlib.sha256(published_source["exact_surface"].encode("utf-8")).hexdigest() == link["source_surface_sha256"]
                assert link["source_node_status"] == "source_verified_candidate_not_span_gold"
            context = contexts[link["version_context_id"]] if link["version_context_id"] else None
            if context:
                assert context["version_id"] == link["version_id"]
                assert context["document_locator"].split("#L")[0] == link["document_locator"].split("#L")[0]
                assert context["blob_sha"] == link["git_blob_sha1"]
                assert overlap.issubset(set(context["evidence_ids"]))
                source_text = " ".join(context["source_text"].split())
                focal_text = " ".join((gold.get(link["proposition_id"]) or candidates.get(link["proposition_id"]))["surface_text"].split())
                assert focal_text in source_text
            if link["version_role"] == "published_standard":
                assert link["source_record_ids"] == []
            else:
                assert link["source_record_ids"]


def test_contextual_links_have_no_shared_evidence_pointer_and_stay_candidate_only():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v1_proposed.jsonl")}
    for claim_id in ("HTTP-004-C01", "HTTP-004-C04"):
        links = rows[claim_id]["proposed_contextual_proposition_links"]
        assert len(links) == 1
        assert links[0]["proposition_id"] == "HTTP-004-PROP-RFC7230-REQUEST-LINE-8000"
        assert links[0]["evidence_id_overlap"] == []
        assert links[0]["context_evidence_ids"] == ["HTTP-004-E01"]
        assert links[0]["source_node_status"] == "source_verified_candidate_not_span_gold"
    assert rows["HTTP-004-C08"]["proposed_contextual_proposition_links"] == []


def test_distribution_and_conservative_unmapped_evidence_are_explicit():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v1_proposed.jsonl")}
    direct = {k: len(v["proposed_proposition_links"]) for k, v in rows.items()}
    contextual = {k: len(v["proposed_contextual_proposition_links"]) for k, v in rows.items()}
    assert direct == {
        "HTTP-004-C01": 2, "HTTP-004-C02": 0, "HTTP-004-C03": 1, "HTTP-004-C04": 6,
        "HTTP-004-C05": 2, "HTTP-004-C06": 2, "HTTP-004-C07": 3, "HTTP-004-C08": 0
    }
    assert contextual == {
        "HTTP-004-C01": 1, "HTTP-004-C02": 0, "HTTP-004-C03": 0, "HTTP-004-C04": 1,
        "HTTP-004-C05": 0, "HTTP-004-C06": 0, "HTTP-004-C07": 0, "HTTP-004-C08": 0
    }
    assert sum(map(len, (r["proposed_proposition_links"] for r in rows.values()))) == 16
    assert sum(map(len, (r["proposed_contextual_proposition_links"] for r in rows.values()))) == 2
    assert rows["HTTP-004-C01"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-004-E01"]
    assert rows["HTTP-004-C02"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-004-E02"]
    assert rows["HTTP-004-C04"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-004-E01"]
    assert rows["HTTP-004-C08"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-004-E01", "HTTP-004-E09"]


def test_workflow_and_discussion_claims_do_not_gain_focal_proposition_links():
    rows = {r["claim_id"]: r for r in read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v1_proposed.jsonl")}
    assert rows["HTTP-004-C02"]["proposed_proposition_links"] == []
    assert rows["HTTP-004-C02"]["proposed_contextual_proposition_links"] == []
    assert rows["HTTP-004-C08"]["proposed_proposition_links"] == []
    assert rows["HTTP-004-C08"]["proposed_contextual_proposition_links"] == []


def test_pr_base_is_not_inserted_as_chronological_predecessor():
    rows = read_jsonl(AUDIT / "http004_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    links = [link for row in rows for link in row["proposed_proposition_links"]]
    assert all(link["version_role"] != "pull_request_base" for link in links)
    assert all(link["version_id"] != "80883c3e9535af4d5250a089a8cf9d8febffaee3" for link in links)


def test_known_episode_evidence_claim_metadata_mismatches_are_not_rewritten_here():
    evidence = {r["evidence_id"]: r for r in read_jsonl(EPISODES / "HTTP-004" / "evidence.jsonl")}
    claims = {r["claim_id"]: r for r in json.loads((EPISODES / "HTTP-004" / "claims.json").read_text())}
    assert "HTTP-004-E04" in claims["HTTP-004-C05"]["evidence_ids"]
    assert "HTTP-004-C05" not in evidence["HTTP-004-E04"]["supports_claim_ids"]
    assert "HTTP-004-E05" in claims["HTTP-004-C06"]["evidence_ids"]
    assert "HTTP-004-C06" not in evidence["HTTP-004-E05"]["supports_claim_ids"]
    assert "HTTP-004-E08" in claims["HTTP-004-C04"]["evidence_ids"]
    assert "HTTP-004-C04" not in evidence["HTTP-004-E08"]["supports_claim_ids"]
    assert "HTTP-004-E01" in claims["HTTP-004-C08"]["evidence_ids"]
    assert "HTTP-004-C08" not in evidence["HTTP-004-E01"]["supports_claim_ids"]
