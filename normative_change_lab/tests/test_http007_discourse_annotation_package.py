import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EPISODE = ROOT / "corpus" / "episodes" / "HTTP-007"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_discourse_batch_is_census_with_unique_source_mapping():
    units = read_jsonl(EPISODE / "discourse_annotation_units_v1.jsonl")
    source_map = read_jsonl(EPISODE / "discourse_annotation_source_map_v1.jsonl")
    manifest = json.loads((EPISODE / "discourse_annotation_batch_manifest_v1.json").read_text(encoding="utf-8"))
    assert len(units) == 41
    assert len({row["annotation_id"] for row in units}) == 41
    assert len(source_map) == 41
    assert {row["annotation_id"] for row in units} == {row["annotation_id"] for row in source_map}
    assert manifest["unit_count"] == 41
    assert sum(manifest["record_type_counts"].values()) == 41
    assert all(row["utterance_text"].strip() for row in units)


def test_blind_packets_have_same_units_and_no_prefilled_annotations():
    folder = EPISODE / "annotation_batches" / "HTTP-007-discourse-v1"
    files = [folder / "annotator_A.csv", folder / "annotator_B.csv"]
    rows = []
    for path in files:
        with path.open(encoding="utf-8", newline="") as handle:
            rows.append(list(csv.DictReader(handle)))
    ids_a = {row["annotation_id"] for row in rows[0]}
    ids_b = {row["annotation_id"] for row in rows[1]}
    assert len(ids_a) == len(ids_b) == 41
    assert ids_a == ids_b
    assert [row["annotation_id"] for row in rows[0]] != [row["annotation_id"] for row in rows[1]]
    annotation_fields = ["primary_move","secondary_move","normative_stance","relation_to_change",
                         "decision_signal","reply_relation","target_normative_span","confidence",
                         "rationale","annotator_notes"]
    assert all(not row[field] for batch in rows for row in batch for field in annotation_fields)
    assert all("source_record_id" not in row for batch in rows for row in batch)


def test_versioned_contexts_preserve_pr_base_head_and_merge_lineage():
    rows = read_jsonl(EPISODE / "versioned_requirement_contexts_v1.jsonl")
    assert len(rows) == 3
    assert [row["version_role"] for row in rows] == ["pr_base","pr_head","merge_result"]
    assert len({row["version_id"] for row in rows}) == 3
    assert rows[0]["version_id"] == "ddc769a6954324e481a49bf6a04692eb8c4763c4"
    assert rows[1]["version_id"] == "93f0cace285ab9496d09ca4ec9e6a89a69268055"
    assert rows[2]["version_id"] == "cd4b9f59c7642bf3aacc2abb418ee9462ec9c750"
    assert "the response status code is understood by the cache, and" in rows[0]["source_text"]
    assert 'if the "must-understand" cache directive' in rows[1]["source_text"]
    assert rows[1]["source_text"] == rows[2]["source_text"]
