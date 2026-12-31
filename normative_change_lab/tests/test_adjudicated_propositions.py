import json
from pathlib import Path

from normtrace.propositions import surface_digest, validate_proposition_records


ROOT = Path(__file__).resolve().parents[1]
GOLD = ROOT / "corpus" / "annotations" / "adjudicated_propositions_v1.jsonl"
SPANS = ROOT / "corpus" / "annotations" / "adjudicated_proposition_span_provenance_v1.jsonl"
INPUTS = ROOT / "corpus" / "experiments" / "rule_based_combined_pilot_v1" / "inputs.jsonl"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_adjudicated_proposition_reference_set_is_valid_and_unique():
    records = read_jsonl(GOLD)
    summary = validate_proposition_records(records)
    assert summary["proposition_count"] == 16
    assert summary["human_reviewed_or_adjudicated"] == 16
    assert len({row["proposition_id"] for row in records}) == 16
    assert all(row["annotation_status"] == "adjudicated" for row in records)
    assert all(row["requirement_family_id"] is None for row in records)


def test_span_provenance_hashes_and_direct_passage_offsets_are_exact():
    records = read_jsonl(GOLD)
    spans = read_jsonl(SPANS)
    inputs = {row["input_id"]: row for row in read_jsonl(INPUTS)}
    by_id = {row["proposition_id"]: row for row in records}
    assert len(spans) == 16
    for span in spans:
        proposition = by_id[span["proposition_id"]]
        assert proposition["surface_sha256"] == surface_digest(proposition["surface_text"])
        assert span["document_span"]["surface_text"] == proposition["surface_text"]
        assert span["document_span"]["surface_sha256"] == surface_digest(proposition["surface_text"])
        assert span["document_span"]["source_end"] > span["document_span"]["source_start"]
        assert span["document_span"]["line_end"] >= span["document_span"]["line_start"]
        if span["input_span"] is not None:
            inp = inputs[span["input_id"]]
            start = span["input_span"]["source_start"]
            end = span["input_span"]["source_end"]
            assert inp["source_text"][start:end] == proposition["surface_text"]
            assert inp["source_text_sha256"] == span["input_span"]["source_text_sha256"]


def test_contextual_inheritance_is_three_distinct_linked_propositions():
    records = read_jsonl(GOLD)
    spans = read_jsonl(SPANS)
    inputs = {row["input_id"]: row for row in read_jsonl(INPUTS)}
    contextual = [row for row in spans if row["candidate_origin"] == "researcher_contextual_reconstruction"]
    assert len(contextual) == 3
    for span in contextual:
        app = span["contextual_application_span"]
        inp = inputs[app["input_id"]]
        assert inp["source_text"][app["input_start"]:app["input_end"]] == app["surface_text"]
        proposition = next(row for row in records if row["proposition_id"] == span["proposition_id"])
        assert proposition["force"] == "recommendation"
        assert proposition["modal_surface"] == "ought to"
        assert proposition["annotation_status"] == "adjudicated"


def test_researcher_resolutions_preserve_known_annotation_edge_cases():
    spans = read_jsonl(SPANS)
    f3 = next(row for row in spans if row["passage_annotation_id"] == "NTA-F3A4A81621")
    assert f3["adjudication_method"] == "researcher_adjudication_source_corrected_span"
    assert "shortened IANA URL" in f3["alignment_note"]
    coordinated = next(row for row in spans if row["candidate_id"] == "NTA-2CD2421269-ADJ-P02")
    assert "B:2+B:3" in coordinated["annotator_span_references"]
    assert "recombined" in coordinated["alignment_note"]
    single = [row for row in spans if row["passage_annotation_id"] == "NTA-864842CBFD"]
    assert len(single) == 2
    assert all(row["adjudication_method"] == "researcher_adjudication_single_annotator_span_after_passage_label" for row in single)
