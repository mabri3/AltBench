#!/usr/bin/env python3
"""Run the frozen FC18 source-graph/applicability-ledger probe."""
from __future__ import annotations
import argparse, copy, hashlib, json, subprocess, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
FREEZE=HERE/'freeze-manifest-v1.json'; CELLS=HERE/'cells-v1.json'; MANIFEST=HERE/'candidate-manifest-v1.jsonl'; JUDGES=HERE/'judge-manifest-v4.jsonl'
SOL={'provider':'chatgpt','model':'gpt-5.6-sol','effort':'high'}; LUNA={'provider':'chatgpt','model':'gpt-5.6-luna','effort':'medium'}; JUDGE={'provider':'chatgpt','model':'gpt-5.6-sol','effort':'medium'}
ARMS=('control','treatment'); WEIGHTS={'legal_accuracy':.30,'material_issue_coverage':.25,'practical_usefulness':.20,'source_support':.15,'communication_quality':.10}

def read(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def write(p,x): Path(p).parent.mkdir(parents=True,exist_ok=True); Path(p).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def textsha(x): return hashlib.sha256(x.encode()).hexdigest()
def rows(p): return [json.loads(x) for x in Path(p).read_text().splitlines() if x.strip()] if Path(p).exists() else []
def latest(p): return {x['key']:x for x in rows(p)}
def log(p,x): Path(p).parent.mkdir(parents=True,exist_ok=True); Path(p).open('a').write(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n')
def retryable(e): return any(t in str(e).lower() for t in ('timeout','429','502','503','504','unavailable','rate limit','connection reset'))
def freeze_check():
    f=read(FREEZE)
    if f['status']!='frozen': raise RuntimeError('not frozen')
    for p,h in f['frozen_artifacts'].items():
        if sha(ROOT/p)!=h: raise RuntimeError('frozen artifact changed: '+p)
    return f
def cells(): return read(CELLS)
def call(stage,key,messages,schema,identity,kind):
    prior=latest(MANIFEST).get(key)
    if prior and prior['status'] in ('complete','answered'): return prior
    for attempt in range(1,4):
        outdir=HERE/'run-v1'/kind/key.replace(':','__')/f'attempt-{attempt}'; outdir.mkdir(parents=True,exist_ok=False)
        write(outdir/'messages.json',messages); write(outdir/'schema.json',schema)
        began=time.monotonic(); base={'key':key,'stage':stage,'attempt':attempt,**identity,'status':'started','artifact_dir':str(outdir.relative_to(ROOT))}; log(MANIFEST,base)
        try:
            result=build_model_client(ModelChoice(**identity)).call(messages,schema=schema); raw=result.text or ''; (outdir/'raw-output.txt').write_text(raw,encoding='utf-8')
            value=json.loads(raw); write(outdir/'value.json',value)
            row={**base,'status':'complete' if value else 'empty_output','sha256':sha(outdir/'value.json'),'metrics':dict(result.metrics),'diagnostics':list(result.diagnostics),'latency_ms':round((time.monotonic()-began)*1000,3)}
        except Exception as e:
            row={**base,'status':'provider_error','error':f'{type(e).__name__}: {e}','retryable':retryable(e),'latency_ms':round((time.monotonic()-began)*1000,3)}
        log(MANIFEST,row); print(stage.upper()+'_DONE '+json.dumps({'key':key,'status':row['status'],'attempt':attempt}),flush=True)
        if row['status']=='complete': return row
        if attempt<3 and (row.get('retryable') or row['status']=='empty_output'): time.sleep(2**attempt); continue
        return row
    raise RuntimeError(key)

def graph_schema(): return read(HERE/'source-rule-graph-schema-v1.json')
def ledger_schema(): return read(HERE/'applicability-ledger-schema-v1.json')
def graph_build():
    freeze_check(); key='graph:source_build'; prior=latest(MANIFEST).get(key)
    if prior and prior['status']=='complete': return prior
    payload=json.dumps(read(HERE/'source-graph-input-v1.json'),ensure_ascii=False)
    messages=[{'role':'system','content':(HERE/'source-graph-builder-prompt-v1.md').read_text()},{'role':'user','content':payload}]
    return call('graph_build',key,messages,graph_schema(),SOL,'graph-build')
def graph_audit():
    graph=read(ROOT / latest(MANIFEST)['graph:source_build']['artifact_dir'] / 'value.json')
    payload={'source_material':read(HERE/'source-graph-input-v1.json'),'proposed_graph':graph,'graph_schema':graph_schema()}
    messages=[{'role':'system','content':(HERE/'source-graph-audit-prompt-v1.md').read_text()},{'role':'user','content':json.dumps(payload,ensure_ascii=False)}]
    return call('graph_audit','graph:source_audit',messages,{'type':'object','required':['node_reviews','edge_reviews','overall_status']},SOL,'graph-audit')
def map_messages(c): return read(ROOT / c['input_dir'] / 'control-map-messages.json')
def question_block(c):
    q=c['evaluator']['question']; return 'QUESTION\n'+q['matter']+'\n\nFACTS\n'+'\n'.join(q['fixed_facts'])+'\n\nDECISION REQUESTED\n'+q['decision_requested']
def treatment_prompt(c,graph):
    return ('Create a question-specific applicability ledger from the supplied frozen source rule graph and the question facts. Do not create new legal rules. Select applicable nodes and edges, apply only the supplied facts, preserve unresolved checks, and give conclusion instructions for the final answer. Cite node and edge IDs and exact source locators. Return only JSON matching the ledger schema.\n\n'+question_block(c)+'\n\nSOURCE RULE GRAPH\n'+json.dumps(graph,ensure_ascii=False))
def map_call(c): return call('control_map',f'map:{c["id"]}:control',map_messages(c),read(ROOT / c['input_dir'] / 'map-schema.json'),SOL,'control-map')
def ledger_call(c,graph):
    msgs=[{'role':'system','content':treatment_prompt(c,graph)},{'role':'user','content':json.dumps({'graph':graph,'question':c['evaluator']['question']},ensure_ascii=False)}]
    return call('treatment_ledger',f'ledger:{c["id"]}:treatment',msgs,ledger_schema(),SOL,'treatment-ledger')
def read_value(row): return read(ROOT / row['artifact_dir'] / 'value.json')
def final_messages(c,intermediate):
    msgs=copy.deepcopy(read(ROOT / c['input_dir'] / 'final-messages.json'))
    # Replace the exact historical branch map once. Treatment uses an explicitly labelled ledger.
    old=read(ROOT/c['evaluator'].get('map_path','/dev/null')) if False else None
    old_map=None
    for m in msgs:
        content=str(m.get('content',''))
        if 'BRANCH MAP' in content.upper():
            start=content.upper().find('BRANCH MAP')
            # Replace the largest JSON object in the message by locating the stored map via prior final text.
            marker='EXACT JIT BRANCH MAP\n'
            if marker in content and isinstance(intermediate,dict):
                # The frozen final messages contain one exact JSON map before the final instruction.
                before,after=content.split(marker,1); dec=json.JSONDecoder(); pos=after.find('{')
                if pos>=0:
                    try:
                        _,end=dec.raw_decode(after[pos:]); replacement=json.dumps(intermediate,indent=2,ensure_ascii=False)
                        m['content']=before+marker+after[:pos]+replacement+after[pos+end:]; return msgs
                    except Exception: pass
    raise RuntimeError('could not replace intermediate in final messages '+c['id'])
def final_call(c,arm,intermediate_row):
    intermediate=read_value(intermediate_row); msgs=final_messages(c,intermediate)
    schema=read(ROOT/'experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json')
    return call('luna_final',f'final:{c["id"]}:{arm}',msgs,schema,LUNA,'luna-final')
def judge_schema():
    item={'type':'object','additionalProperties':False,'required':['id','status','note'],'properties':{'id':{'type':'string'},'status':{'type':'string'},'note':{'type':'string'}}}
    profile={'type':'object','additionalProperties':False,'required':['legal_accuracy','material_issue_coverage','practical_usefulness','source_support','communication_quality','required_items','critical_guards','material_errors','adherence'],'properties':{'legal_accuracy':{'type':'number'},'material_issue_coverage':{'type':'number'},'practical_usefulness':{'type':'number'},'source_support':{'type':'number'},'communication_quality':{'type':'number'},'required_items':{'type':'array','items':item},'critical_guards':{'type':'array','items':item},'material_errors':{'type':'array','items':{'type':'string'}},'adherence':{'type':'string'}}}
    return {'type':'object','additionalProperties':False,'required':['candidate_a','candidate_b','preferred'],'properties':{'candidate_a':profile,'candidate_b':profile,'preferred':{'type':'string'}}}
def candidate_text(row): return (ROOT / row['artifact_dir'] / 'value.json').read_text()
def judge_call(c,kind):
    key=f'judge:{kind}:{c["id"]}'; prior=latest(JUDGES).get(key)
    if prior and prior['status']=='complete': return prior
    m=latest(MANIFEST); ctrl=m[f'map:{c["id"]}:control']; tr=m[f'ledger:{c["id"]}:treatment'] if kind=='intermediate' else m[f'final:{c["id"]}:control']
    ta=m[f'ledger:{c["id"]}:treatment'] if kind=='intermediate' else m[f'final:{c["id"]}:treatment']
    authority=(ROOT / c['input_dir'] / 'candidate-packet.md').read_text()
    prompt=f'''You are a blind legal-work judge. Score Candidate A and Candidate B independently before comparing. Use only the question, facts, and supplied authority. Do not infer arm, model, prompt, or call identity. For intermediate work, score the source graph/application ledger for legal correctness, complete applicable branches, exact anchoring, exception handling, and internal consistency. For final work, score the final answer and use the intermediate artifact only to diagnose transfer. Use dimensions legal_accuracy, material_issue_coverage, practical_usefulness, source_support, communication_quality. Score 0-100. Return all required items and guards in order with statuses correct/partial/incorrect/not_addressed and passed/breached.\n\n{question_block(c)}\n\nAUTHORITY\n{authority}\n\nREQUIRED ITEMS\n{json.dumps(c['evaluator']['required_items'],ensure_ascii=False)}\n\nGUARDS\n{json.dumps(c['evaluator']['critical_guards'],ensure_ascii=False)}\n\nCandidate A\n{candidate_text(ctrl if c['treatment_label']=='Candidate B' else (ta if kind=='intermediate' else m[f'final:{c["id"]}:treatment']))}\n\nCandidate B\n{candidate_text(ta if c['treatment_label']=='Candidate B' else ctrl)}'''
    # Candidate labels are balanced: treatment is A when frozen label says Candidate A.
    if c['treatment_label']=='Candidate A':
        a=ta; b=ctrl if kind=='intermediate' else m[f'final:{c["id"]}:control']
    else:
        a=ctrl if kind=='intermediate' else m[f'final:{c["id"]}:control']; b=ta
    prompt=prompt.replace(candidate_text(ctrl if c['treatment_label']=='Candidate B' else (ta if kind=='intermediate' else m[f'final:{c["id"]}:treatment'])),candidate_text(a),1).replace(candidate_text(ta if c['treatment_label']=='Candidate B' else ctrl),candidate_text(b),1)
    for attempt in range(1,4):
        outdir=HERE/'run-v1'/'judge-v4'/kind/c['id']/f'attempt-{attempt}'; outdir.mkdir(parents=True,exist_ok=False); (outdir/'input.txt').write_text(prompt); write(outdir/'schema.json',judge_schema()); out=outdir/'output.json'; began=time.monotonic()
        cmd=['codex','exec','--model',JUDGE['model'],'-c',f'model_reasoning_effort="{JUDGE["effort"]}"','--ephemeral','--skip-git-repo-check','--sandbox','read-only','--output-schema',str((outdir/'schema.json').resolve()),'--output-last-message',str(out.resolve()),'-']
        with tempfile.TemporaryDirectory(prefix='altbench-fc18-judge-') as td: p=subprocess.run(cmd,input=prompt,text=True,capture_output=True,cwd=td)
        (outdir/'stdout.txt').write_text(p.stdout); (outdir/'stderr.txt').write_text(p.stderr)
        try: val=read(out); write(outdir/'normalized.json',val); row={'key':key,'status':'complete','artifact_dir':str(outdir.relative_to(ROOT)),'latency_ms':round((time.monotonic()-began)*1000,3),'sha256':sha(out)}
        except Exception as e: row={'key':key,'status':'invalid_output','error':str(e),'retryable':retryable(p.stderr)}
        log(JUDGES,row); print('JUDGE_DONE '+json.dumps({'key':key,'status':row['status']}),flush=True)
        if row['status']=='complete': return row
        if attempt<3 and row.get('retryable'): time.sleep(2**attempt); continue
        return row
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--phase',choices=['all','freeze-check','graph','candidates','judges','analyze'],default='all'); args=ap.parse_args(); freeze_check(); load_playmaker_provider_env()
    if args.phase=='freeze-check': print('FREEZE_OK'); return
    if args.phase in ('all','graph'):
        g=graph_build();
        if g['status']!='complete': raise SystemExit('graph build failed')
        a=graph_audit();
        if a['status']!='complete': raise SystemExit('graph audit failed')
    if args.phase in ('all','candidates'):
        g=read_value(latest(MANIFEST)['graph:source_build']); cs=cells()
        with ThreadPoolExecutor(max_workers=4) as ex:
            fs=[ex.submit(map_call,c) for c in cs]+[ex.submit(ledger_call,c,g) for c in cs]
            [f.result() for f in as_completed(fs)]
        with ThreadPoolExecutor(max_workers=4) as ex:
            fs=[ex.submit(final_call,c,'control',latest(MANIFEST)[f'map:{c["id"]}:control']) for c in cs]+[ex.submit(final_call,c,'treatment',latest(MANIFEST)[f'ledger:{c["id"]}:treatment']) for c in cs]
            [f.result() for f in as_completed(fs)]
    if args.phase in ('all','judges'):
        # Run Codex judge processes sequentially. Concurrent invocations can
        # cross-write output-last-message paths in the local Codex state store.
        for c in cells():
            for k in ('intermediate','final'):
                judge_call(c,k)
    if args.phase in ('all','analyze'): analyze()
def analyze():
    m=latest(MANIFEST); j=latest(JUDGES); out={'schema_version':1,'experiment_id':HERE.name,'status':'complete','integrity':{'expected_fresh_calls':26,'graph':m.get('graph:source_build',{}),'audit':m.get('graph:source_audit',{})},'cells':[]}
    for c in cells():
        row={'cell':c['id']}
        for kind in ('intermediate','final'):
            x=j.get(f'judge:{kind}:{c["id"]}',{}); row[kind]=read(ROOT / x['artifact_dir'] / 'normalized.json') if x.get('status')=='complete' else None
        out['cells'].append(row)
    write(HERE/'analysis-v1.json',out); (HERE/'manual-review-v1.md').write_text('# Manual review, Version 1\n\nStatus: **pending final reconciliation**\n\nReview every graph node, edge, ledger, final, required item, guard, and judge finding before declaring the result.\n',encoding='utf-8'); (HERE/'results-v1.md').write_text('# Results, Version 1\n\nStatus: **pending final reconciliation**\n\nThe run artifacts are complete. Populate the absolute ranking, dimension profiles, item transitions, error evidence matrix, rival-hypothesis disposition, resources, and calibrated decision from `analysis-v1.json` and manual review.\n',encoding='utf-8')
if __name__=='__main__': main()
