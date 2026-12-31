from normtrace.proposition_evaluation import evaluate_propositions, normalize_surface

def test_normalization_preserves_modal_entities():
    assert normalize_surface("<li> It is &RECOMMENDED; to support\n URIs. </li>") == "It is &RECOMMENDED; to support URIs."

def test_exact_versioned_matching_and_force_metrics():
    gold = [{"proposition_id":"g1","version_id":"v1","surface_text":"<t>It is &MAY; sent.</t>","force":"permission","actor":"client"}]
    provenance = [{"proposition_id":"g1","input_id":"i1"}]
    candidates = [{"proposition_id":"c1","version_id":"v1","surface_text":"<li>It is &MAY; sent.</li>","force":"permission","actor":None}]
    tasks = [{"input_id":"i1","candidate_proposition_ids":["c1"]}]
    result = evaluate_propositions(gold, provenance, candidates, tasks)
    assert (result["tp"],result["fp"],result["fn"]) == (1,0,0)
    assert result["force_accuracy_on_exact_span_matches"] == 1
    assert result["field_coverage"]["actor"]["coverage"] == 0

def test_rejects_missing_provenance_and_unknown_candidate():
    gold = [{"proposition_id":"g1","version_id":"v1","surface_text":"x"}]
    try:
        evaluate_propositions(gold, [], [], [])
    except ValueError as exc:
        assert "Missing provenance" in str(exc)
    else:
        raise AssertionError("Expected missing provenance")
    try:
        evaluate_propositions(gold,[{"proposition_id":"g1","input_id":"i1"}],[],[{"input_id":"i1","candidate_proposition_ids":["bad"]}])
    except ValueError as exc:
        assert "unknown candidate" in str(exc)
    else:
        raise AssertionError("Expected unknown candidate")