import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from compare_http007_discourse_annotations import cohen_kappa, load_jsonl, summarize

DATA = ROOT / "corpus" / "episodes" / "HTTP-007" / "annotation_batches" / "HTTP-007-discourse-v1" / "adjudication_v1"


def test_known_kappa_examples():
    assert round(cohen_kappa(["x", "x", "y", "y"], ["x", "y", "y", "y"]), 4) == 0.5
    assert round(cohen_kappa(["medium", "high"], ["high", "high"], order=["low", "medium", "high"]), 4) == 0.0


def test_reproduces_http007_pair_counts():
    result = summarize(
        load_jsonl(DATA / "annotator_A_submission_parsed_v1.jsonl"),
        load_jsonl(DATA / "annotator_B_submission_parsed_v1.jsonl"),
    )
    assert result["n"] == 41
    assert result["fields"]["primary_move"]["agreement_n"] == 33
    assert result["fields"]["decision_signal"]["agreement_n"] == 28
    assert result["fields"]["confidence"]["kappa_type"] == "linear_weighted_ordinal"
    assert result["invalid_relation_to_change_cells"] == 6
    assert result["invalid_relation_to_change_units"] == 5
    assert result["target_span"]["both_blank"] == 25
    assert result["target_span"]["both_filled"] == 5
