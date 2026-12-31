from normtrace.pilot_evaluation import evaluate


def test_passage_level_metrics_match_expected_fixture_counts():
    task = [
        {"input_id": f"p{i}", "candidate_count": int(i < 8), "candidate_proposition_ids": [f"c{i}"] if i < 8 else []}
        for i in range(17)
    ]
    props = [
        {"proposition_id": f"c{i}", "modal_encoding": "rfcxml_entity" if i < 5 else "plain_text"}
        for i in range(8)
    ]
    labels = [
        {
            "input_id": f"p{i}",
            "proposed_adjudicated_label": "yes" if i < 10 else "no",
            "context_dependency": "inherited" if i == 9 else None,
            "annotation_id": "NTA-F3A4A81621" if i == 8 else f"NTA-{i:010d}",
        }
        for i in range(17)
    ]
    result = evaluate(task, props, labels)
    assert result["full_baseline"]["tp"] == 8
    assert result["full_baseline"]["fp"] == 0
    assert result["full_baseline"]["fn"] == 2
    assert result["full_baseline"]["tn"] == 7
    assert result["explicit_bcp14_only_ablation"]["tp"] == 5
    assert result["explicit_bcp14_only_ablation"]["fn"] == 5


def test_rejects_duplicate_passage_labels():
    label = {
        "input_id": "p1",
        "proposed_adjudicated_label": "yes",
        "context_dependency": None,
        "annotation_id": "NTA-0000000001",
    }
    try:
        evaluate([{"input_id": "p1", "candidate_count": 1, "candidate_proposition_ids": []}], [], [label, label])
    except ValueError as exc:
        assert "Duplicate input_id" in str(exc)
    else:
        raise AssertionError("Expected duplicate passage labels to be rejected")
