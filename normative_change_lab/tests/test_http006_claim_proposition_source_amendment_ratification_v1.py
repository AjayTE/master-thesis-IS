import json
from pathlib import Path

BASE = Path(__file__).parents[1] / "corpus" / "experiments" / "proposition_reference_audit_v1"


def read_jsonl(path: Path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_all_four_amendment_decisions_are_ratified():
    rows = read_jsonl(BASE / "http006_claim_proposition_source_amendment_decisions_v1_adjudicated.jsonl")
    assert len(rows) == 4
    assert {row["claim_id"] for row in rows} == {
        "HTTP-006-C05", "HTTP-006-C06", "HTTP-006-C07", "HTTP-006-C09"
    }
    assert all(row["decision"] == "accept_as_proposed" for row in rows)
    assert all(row["status"] == "researcher_ratified" for row in rows)
    assert sum(len(row["accepted_direct_addition_ids"]) for row in rows) == 46


def test_adjudicated_amendment_overlay_counts_and_status():
    rows = read_jsonl(BASE / "http006_claim_proposition_source_amendment_v1_adjudicated.jsonl")
    assert len(rows) == 4
    assert all(row["status"] == row["adjudication_status"] == "researcher_ratified" for row in rows)
    assert sum(len(row["adjudicated_direct_link_additions"]) for row in rows) == 46
    assert {row["claim_id"]: row["direct_links_after_amendment"] for row in rows} == {
        "HTTP-006-C05": 8, "HTTP-006-C06": 34,
        "HTTP-006-C07": 12, "HTTP-006-C09": 13,
    }


def test_effective_v2_crosswalk_has_68_direct_and_three_contextual_links():
    rows = read_jsonl(BASE / "http006_claim_proposition_source_crosswalk_v2_adjudicated.jsonl")
    assert len(rows) == 9
    assert sum(len(row["adjudicated_proposition_links"]) for row in rows) == 68
    assert sum(len(row["adjudicated_contextual_proposition_links"]) for row in rows) == 3
    assert all(row["status"] == row["adjudication_status"] == "researcher_ratified" for row in rows)


def test_conservative_unmapped_evidence_is_preserved():
    rows = {row["claim_id"]: row for row in read_jsonl(BASE / "http006_claim_proposition_source_crosswalk_v2_adjudicated.jsonl")}
    assert rows["HTTP-006-C06"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-006-E08"]
    assert rows["HTTP-006-C07"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-006-E08"]
    assert rows["HTTP-006-C09"]["evidence_ids_without_shared_proposition_pointer"] == ["HTTP-006-E01"]
    assert rows["HTTP-006-C07"]["adjudicated_contextual_proposition_links"]


def test_pr_base_and_upstream_sync_remain_separate_in_amendment_links():
    rows = read_jsonl(BASE / "http006_claim_proposition_source_amendment_v1_adjudicated.jsonl")
    for claim_id in ("HTTP-006-C06", "HTTP-006-C09"):
        row = next(item for item in rows if item["claim_id"] == claim_id)
        links = [link for link in row["adjudicated_direct_link_additions"]
                 if link["evidence_id_overlap"] == ["HTTP-006-E11"]]
        assert {link["version_context_id"] for link in links} == {
            "HTTP-006-VERSION-009", "HTTP-006-VERSION-010"
        }
        assert {link["version_role"] for link in links} == {
            "pull_request_base", "upstream_sync_commit"
        }


def test_v1_history_and_pending_proposal_files_remain_unchanged():
    proposed = read_jsonl(BASE / "http006_claim_proposition_source_amendment_v1_proposed.jsonl")
    pending = read_jsonl(BASE / "http006_claim_proposition_source_amendment_decisions_v1_proposed.jsonl")
    assert all(row["status"] == "pending_researcher_ratification" for row in proposed)
    assert all(row["decision"] == "pending" for row in pending)
    assert all(row["status"] == "pending_researcher_ratification" for row in pending)
