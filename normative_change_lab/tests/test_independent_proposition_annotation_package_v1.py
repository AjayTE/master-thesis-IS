import hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'corpus' / 'experiments' / 'proposition_annotation_v1'

def read_jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding='utf-8').splitlines() if x.strip()]

def test_source_window_count_and_modes_are_explicit():
    rows = read_jsonl(BASE / 'source_windows_master_v1.jsonl')
    assert len(rows) == 42
    assert sum(x['mode'] == 'inline_text' for x in rows) == 39
    assert sum(x['mode'] == 'official_locator_only' for x in rows) == 3
    assert sum(x['source_type'] in {'commit_pinned_rfcxml','commit_pinned_rfcxml_supplement'} for x in rows) == 37
    assert sum(x['source_type'] in {'published_standard_html_extraction','published_standard_text'} for x in rows) == 2

def test_blind_packets_share_ids_but_have_different_order_and_no_gold_fields():
    a = read_jsonl(BASE / 'annotator_a_blind_v1.jsonl')
    b = read_jsonl(BASE / 'annotator_b_blind_v1.jsonl')
    ids_a = {x['annotation_id'] for x in a}; ids_b = {x['annotation_id'] for x in b}
    assert len(ids_a) == len(ids_b) == 42
    assert ids_a == ids_b
    assert [x['annotation_id'] for x in a] != [x['annotation_id'] for x in b]
    forbidden = {'episode_id','version_id','proposition_id','requirement_family_id','evidence_ids','source_record_ids','commit_sha','adjudication','gold','internal_key','source_input_id'}
    assert all(not (forbidden & set(x)) for x in a + b)

def test_inline_text_hashes_are_exact_and_locator_tasks_have_no_copied_text():
    rows = read_jsonl(BASE / 'source_windows_master_v1.jsonl')
    for row in rows:
        if row['mode'] == 'inline_text':
            assert row['source_text']
            assert hashlib.sha256(row['source_text'].encode('utf-8')).hexdigest() == row['source_text_sha256']
        else:
            assert row['source_text'] is None
            assert row['source_text_sha256'] is None
            assert row['source_uri'].startswith('https://www.rfc-editor.org/')

def test_gold_alignment_covers_all_82_reference_rows():
    rows = read_jsonl(BASE / 'researcher_gold_alignment_key_v1.jsonl')
    assert len(rows) == 82
    statuses = {s: sum(x['alignment_status'] == s for x in rows) for s in {x['alignment_status'] for x in rows}}
    assert statuses == {'exact_substring': 80, 'official_locator_only': 2}
    assert all(x['annotation_id'].startswith('ANN-') for x in rows)

def test_count_reconciliation_and_supplemental_windows_are_recorded():
    manifest = json.loads((BASE / 'researcher_source_window_manifest_v1.json').read_text(encoding='utf-8'))
    c = manifest['counts']; r = manifest['source_count_reconciliation']
    assert c['annotation_units'] == 42 and c['inline_text_windows'] == 39
    assert r['prior_v6_manifest_commit_pinned_rows'] == 37
    assert r['initial_direct_enumeration_commit_context_rows'] == 34
    assert r['supplementary_commit_pinned_section_windows_added'] == 3
    assert r['final_commit_pinned_text_windows'] == 37

def test_locator_correction_candidate_is_explicit_and_not_silently_overwritten():
    rows = read_jsonl(BASE / 'source_windows_master_v1.jsonl')
    item = next(x for x in rows if x.get('episode_id') == 'HTTP-004' and x.get('version_role') == 'published_standard' and x.get('locator_correction_candidate'))
    assert item['locator_correction_candidate']['prior_locator'] == 'RFC 9110 §2.3'
    assert item['locator_correction_candidate']['corrected_locator'] == 'RFC 9110 §4.1'

def test_supplementary_source_windows_include_all_five_previously_unmapped_spans():
    key = read_jsonl(BASE / 'researcher_gold_alignment_key_v1.jsonl')
    targets = {'HTTP-003-PROP-57fde11878ca3553a5cb','HTTP-004-PROP-d9075c4df6d62fbc607b','HTTP-004-PROP-7783be8876a8c5421d4b','HTTP-004-PROP-e7bc4a1941cd7da3b4af','HTTP-004-PROP-bb802417e90a0d55fe5f'}
    rows = [x for x in key if x['proposition_id'] in targets]
    assert len(rows) == 5
    assert all(x['alignment_status'] == 'exact_substring' for x in rows)

