import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1"
CROSSWALK = AUDIT / "HTTP-004_discussion_claim_crosswalk_v1_proposed.jsonl"
UNITS = ROOT / "corpus" / "episodes" / "HTTP-004" / "discourse_annotation_units_v1.jsonl"
SOURCE_MAP = ROOT / "corpus" / "episodes" / "HTTP-004" / "discourse_annotation_source_map_v1.jsonl"
ADJUDICATION = ROOT / "corpus" / "episodes" / "HTTP-004" / "annotation_batches" / "HTTP-004-discourse-v1" / "adjudication_v1" / "adjudicated_annotations_v1.jsonl"
CLAIMS = ROOT / "corpus" / "episodes" / "HTTP-004" / "claims.json"
SCOPE = AUDIT / "proposition_scope_crosswalk_v2_adjudicated.jsonl"
GOLD = ROOT / "corpus" / "annotations" / "adjudicated_propositions_v4.jsonl"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_crosswalk_covers_all_twenty_source_mapped_adjudicated_units():
    rows = read_jsonl(CROSSWALK)
    units = read_jsonl(UNITS)
    source_map = read_jsonl(SOURCE_MAP)
    adjudication = read_jsonl(ADJUDICATION)
    expected = {x["annotation_id"] for x in units}
    assert len(rows) == 20
    assert {x["annotation_id"] for x in rows} == expected
    assert {x["annotation_id"] for x in source_map} == expected
    assert {x["annotation_id"] for x in adjudication} == expected


def test_proposed_claim_links_resolve_and_remain_pending():
    rows = read_jsonl(CROSSWALK)
    claims = {x["claim_id"] for x in json.loads(CLAIMS.read_text(encoding="utf-8"))}
    assert all(x["proposal_status"] == "pending_researcher_ratification" for x in rows)
    assert all(link["claim_id"] in claims for row in rows for link in row["proposed_claim_links"])
    assert all(link["relation_semantics"] == "candidate_discussion_to_claim_alignment_not_adjudicated_evidence" for row in rows for link in row["proposed_claim_links"])


def test_evidence_bundle_membership_is_not_promoted_to_individual_support():
    rows = read_jsonl(CROSSWALK)
    bundle = [x for x in rows if x["episode_evidence_trace"]["status"] == "named_member_of_aggregate_discussion_bundle"]
    unmatched = [x for x in rows if x["episode_evidence_trace"]["status"] == "no_exact_individual_episode_evidence_link"]
    direct = [x for x in rows if x["episode_evidence_trace"]["status"] == "same_issue_opening_source_match"]
    assert len(bundle) == 15
    assert len(unmatched) == 4
    assert len(direct) == 1
    assert all(x["episode_evidence_trace"]["links"][0]["support_semantics"] == "bundle_membership_only_not_individual_claim_support" for x in bundle)


def test_only_existing_ratified_claim_proposition_links_are_propagated():
    rows = read_jsonl(CROSSWALK)
    scope = read_jsonl(SCOPE)
    allowed = {
        pid
        for row in scope
        for pid in [row["proposition_id"]]
        if row["episode_id"] == "HTTP-004" and row["scope_adjudication_status"] == "researcher_ratified"
    }
    assert all(pid in allowed for row in rows for pid in row["derived_focal_proposition_candidates"])


def test_no_proposition_span_gold_is_modified_by_the_discussion_proposal():
    gold = read_jsonl(GOLD)
    assert len(gold) == 46
    assert sum(x["episode_id"] == "HTTP-004" for x in gold) == 7


def test_review_batch_one_is_five_pending_decisions():
    rows = [x for x in read_jsonl(CROSSWALK) if x["review_batch"] == "batch_1"]
    assert len(rows) == 20
    assert [x["annotation_id"] for x in rows[:5]] == [f"DM-{i:03d}" for i in range(1, 6)]
    assert all(x["proposal_status"] == "pending_researcher_ratification" for x in rows[:5])
