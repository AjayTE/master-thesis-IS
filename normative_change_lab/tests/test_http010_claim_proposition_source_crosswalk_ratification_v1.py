import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'corpus' / 'experiments' / 'proposition_reference_audit_v1'
ANNOTATIONS = ROOT / 'corpus' / 'annotations'
def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
def test_effective_crosswalk_has_all_five_ratified_claims():
    rows = read_jsonl(AUDIT / 'http010_claim_proposition_source_crosswalk_v2_adjudicated.jsonl')
    assert len(rows) == 5
    assert {r['claim_id'] for r in rows} == {f'HTTP-010-C0{i}' for i in range(1, 6)}
    assert all(r['status'] == r['adjudication_status'] == 'researcher_ratified' for r in rows)
    assert all(r['effective_crosswalk_version'] == 'v2' for r in rows)
def test_ratified_link_counts_and_claim_distribution():
    rows = read_jsonl(AUDIT / 'http010_claim_proposition_source_crosswalk_v2_adjudicated.jsonl')
    assert {r['claim_id']: len(r['adjudicated_proposition_links']) for r in rows} == {'HTTP-010-C01': 0, 'HTTP-010-C02': 0, 'HTTP-010-C03': 9, 'HTTP-010-C04': 9, 'HTTP-010-C05': 9}
    assert sum(len(r['adjudicated_proposition_links']) for r in rows) == 27
    assert all(not r['adjudicated_contextual_proposition_links'] for r in rows)
def test_no_link_decisions_are_retained():
    rows = {r['claim_id']: r for r in read_jsonl(AUDIT / 'http010_claim_proposition_source_crosswalk_v2_adjudicated.jsonl')}
    assert rows['HTTP-010-C01']['adjudicated_proposition_links'] == []
    assert rows['HTTP-010-C02']['adjudicated_proposition_links'] == []
def test_all_direct_links_match_gold_and_provenance():
    rows = read_jsonl(AUDIT / 'http010_claim_proposition_source_crosswalk_v2_adjudicated.jsonl')
    gold = {p['proposition_id']: p for p in read_jsonl(ANNOTATIONS / 'adjudicated_propositions_v6.jsonl') if p['episode_id'] == 'HTTP-010'}
    provenance = {p['proposition_id']: p for p in read_jsonl(ANNOTATIONS / 'http010_adjudicated_source_provenance_v1.jsonl')}
    for row in rows:
        for link in row['adjudicated_proposition_links']:
            p, s = gold[link['proposition_id']], provenance[link['proposition_id']]
            assert set(link['evidence_id_overlap']).issubset(set(row['episode_evidence_ids']))
            assert set(link['evidence_id_overlap']).issubset(set(p['evidence_ids']))
            assert link['adjudication_status'] == 'researcher_ratified'
            assert link['version_id'] == p['version_id'] == s['version_id']
            assert link['version_order'] == p['version_order'] == s['version_order']
            assert link['version_context_id'] == s['version_context_id']
            assert link['source_span_sha256'] == s['document_span']['surface_sha256']
            assert link['git_blob_sha1'] == s['git_blob_sha1']
            assert link['source_document_sha256'] == s['source_document_sha256']
def test_three_requirement_families_exist_at_four_version_states():
    rows = read_jsonl(AUDIT / 'http010_claim_proposition_source_crosswalk_v2_adjudicated.jsonl')
    ids = {l['proposition_id'] for r in rows for l in r['adjudicated_proposition_links']}
    for v in range(4):
        for family in ['MUST_401', 'MAY_OTHER', 'PROXY_MUST_NOT']:
            assert f'HTTP-010-PROP-{family}-V00{v}' in ids
    assert len(ids) == 12
def test_head_and_merge_are_distinct_states_for_shared_e05():
    rows = read_jsonl(AUDIT / 'http010_claim_proposition_source_crosswalk_v2_adjudicated.jsonl')
    for claim_id in ['HTTP-010-C03', 'HTTP-010-C04', 'HTTP-010-C05']:
        row = next(r for r in rows if r['claim_id'] == claim_id)
        links = [l for l in row['adjudicated_proposition_links'] if 'HTTP-010-E05' in l['evidence_id_overlap']]
        assert len(links) == 6
        assert {l['version_role'] for l in links} == {'pr_head', 'merge_result'}
        assert len({l['git_blob_sha1'] for l in links}) == 1
def test_unmapped_claim_evidence_remains_visible():
    rows = {r['claim_id']: r for r in read_jsonl(AUDIT / 'http010_claim_proposition_source_crosswalk_v2_adjudicated.jsonl')}
    assert rows['HTTP-010-C03']['evidence_ids_without_shared_proposition_pointer'] == ['HTTP-010-E03']
    assert rows['HTTP-010-C04']['evidence_ids_without_shared_proposition_pointer'] == []
    assert rows['HTTP-010-C05']['evidence_ids_without_shared_proposition_pointer'] == ['HTTP-010-E01', 'HTTP-010-E02', 'HTTP-010-E03']
def test_grammar_and_informative_warning_are_not_promoted():
    rows = read_jsonl(AUDIT / 'http010_claim_proposition_source_crosswalk_v2_adjudicated.jsonl')
    ids = {l['proposition_id'] for r in rows for l in r['adjudicated_proposition_links']}
    assert len(ids) == 12
    assert all('GRAMMAR' not in x and 'WARNING' not in x for x in ids)
def test_original_proposal_and_pending_ledger_are_preserved():
    proposal = read_jsonl(AUDIT / 'http010_claim_proposition_source_crosswalk_v1_proposed.jsonl')
    pending = read_jsonl(AUDIT / 'http010_claim_proposition_source_decisions_v1_proposed.jsonl')
    assert len(proposal) == len(pending) == 5
    assert all(r['status'] == 'pending_researcher_review' for r in proposal)
    assert all(d['decision'] == 'pending' and d['status'] == 'pending_researcher_ratification' for d in pending)
def test_decision_ledger_manifest_are_fully_ratified():
    decisions = read_jsonl(AUDIT / 'http010_claim_proposition_source_decisions_v2_adjudicated.jsonl')
    assert len(decisions) == 5
    assert all(d['decision'] == 'accept_as_proposed' and d['status'] == 'researcher_ratified' for d in decisions)
    manifest = json.loads((AUDIT / 'http010_claim_proposition_source_crosswalk_manifest_v2.json').read_text())
    assert manifest['status'] == 'researcher_ratified_all_five_claim_rows'
    assert manifest['counts']['direct_shared_evidence_pointer_links'] == 27
    assert manifest['counts']['pending_claim_rows'] == 0
