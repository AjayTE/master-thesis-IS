from normtrace.pilot_evaluation import evaluate


def make_label(i, label="yes", context=None, annotation_id=None):
    return {
        "input_id": f"p{i}",
        "adjudicated_label": label,
        "adjudication_status": "finalized",
        "context_dependency": context,
        "annotation_id": annotation_id or f"NTA-{i:010d}",
    }


def test_passage_level_metrics_use_only_finalized_adjudicated_labels():
    task = [
        {"input_id": f"p{i}", "candidate_count": int(i < 8), "candidate_proposition_ids": [f"c{i}"] if i < 8 else []}
        for i in range(17)
    ]
    props = [
        {"proposition_id": f"c{i}", "modal_encoding": "rfcxml_entity" if i < 5 else "plain_text"}
        for i in range(8)
    ]
    labels = [make_label(i, "yes" if i < 10 else "no", "inherited" if i == 9 else None,
                         "NTA-F3A4A81621" if i == 8 else None) for i in range(17)]
    result = evaluate(task, props, labels)
    assert result["full_baseline"]["tp"] == 8
    assert result["full_baseline"]["fp"] == 0
    assert result["full_baseline"]["fn"] == 2
    assert result["full_baseline"]["tn"] == 7
    assert result["explicit_bcp14_only_ablation"]["tp"] == 5


def test_rejects_non_finalized_labels():
    label = make_label(1)
    label["adjudication_status"] = "proposal_pending_researcher_ratification"
    try:
        evaluate([{"input_id": "p1", "candidate_count": 1, "candidate_proposition_ids": []}], [], [label])
    except ValueError as exc:
        assert "finalized" in str(exc)
    else:
        raise AssertionError("Expected non-finalized labels to be rejected")


def test_rejects_duplicate_passage_labels():
    label = make_label(1)
    try:
        evaluate([{"input_id": "p1", "candidate_count": 1, "candidate_proposition_ids": []}], [], [label, label])
    except ValueError as exc:
        assert "Duplicate input_id" in str(exc)
    else:
        raise AssertionError("Expected duplicate passage labels to be rejected")
