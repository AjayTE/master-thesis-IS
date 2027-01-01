import json
from pathlib import Path

from normtrace.propositions import surface_digest, validate_proposition_records

ROOT = Path(__file__).resolve().parents[1]
GOLD_V2 = ROOT / "corpus" / "annotations" / "adjudicated_propositions_v2.jsonl"
PROVENANCE = ROOT / "corpus" / "annotations" / "http006_adjudicated_source_provenance_v1.jsonl"
CONTEXTS = ROOT / "corpus" / "episodes" / "HTTP-006" / "versioned_requirement_contexts_v1_1.jsonl"
RELATIONS = ROOT / "corpus" / "annotations" / "http006_proposition_relations_v1.jsonl"
DECISIONS = ROOT / "corpus" / "annotations" / "http006_researcher_decisions_v1.jsonl"
GRAPH = ROOT / "corpus" / "experiments" / "proposition_reference_audit_v1" / "http006_proposition_graph_draft_v1.json"
ANOMALIES = ROOT / "corpus" / "annotations" / "http006_source_anomalies_v1.jsonl"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def codepoint_slice(text, start, end):
    return "".join(list(text)[start:end])


def test_cumulative_v2_reference_set_is_valid_and_unique():
    records = read_jsonl(GOLD_V2)
    result = validate_proposition_records(records)
    assert result["proposition_count"] == 29
    assert result["human_reviewed_or_adjudicated"] == 29
    assert len({row["proposition_id"] for row in records}) == 29
    assert all(row["annotation_status"] == "adjudicated" for row in records)


def test_http006_has_five_requirement_families_and_versioned_states():
    records = [row for row in read_jsonl(GOLD_V2) if row["episode_id"] == "HTTP-006"]
    assert len(records) == 13
    by_family = {}
    for row in records:
        by_family.setdefault(row["requirement_family_id"], []).append(row)
    assert {key: len(value) for key, value in by_family.items()} == {
        "HTTP-006-FAM-EVALUATE": 3,
        "HTTP-006-FAM-PROHIBITION": 3,
        "HTTP-006-FAM-RESPONSE": 3,
        "HTTP-006-FAM-VALIDATOR": 3,
        "HTTP-006-FAM-NO-DATE": 1,
    }
    eval_initial = next(row for row in by_family["HTTP-006-FAM-EVALUATE"] if row["version_order"] == 1)
    assert "unsafe method" in eval_initial["condition"]
    focal_initial = next(row for row in by_family["HTTP-006-FAM-PROHIBITION"] if row["version_order"] == 1)
    assert "last modification date available" in focal_initial["condition"]
    final = by_family["HTTP-006-FAM-NO-DATE"][0]
    assert final["force"] == "obligation" and final["actor"] == "recipient" and final["action"] == "ignore"


def test_exact_source_and_context_provenance_are_retained():
    records = {row["proposition_id"]: row for row in read_jsonl(GOLD_V2)}
    provenance = read_jsonl(PROVENANCE)
    contexts = {row["input_id"]: row for row in read_jsonl(CONTEXTS)}
    http006 = [row for row in provenance if row["proposition_id"] in records and records[row["proposition_id"]]["episode_id"] == "HTTP-006"]
    assert len(http006) == 13
    for span in http006:
        proposition = records[span["proposition_id"]]
        assert proposition["surface_sha256"] == surface_digest(proposition["surface_text"])
        assert span["document_span"]["surface_text"] == proposition["surface_text"]
        assert span["document_span"]["surface_sha256"] == surface_digest(proposition["surface_text"])
        if span["context_source"] is not None:
            source = contexts[span["version_context_id"]]["source_text"]
            start, end = span["context_source"]["proposition_start"], span["context_source"]["proposition_end"]
            assert codepoint_slice(source, start, end) == proposition["surface_text"]
            pstart, pend = span["context_source"]["paragraph_context_start"], span["context_source"]["paragraph_context_end"]
            assert codepoint_slice(source, pstart, pend) == span["context_source"]["paragraph_text"]


def test_researcher_approved_edges_and_decisions_are_explicit():
    relations = read_jsonl(RELATIONS)
    edges = {row["relation_id"]: row for row in relations}
    focal = edges["HTTP-006-REL-003"]
    assert focal["relation"] == "condition_explicitation_and_applicability_specification"
    assert focal["status"] == "researcher_approved"
    published = edges["HTTP-006-REL-009"]
    assert published["relation"] == "substantively_aligned_non_verbatim_explicit_outcome"
    decisions = {row["decision_id"] for row in read_jsonl(DECISIONS)}
    assert decisions == {f"HTTP-006-DEC-0{i}" for i in range(1, 7)}
    graph = json.loads(GRAPH.read_text(encoding="utf-8"))
    graph_decisions = [row["decision_id"] for row in graph["researcher_decisions"]]
    assert len(graph_decisions) == 6
    assert set(graph_decisions) == decisions
    anomalies = read_jsonl(ANOMALIES)
    assert len(anomalies) == 1
    assert "If-Modified-Since" in anomalies[0]["observed_text"]
    assert "If-Unmodified-Since header field" not in anomalies[0]["observed_text"]
    graph_anomaly = graph["source_anomalies"][0]
    assert graph_anomaly["observed_text"] == anomalies[0]["observed_text"]
    assert graph_anomaly["observed_text_sha256"] == anomalies[0]["observed_text_sha256"]
