from normtrace.proposition_evaluation import evaluate_propositions, normalize_surface


def test_normalization_strips_xml_wrappers_but_preserves_modal_entities():
    assert normalize_surface("<li> It is &RECOMMENDED; to support\\n URIs. </li>") == "It is &RECOMMENDED; to support URIs."


def test_exact_versioned_matching_and_semantic_field_scores():
    gold = [{
        "proposition_id": "g1", "episode_id": "E1", "version_id": "v1",
        "surface_text": "<t>It is &MAY; sent.</t>", "force": "permission",
        "modal_surface": "&MAY;", "modal_encoding": "rfcxml_entity",
        "actor": "client", "action": "send", "object": "request",
        "scope": None, "condition": "when valid", "polarity": "positive",
        "exception": None,
    }]
    provenance = [{"proposition_id": "g1", "input_id": "i1"}]
    candidates = [{
        "proposition_id": "c1", "episode_id": "E1", "version_id": "v1",
        "surface_text": "<li>It is &MAY; sent.</li>", "force": "permission",
        "modal_surface": "&MAY;", "modal_encoding": "rfcxml_entity",
        "actor": "client", "action": "send", "object": None,
        "scope": None, "condition": None, "polarity": "unclear",
        "exception": None,
    }]
    tasks = [{"input_id": "i1", "candidate_proposition_ids": ["c1"]}]
    result = evaluate_propositions(gold, provenance, candidates, tasks)
    assert (result["tp"], result["fp"], result["fn"]) == (1, 0, 0)
    assert result["modal_surface_exact"]["accuracy"] == 1
    assert result["force"]["accuracy"] == 1
    assert result["field_scores"]["actor"]["f1"] == 1
    assert result["field_scores"]["action"]["f1"] == 1
    assert result["field_scores"]["object"]["recall"] == 0
    assert result["field_scores"]["polarity"]["predicted_raw_non_null"] == 1
    assert result["field_scores"]["polarity"]["predicted_informative"] == 0
    assert result["field_scores"]["polarity"]["exact_accuracy_on_gold_informative"] == 0


def test_version_mismatch_is_not_counted_as_a_span_match():
    gold = [{"proposition_id":"g1","episode_id":"E1","version_id":"v1","surface_text":"A &MUST; act.","force":"obligation"}]
    provenance = [{"proposition_id":"g1","input_id":"i1"}]
    candidates = [{"proposition_id":"c1","episode_id":"E1","version_id":"v2","surface_text":"A &MUST; act.","force":"obligation"}]
    tasks = [{"input_id":"i1","candidate_proposition_ids":["c1"]}]
    result = evaluate_propositions(gold, provenance, candidates, tasks)
    assert (result["tp"], result["fp"], result["fn"]) == (0, 1, 1)


def test_rejects_missing_provenance_unknown_candidates_and_missing_tasks():
    gold = [{"proposition_id":"g1","episode_id":"E1","version_id":"v1","surface_text":"x"}]
    try:
        evaluate_propositions(gold, [], [], [])
    except ValueError as exc:
        assert "Missing provenance" in str(exc)
    else:
        raise AssertionError("Expected missing provenance")
    provenance = [{"proposition_id":"g1","input_id":"i1"}]
    try:
        evaluate_propositions(gold, provenance, [], [{"input_id":"i1","candidate_proposition_ids":["bad"]}])
    except ValueError as exc:
        assert "unknown candidate" in str(exc)
    else:
        raise AssertionError("Expected unknown candidate")
    try:
        evaluate_propositions(gold, provenance, [], [])
    except ValueError as exc:
        assert "Missing task result" in str(exc)
    else:
        raise AssertionError("Expected missing task result")


def test_rejects_duplicate_identifiers():
    row = {"proposition_id":"g1","episode_id":"E1","version_id":"v1","surface_text":"x"}
    try:
        evaluate_propositions([row,row], [{"proposition_id":"g1","input_id":"i1"}], [], [{"input_id":"i1","candidate_proposition_ids":[]}])
    except ValueError as exc:
        assert "Duplicate adjudicated" in str(exc)
    else:
        raise AssertionError("Expected duplicate gold ID rejection")
