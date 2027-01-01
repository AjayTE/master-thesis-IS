import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"
EPISODE = ROOT / "corpus" / "episodes" / "HTTP-004"
NODES = AUDIT / "http004_proposition_lineage_candidates_v1.jsonl"
EDGES = AUDIT / "http004_proposition_lineage_relations_v1_proposed.jsonl"
PROVENANCE = AUDIT / "http004_proposition_lineage_source_provenance_v1.jsonl"
GOLD = ROOT / "corpus" / "annotations" / "adjudicated_propositions_v4.jsonl"
CONTEXTS = EPISODE / "versioned_requirement_contexts_v1_1.jsonl"
EVIDENCE = EPISODE / "evidence.jsonl"
CHANGES = EPISODE / "changes.json"


def read_jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def test_candidate_nodes_are_pending_and_preserve_existing_gold_separately():
    nodes = read_jsonl(NODES)
    gold = read_jsonl(GOLD)
    http004_gold = {x["proposition_id"] for x in gold if x["episode_id"] == "HTTP-004"}
    assert len(nodes) == 6
    assert len({x["proposition_id"] for x in nodes}) == 6
    assert all(x["proposal_status"] == "pending_researcher_ratification" for x in nodes)
    assert not ({x["proposition_id"] for x in nodes} & http004_gold)
    assert len(gold) == 46
    assert len(http004_gold) == 7


def test_candidate_commit_snapshots_match_exact_version_contexts():
    nodes = read_jsonl(NODES)
    contexts = {x["input_id"]: x for x in read_jsonl(CONTEXTS)}
    for node in nodes:
        if node["source_context_id"] is None:
            continue
        if node["source_context_id"] == "HTTP-004-E03":
            continue
        context = contexts[node["source_context_id"]]
        assert node["version_id"] == context["version_id"]
        assert node["document_locator"] == context["document_locator"]
        assert node["source_record_ids"] == context["source_record_ids"]
        assert node["evidence_ids"] == context["evidence_ids"]
        assert node["git_blob_sha1"] == context["blob_sha"]
        assert node["surface_text"] in context["source_text"]


def test_edges_resolve_and_all_evidence_ids_exist():
    nodes = {x["proposition_id"] for x in read_jsonl(NODES)}
    gold = {x["proposition_id"] for x in read_jsonl(GOLD) if x["episode_id"] == "HTTP-004"}
    valid_nodes = nodes | gold
    valid_evidence = {x["evidence_id"] for x in read_jsonl(EVIDENCE)}
    edges = read_jsonl(EDGES)
    assert len(edges) == 9
    assert len({x["relation_id"] for x in edges}) == 9
    for edge in edges:
        assert edge["source_proposition_id"] in valid_nodes
        assert edge["target_proposition_id"] in valid_nodes
        assert set(edge["supporting_episode_evidence_ids"]) <= valid_evidence
        assert edge["status"] == "pending_researcher_ratification"


def test_modal_force_is_retained_and_scope_changes_are_explicit():
    nodes = read_jsonl(NODES)
    gold = [x for x in read_jsonl(GOLD) if x["episode_id"] == "HTTP-004" and x["proposition_id"] in {
        "HTTP-004-PROP-98efc3e3c78113abc489",
        "HTTP-004-PROP-dbd441085404e941f80c",
        "HTTP-004-PROP-e862c18618b42a260fa5",
    }]
    assert all(x["force"] == "recommendation" and x["modal_surface"] in {"RECOMMENDED", "&RECOMMENDED;"} for x in nodes + gold)
    predecessor = next(x for x in nodes if x["candidate_role"] == "published_predecessor_requirement")
    assert predecessor["object"] == "request-line lengths"
    assert {x["object"] for x in gold if x["proposition_id"] != "HTTP-004-PROP-e862c18618b42a260fa5"} == {"http URIs", "https URIs"}
    generalized = next(x for x in gold if x["proposition_id"] == "HTTP-004-PROP-e862c18618b42a260fa5")
    assert generalized["object"] == "URIs"
    assert "protocol elements" in generalized["scope"]


def test_predecessor_and_published_standard_sources_use_section_locators_only():
    rows = read_jsonl(PROVENANCE)
    assert len(rows) == 2
    assert {x["standard"] for x in rows} == {"RFC 7230", "RFC 9110"}
    for row in rows:
        assert row["verification_status"] == "official_rfc_editor_text_checked"
        assert row["raw_offsets_available"] is False
        assert row["full_document_sha256"] is None
        assert row["git_blob_sha1"] is None


def test_pr_base_is_comparison_context_not_chronological_predecessor():
    contexts = {x["input_id"]: x for x in read_jsonl(CONTEXTS)}
    base = contexts["HTTP-004-VERSION-001"]
    initial = contexts["HTTP-004-VERSION-002"]
    relocation = contexts["HTTP-004-VERSION-004"]
    assert base["version_role"] == "pull_request_base"
    assert base["version_date"] > initial["version_date"]
    assert base["version_date"] > relocation["version_date"]


def test_change_record_and_proposition_gold_are_not_modified_by_proposal():
    change = json.loads(CHANGES.read_text(encoding="utf-8"))[0]
    assert change["change_id"] == "HTTP-004-CH01"
    assert change["status"] == "published_with_lineage_pending"
    gold = [x for x in read_jsonl(GOLD) if x["episode_id"] == "HTTP-004"]
    assert len(gold) == 7
