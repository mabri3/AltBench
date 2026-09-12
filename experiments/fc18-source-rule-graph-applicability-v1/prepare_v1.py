#!/usr/bin/env python3
"""Prepare and freeze the experiment-local inputs without model calls."""
from __future__ import annotations
import hashlib, json, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / 'experiments/jit-sol-map-branch-admission-prompt-ablation-v1/freeze-manifest-v1.json'
CELL_IDS = ['fc18-future-route','fc18-n1-scope','fc18-n2-parallel-duty','fc18-n2-required-controls']

def sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()
def rec(p: Path) -> dict:
    s=p.read_text(encoding='utf-8')
    return {'path':str(p.relative_to(ROOT)), 'sha256':sha(p), 'characters':len(s), 'words':len(s.split())}
def read(p: Path): return json.loads(p.read_text(encoding='utf-8'))
def write(p: Path, x):
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def main():
    prior=read(PRIOR); cells=[]; sources={}; frozen={}
    frozen_paths=[PRIOR]
    for c in prior['cells']:
        if c['id'] not in CELL_IDS: continue
        out=HERE/'frozen-inputs'/c['id']; out.mkdir(parents=True,exist_ok=True)
        arts=c['artifacts']
        src=ROOT/arts['map_messages']['path']; schema=ROOT/arts['map_schema']['path']; final=ROOT/arts['final_messages']['path']; packet=ROOT/arts['packet']['path']
        for name,p in [('control-map-messages.json',src),('map-schema.json',schema),('final-messages.json',final),('candidate-packet.md',packet)]:
            shutil.copy2(p,out/name); frozen_paths.append(out/name)
        msgs=read(src); user=next(x['content'] for x in msgs if x['role']=='user')
        marker='SUPPLIED SOURCES\n'; start=user.index(marker)+len(marker)
        arr,_=json.JSONDecoder().raw_decode(user[start:])
        for s in arr: sources[s['id']]=s
        ec=dict(c['evaluator']); ec['reference_answer']=None
        cell={'id':c['id'],'question_id':c['question_id'],'cohort':c['cohort'],'treatment_label':c['treatment_label'],'transfer_target':c['transfer_target'],'evaluator':ec,'input_dir':str(out.relative_to(ROOT))}
        cells.append(cell)
    source_list=sorted(sources.values(),key=lambda x:x['id'])
    hierarchy=[{'source_id':s['id'],'authority_type':s.get('authority_type'),'law_family':s.get('law_family'),'citation':s.get('citation'),'locator':s.get('locator')} for s in source_list]
    graph_input={'source_hierarchy':hierarchy,'sources':source_list}
    write(HERE/'source-graph-input-v1.json',graph_input); frozen_paths.append(HERE/'source-graph-input-v1.json')
    write(HERE/'cells-v1.json',cells); frozen_paths.append(HERE/'cells-v1.json')
    for p in [HERE/'source-rule-graph-schema-v1.json',HERE/'applicability-ledger-schema-v1.json',HERE/'source-graph-builder-prompt-v1.md',HERE/'source-graph-audit-prompt-v1.md',HERE/'origin-v1.md',HERE/'test-protocol-v1.md',HERE/'source-coverage-v1.md',HERE/'prepare_v1.py',HERE/'README.md']:
        frozen_paths.append(p)
    write(HERE/'freeze-manifest-v1.json',{
      'schema_version':1,'experiment_id':HERE.name,'title':'FC18 Source Rule Graph and Applicability Ledger Probe','created_on':'2026-08-23','status':'frozen',
      'graph_builder':{'provider':'chatgpt','model':'gpt-5.6-sol','effort':'high'},'graph_auditor':{'provider':'chatgpt','model':'gpt-5.6-sol','effort':'high','isolated':True},
      'control_map':{'provider':'chatgpt','model':'gpt-5.6-sol','effort':'high','prompt':'exact frozen per-cell current messages'},
      'treatment_ledger':{'provider':'chatgpt','model':'gpt-5.6-sol','effort':'high','prompt':'experiment-local applicability prompt'},
      'final_model':{'provider':'chatgpt','model':'gpt-5.6-luna','effort':'medium'},'judge':{'provider':'chatgpt','model':'gpt-5.6-sol','effort':'medium'},'cells':cells,
      'expected_calls':{'graph_builder':1,'graph_auditor':1,'control_maps':4,'treatment_ledgers':4,'luna_finals':8,'intermediate_judges':4,'final_judges':4,'total_fresh':26},
      'blind_label_balance':{'treatment_as_candidate_a':2,'treatment_as_candidate_b':2},'stop_rule':{'graph_versions':1,'fresh_runs':1,'adaptive_stability_claim':False},
      'frozen_artifacts':{str(p.relative_to(ROOT)):sha(p) for p in sorted(set(frozen_paths))}
    })
    write(HERE/'preflight-v1.json',{'status':'pass','no_model_calls':True,'source_count':len(source_list),'cells':CELL_IDS,'candidate_evaluator_separation_passed':True,'expected_calls':26})
    (HERE/'run-log-v1.md').write_text('# Run log, Version 1\n\nStatus: **frozen; not run**\n\nNo model calls have run. The no-call preparation created the frozen source union and four local cell input sets.\n',encoding='utf-8')
    print(json.dumps({'status':'FROZEN','cells':len(cells),'sources':len(source_list),'expected_calls':26},indent=2))
if __name__=='__main__': main()
