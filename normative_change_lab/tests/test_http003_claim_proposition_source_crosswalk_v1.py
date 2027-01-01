import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"
EPISODE = ROOT / "corpus" / "episodes" / "HTTP-003"
ANNOTATIONS = ROOT / "corpus" / "annotations"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def norm(text):
    return " ".join(text.split())


def test_seven_claim_rows_and_seventeen_direct_one_contextual_are_pending():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    decisions = read_jsonl(AUDIT / "http003_claim_proposition_source_decisions_v1_proposed.jsonl")
    expected = {f"HTTP-003-C{i:02d}" for i in range(1, 8)}
    assert len(rows) == len(decisions) == 7
    assert {r["claim_id"] for r in rows} == expected
    assert {d["claim_id"] for d in decisions} == expected
    assert all(r["status"] == "pending_researcher_review" for r in rows)
    assert all(d["decision"] == "pending" and d["status"] == "pending_researcher_ratification" for d in decisions)
    assert sum(len(r["proposed_proposition_links"]) for r in rows) == 17
    assert sum(len(r["proposed_contextual_proposition_links"]) for r in rows) == 1
    assert {d["review_batch"] for d in decisions} == {"batch_1", "batch_2"}
    assert sum(d["review_batch"] == "batch_1" for d in decisions) == 5
    assert sum(d["review_batch"] == "batch_2" for d in decisions) == 2


def test_direct_links_have_exact_claim_evidence_overlap_and_known_source_status():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    for row in rows:
        for link in row["proposed_proposition_links"]:
            assert link["relation_semantics"] == "shared_episode_evidence_pointer_not_independent_evidence_claim"
            assert link["evidence_id_overlap"]
            assert set(link["evidence_id_overlap"]).issubset(set(row["episode_evidence_ids"]))
            assert link["source_span_sha256"] == link["source_surface_sha256"]
            assert link["source_node_status"] in {
                "researcher_ratified_adjudicated_span",
                "source_verified_candidate_not_span_gold",
            }


def test_four_existing_focal_gold_spans_are_exactly_reused():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    gold = {r["proposition_id"]: r for r in read_jsonl(ANNOTATIONS / "adjudicated_propositions_v6.jsonl")
            if r["episode_id"] == "HTTP-003"}
    provenance = {r["proposition_id"]: r for r in read_jsonl(
        ANNOTATIONS / "adjudicated_proposition_span_provenance_v1.jsonl"
    ) if r["proposition_id"].startswith("HTTP-003-")}
    contexts = {r["input_id"]: r for r in read_jsonl(
        EPISODE / "versioned_requirement_contexts_v1_1.jsonl"
    )}
    used = {
        link["proposition_id"]: link
        for row in rows for link in row["proposed_proposition_links"]
        if link["source_node_status"] == "researcher_ratified_adjudicated_span"
    }
    expected = {
        "HTTP-003-PROP-bb3b51ed7ad9689f7e69",
        "HTTP-003-PROP-0a3f994fe34424d00a6f",
        "HTTP-003-PROP-310c1475d8c6eef8b0eb",
        "HTTP-003-PROP-1d9a46c5b2823070ad53",
    }
    assert set(used) == expected
    for prop_id, link in used.items():
        prop, prov = gold[prop_id], provenance[prop_id]
        context = contexts[link["version_context_id"]]
        assert link["version_id"] == prop["version_id"] == prov["commit_sha"] == context["version_id"]
        assert link["git_blob_sha1"] == context["blob_sha"]
        assert link["document_locator"] == prov["document_locator"]
        assert link["source_document_sha256"] == prov["source_document_sha256"]
        assert link["source_span_sha256"] == prov["document_span"]["surface_sha256"]
        assert set(link["evidence_id_overlap"]).issubset(set(prop["evidence_ids"]))


def test_candidate_commit_snapshots_are_exactly_pinned_but_not_gold():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    contexts = {r["input_id"]: r for r in read_jsonl(
        EPISODE / "versioned_requirement_contexts_v1_1.jsonl"
    )}
    candidates = {
        link["proposition_id"]: link
        for row in rows for link in row["proposed_proposition_links"]
        if link["source_node_status"] == "source_verified_candidate_not_span_gold"
        and link["version_context_id"] is not None
    }
    assert set(candidates) == {
        "HTTP-003-PROP-CANDIDATE-CAN-VERSION-004",
        "HTTP-003-PROP-CANDIDATE-CAN-VERSION-005",
        "HTTP-003-PROP-CANDIDATE-MAY-VERSION-006",
        "HTTP-003-PROP-CANDIDATE-CAN-VERSION-009",
    }
    gold = {r["proposition_id"]: r for r in read_jsonl(ANNOTATIONS / "adjudicated_propositions_v6.jsonl")
            if r["episode_id"] == "HTTP-003"}
    focal_surfaces = {
        "HTTP-003-PROP-CANDIDATE-CAN-VERSION-004": gold["HTTP-003-PROP-0a3f994fe34424d00a6f"]["surface_text"],
        "HTTP-003-PROP-CANDIDATE-CAN-VERSION-005": gold["HTTP-003-PROP-0a3f994fe34424d00a6f"]["surface_text"],
        "HTTP-003-PROP-CANDIDATE-MAY-VERSION-006": (
            'In the latter case, the cache &MAY; send a\n'
            '     previously stored response, subject to its constraints on doing so (see <xref\n'
            '     target="serving.stale.responses" />).'
        ),
        "HTTP-003-PROP-CANDIDATE-CAN-VERSION-009": gold["HTTP-003-PROP-1d9a46c5b2823070ad53"]["surface_text"],
    }
    for prop_id, link in candidates.items():
        context = contexts[link["version_context_id"]]
        surface = focal_surfaces[prop_id]
        assert link["version_id"] == context["version_id"]
        assert link["version_order"] == context["version_order"]
        assert link["git_blob_sha1"] == context["blob_sha"]
        assert link["source_record_ids"] == context["source_record_ids"]
        assert link["evidence_id_overlap"] == context["evidence_ids"]
        assert hashlib.sha256(surface.encode("utf-8")).hexdigest() == link["source_surface_sha256"]
        assert norm(surface) in norm(context["source_text"])
        assert link["offset_unit"] is None
        assert link["source_alignment_status"] == (
            "exact_surface_text_verified_in_commit_pinned_version_context_no_adjudicated_span_offsets"
        )


