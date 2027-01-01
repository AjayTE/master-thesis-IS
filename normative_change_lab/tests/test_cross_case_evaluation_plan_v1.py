import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / 'corpus' / 'experiments' / 'cross_case_evaluation_v1' / 'evaluation_plan_v1.json'

def load_plan():
    return json.loads(PLAN.read_text(encoding='utf-8'))

def test_plan_freezes_five_case_portfolio_and_known_denominators():
    p = load_plan()
    assert p['portfolio']['episodes'] == 5
    assert p['portfolio']['claims'] == 37
    assert p['portfolio']['episode_evidence_records'] == 49
    assert p['portfolio']['adjudicated_proposition_reference_rows'] == 82
    assert p['portfolio']['direct_shared_evidence_pointer_links'] == 135
    assert p['portfolio']['contextual_only_claim_source_links'] == 8
    assert p['portfolio']['discussion_to_claim_rows_with_adjudicated_links'] == 36
    assert p['portfolio']['discussion_to_claim_links'] == 39

def test_case_roles_include_positive_negative_and_ambiguous_stress_case():
    p = load_plan()
    cases = {x['episode_id']: x for x in p['case_matrix']}
    assert cases['HTTP-004']['expected_change_status'] == 'positive_normative_scope_change'
    assert cases['HTTP-006']['expected_change_status'] == 'positive_normative_applicability_change'
    assert cases['HTTP-007']['expected_change_status'] == 'positive_normative_scope_narrowing'
    assert cases['HTTP-010']['expected_change_status'] == 'negative_no_focal_normative_requirement_delta'
    assert cases['HTTP-003']['expected_change_status'] == 'ambiguous_abstention_required'

def test_partial_discussion_and_lineage_coverage_is_not_overstated():
    p = load_plan()
    tasks = {x['task_id']: x for x in p['task_specs']}
    assert tasks['T2_discussion_to_claim_alignment']['available_reference']['episodes'] == ['HTTP-004', 'HTTP-006']
    assert tasks['T8_end_to_end_evidence_chain_reconstruction']['status'] == 'partial_only_two_cases_have_discussion_to_claim_gold'
    t5 = tasks['T5_proposition_lineage_and_temporal_alignment']['available_reference']
    assert t5['adjudicated_edges'] == 32
    assert t5['researcher_ratified'] == 31
    assert t5['researcher_approved'] == 1
    assert p['portfolio']['researcher_ratified_proposition_lineage_edges'] == 31
    assert p['portfolio']['researcher_approved_proposition_lineage_edges'] == 1

def test_claim_source_links_are_documentary_not_entailment_labels():
    p = load_plan()
    t = next(x for x in p['task_specs'] if x['task_id'] == 'T6_claim_to_proposition_source_pointer_reconstruction')
    assert t['available_reference']['direct_shared_evidence_pointer_links'] == 135
    assert t['available_reference']['contextual_only_links'] == 8
    assert any('not independent support' in s for s in t['caveats'])

def test_proposition_reference_is_marked_partial_and_reliability_gate_is_required():
    p = load_plan()
    assert p['portfolio']['gold_status'] == 'partial_reference_set_not_a_complete_five_case_benchmark'
    assert p['human_reference_gate']['required_before_headline_proposition_scores'] is True

def test_no_held_out_split_or_composite_score_is_claimed():
    p = load_plan()
    assert p['study_claim_boundary']['composite_score'] == 'prohibited; task-level outputs must remain separate'
    assert 'Retrospective within-sample diagnostic only.' in p['split_and_leakage_policy']['current_portfolio']
    assert p['statistical_reporting']['negative_control'].startswith('Report HTTP-010 as a one-case')

def test_all_tasks_have_primary_metrics_and_status():
    p = load_plan()
    assert len(p['task_specs']) == 9
    assert all(t.get('task_id') and t.get('status') and (t.get('primary_metrics') or t.get('metrics_when_ready')) for t in p['task_specs'])

def test_plan_records_hash_pinned_inputs_and_no_cost_assumption():
    p = load_plan()
    assert len(p['frozen_inputs']) >= 20
    assert all(len(x['sha']) == 40 and x['path'] for x in p['frozen_inputs'])
    llm = next(x for x in p['method_conditions'] if x['method'] == 'structured LLM extractor')
    assert 'no_live_inference' in llm['status']
    assert 'paid API call' in p['method_conditions'][2]['comparison_rule']

