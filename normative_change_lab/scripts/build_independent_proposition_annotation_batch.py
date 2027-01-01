#!/usr/bin/env python3
"""Rebuild blind proposition annotation packets and researcher alignment key."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from typing import Any

def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows=[]
    for line_no,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
        if not line.strip(): continue
        try: row=json.loads(line)
        except json.JSONDecodeError as exc: raise ValueError(f'{path}:{line_no}: {exc}') from exc
        if not isinstance(row,dict): raise ValueError(f'{path}:{line_no}: expected object')
        rows.append(row)
    return rows

def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text(''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in rows),encoding='utf-8')

def digest(text: str) -> str:
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def fnv1a32(text: str) -> int:
    value=2166136261
    for byte in text.encode('utf-8'):
        value ^= byte
        value = (value * 16777619) & 0xffffffff
    return value

def normalize_surface(text: str) -> str:
    import re
    return re.sub(r'\\s+',' ',re.sub(r'</?[A-Za-z][^>]*>',' ',text)).strip()

def make_packet_row(source: dict[str, Any], order: int) -> dict[str, Any]:
    base={'schema_version':'1.0.0','annotation_id':source['annotation_id'],'packet_order':order}
    if source['mode']=='inline_text':
        if digest(source['source_text']) != source['source_text_sha256']:
            raise ValueError(f"Source text hash mismatch: {source['annotation_id']}")
        return base | {'source_mode':'inline_text','source_text':source['source_text'],
                       'source_text_sha256':source['source_text_sha256'],
                       'offset_unit':'python_unicode_codepoint','end_offset_exclusive':True}
    return base | {'source_mode':'official_locator_only','official_source_uri':source['source_uri'],
                   'exact_source_locator':source['document_locator'],
                   'response_instruction':'Open the official source at the locator. Quote exact proposition spans and provide source line locators; leave character offsets null.'}

def build_alignment(gold: list[dict[str, Any]], sources: list[dict[str, Any]]) -> list[dict[str, Any]]:
    output=[]
    for target in gold:
        candidates=[x for x in sources if x['episode_id']==target['episode_id'] and x['version_id']==target['version_id']]
        chosen=None; start=None; status=None
        for source in candidates:
            if source['mode']!='inline_text': continue
            pos=source['source_text'].find(target['surface_text'])
            if pos>=0: chosen=source;start=pos;status='exact_substring';break
            if normalize_surface(target['surface_text']) in normalize_surface(source['source_text']):
                chosen=source;status='normalized_substring_only';break
        if chosen is None:
            chosen=next((x for x in candidates if x['mode']=='official_locator_only'),None)
            if chosen: status='official_locator_only'
        if chosen is None:
            raise ValueError(f"No source window for {target['proposition_id']} ({target['version_id']})")
        output.append({'proposition_id':target['proposition_id'],'episode_id':target['episode_id'],
            'version_id':target['version_id'],'annotation_id':chosen['annotation_id'],
            'source_input_id':chosen['source_input_id'],'document_locator':chosen['document_locator'],
            'reference_surface_sha256':target['surface_sha256'],'exact_source_text_start':start,
            'exact_source_text_end':start+len(target['surface_text']) if start is not None else None,
            'alignment_status':status,'reference_fields':{k:target.get(k) for k in ('force','modal_surface','modal_encoding','actor','action','object','scope','condition','polarity','exception')}})
    return output

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-master',type=Path,required=True)
    parser.add_argument('--gold',type=Path,required=True)
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    sources=read_jsonl(args.source_master); gold=read_jsonl(args.gold)
    if len(sources)!=42: raise ValueError(f'Expected 42 source units, got {len(sources)}')
    if sum(x['mode']=='inline_text' for x in sources)!=39: raise ValueError('Expected 39 inline windows')
    if sum(x['mode']=='official_locator_only' for x in sources)!=3: raise ValueError('Expected three locator-only tasks')
    if len({x['annotation_id'] for x in sources})!=len(sources): raise ValueError('Duplicate annotation IDs')
    alignment=build_alignment(gold,sources)
    if len(alignment)!=82: raise ValueError(f'Expected 82 aligned gold references, got {len(alignment)}')
    packets={}
    for label in ('A','B'):
        ordered=sorted(sources,key=lambda x:fnv1a32("annotator-{}|{}".format(label,x["annotation_id"])))
        packets[label]=[make_packet_row(x,i+1) for i,x in enumerate(ordered)]
    args.output_dir.mkdir(parents=True,exist_ok=True)
    write_jsonl(args.output_dir/'annotator_a_blind_v1.jsonl',packets['A'])
    write_jsonl(args.output_dir/'annotator_b_blind_v1.jsonl',packets['B'])
    write_jsonl(args.output_dir/'researcher_gold_alignment_key_v1.jsonl',alignment)
    return 0

if __name__=='__main__': raise SystemExit(main())