def test_published_rfc_candidate_and_contextual_bcp14_notation_are_separate():
    rows = {r["claim_id"]: r for r in read_jsonl(
        AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl"
    )}
    rfc = [
        link for claim in rows.values() for link in claim["proposed_proposition_links"]
        if link["proposition_id"] == "HTTP-003-PROP-RFC9111-VALIDATION-FAILURE"
    ]
    assert len(rfc) == 3  # C03, C04, C06
    assert all(link["source_node_status"] == "source_verified_candidate_not_span_gold" for link in rfc)
    assert all(link["version_role"] == "published_standard" for link in rfc)
    assert all(link["source_document_uri"] == "https://www.rfc-editor.org/rfc/rfc9111#section-4.3.3" for link in rfc)
    contextual = rows["HTTP-003-C04"]["proposed_contextual_proposition_links"]
    assert len(contextual) == 1
    assert contextual[0]["proposition_id"] == "HTTP-003-PROP-RFC9111-BCP14-NOTATION"
    assert contextual[0]["evidence_id_overlap"] == []
    assert contextual[0]["context_evidence_ids"] == ["HTTP-003-E03"]
    assert contextual[0]["source_node_status"] == "source_verified_candidate_not_span_gold"
    assert "does not resolve" in contextual[0]["rationale"]


def test_unmapped_workflow_and_discussion_evidence_are_not_forced_into_propositions():
    rows = {r["claim_id"]: r for r in read_jsonl(
        AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl"
    )}
    assert rows["HTTP-003-C02"]["proposed_proposition_links"] == []
    assert rows["HTTP-003-C02"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-003-E02"]
    assert rows["HTTP-003-C07"]["proposed_proposition_links"] == []
    assert rows["HTTP-003-C07"]["proposed_contextual_proposition_links"] == []
    assert rows["HTTP-003-C07"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-003-E10"]
    claims = {r["claim_id"]: r for r in json.loads((EPISODE / "claims.json").read_text())}
    evidence = {r["evidence_id"]: r for r in read_jsonl(EPISODE / "evidence.jsonl")}
    assert "HTTP-003-E11" not in claims["HTTP-003-C05"]["evidence_ids"]
    assert "HTTP-003-C05" in evidence["HTTP-003-E11"]["supports_claim_ids"]
    all_links = [l for row in rows.values() for l in row["proposed_proposition_links"]]
    assert all(l["version_context_id"] != "HTTP-003-VERSION-003" for l in all_links)


def test_version_order_discrepancies_are_explicit_and_unmodified():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    links = [l for row in rows for l in row["proposed_proposition_links"]]
    merge = next(l for l in links if l["proposition_id"] == "HTTP-003-PROP-310c1475d8c6eef8b0eb")
    final = next(l for l in links if l["proposition_id"] == "HTTP-003-PROP-1d9a46c5b2823070ad53")
    assert (merge["version_order"], merge["proposition_record_version_order"]) == (6, 5)
    assert (final["version_order"], final["proposition_record_version_order"]) == (7, 6)


def test_only_four_focal_gold_nodes_are_used_not_contextual_control_spans():
    rows = read_jsonl(AUDIT / "http003_claim_proposition_source_crosswalk_v1_proposed.jsonl")
    scope = {r["proposition_id"]: r for r in read_jsonl(
        AUDIT / "proposition_scope_crosswalk_v2_adjudicated.jsonl"
    ) if r["episode_id"] == "HTTP-003"}
    used_gold = {
        link["proposition_id"] for row in rows for link in row["proposed_proposition_links"]
        if link["source_node_status"] == "researcher_ratified_adjudicated_span"
    }
    assert len([p for p in scope.values() if p["evaluation_stratum"] == "focal_requirement_change"]) == 4
    assert all(scope[prop_id]["evaluation_stratum"] == "focal_requirement_change" for prop_id in used_gold)
