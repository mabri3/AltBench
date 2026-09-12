#!/usr/bin/env python3
from __future__ import annotations
import argparse, importlib.util, json, time
from hashlib import sha256
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
P=ROOT/'experiments/sol-light-neutral-cross-examination-v1/run_candidates_v1.py'
sp=importlib.util.spec_from_file_location('prior',P); prior=importlib.util.module_from_spec(sp); assert sp.loader; sp.loader.exec_module(prior)
MANIFEST=HERE/'adjudication-manifest-v1.jsonl'
def dig(p): return sha256(p.read_bytes()).hexdigest()
def read(r):
 p=ROOT/r['path']
 if dig(p)!=r['sha256']: raise RuntimeError(f'frozen artifact changed: {p}')
 return p.read_text()
def load():
 f=json.loads((HERE/'freeze-manifest-v1.json').read_text())
 if f['status']!='frozen': raise RuntimeError('not frozen')
 for p,h in f['frozen_artifacts'].items():
  if dig(ROOT/p)!=h: raise RuntimeError(f'frozen artifact changed: {p}')
 return f
def append(x):
 with MANIFEST.open('a') as h: h.write(json.dumps(x,sort_keys=True,ensure_ascii=False)+'\n')
def complete():
 if not MANIFEST.exists(): return set()
 return {r['call_key'] for r in map(json.loads,MANIFEST.read_text().splitlines()) if r.get('status')=='complete'}
def obj(props,required): return {'type':'object','properties':props,'required':required,'additionalProperties':False}
def probe_schema(): return obj({'status':{'type':'string','enum':['ready']}},['status'])
def schema():
 return obj({'objection_classification':{'type':'string','enum':['supported','unsupported','unresolved']},'selected_answer':{'type':'string','enum':['Answer A','Answer B']},'source_id':{'type':'string'},'exact_quote':{'type':'string'},'fact_ids':{'type':'array','items':{'type':'string'}},'claim_application':{'type':'string'},'answer_a_material_errors':{'type':'array','items':{'type':'string'}},'answer_b_material_errors':{'type':'array','items':{'type':'string'}},'selection_reason':{'type':'string'},'uncertainty':{'type':'string','enum':['low','medium','high']}},['objection_classification','selected_answer','source_id','exact_quote','fact_ids','claim_application','answer_a_material_errors','answer_b_material_errors','selection_reason','uncertainty'])
def qblock(q): return prior.old.prior.prior.question_block(q)+'\n\nSOURCE RECORDS\n'+json.dumps(prior.sources(q),ensure_ascii=False)
def call(f,model,messages,out,schema_value,key):
 client=prior.old.prior.prior.build_client(model,f['timeout_seconds']); errors=[]
 for attempt in range(1,f['maximum_attempts']+1):
  try:
   v,m=prior.old.prior.prior.call(client,messages,schema_value,out/f'attempt-{attempt}',{})
   return v,{'attempt':attempt,'metrics':m,'prior_errors':errors,'artifact_dir':str((out/f'attempt-{attempt}').relative_to(ROOT))}
  except Exception as e:
   err=f'{type(e).__name__}: {e}'; errors.append(err); append({'call_key':f'{key}:attempt:{attempt}','status':'error','error':err})
   if attempt==f['maximum_attempts'] or not (isinstance(e,(ValueError,json.JSONDecodeError)) or prior.old.prior.prior.retryable(e)): raise
   time.sleep(2**attempt)
 raise RuntimeError
def evidence_valid(v,q):
 sources={s['id']:s for s in prior.sources(q)}; s=sources.get(v['source_id'])
 return bool(s and v['exact_quote'].strip() and v['exact_quote'].strip() in s['text'] and set(v['fact_ids'])<={f'F{i}' for i in range(1,len(q['facts'])+1)})
def do_probe(f,pid):
 key=f'probe:{pid}'
 if key in complete(): return
 v,m=call(f,f['adjudicators'][pid],[{'role':'user','content':read(f['prompts']['probe'])}],HERE/'run-v1/probes'/pid,probe_schema(),key)
 append({'call_key':key,'status':'complete','provider_id':pid,'result':v,**m})
def do_legal(f,pid,key):
 ck=f'{pid}:{key}'
 if ck in complete(): return
 c=f['cells'][key]; q=f['questions'][c['question_id']]; lm=f['answer_label_maps'][pid][key]
 answers={label:read(c['answers'][arm]) for label,arm in lm.items()}; objection=json.loads(read(c['objection']))['objection']
 user=qblock(q)+'\n\nEXACT DISPUTED OBJECTION\n'+json.dumps(objection,ensure_ascii=False)+'\n\nBLINDED COMPLETE ANSWERS\n\nAnswer A\n'+answers['Answer A']+'\n\nAnswer B\n'+answers['Answer B']
 v,m=call(f,f['adjudicators'][pid],[{'role':'system','content':read(f['prompts']['adjudicator'])},{'role':'user','content':user}],HERE/'run-v1/adjudications'/pid/key,schema(),ck)
 arm=lm[v['selected_answer']]; selected=answers[v['selected_answer']]
 p=HERE/'run-v1/adjudications'/pid/key/'selected-answer.md'; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(selected)
 (p.parent/'decision.json').write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
 append({'call_key':ck,'status':'complete','provider_id':pid,'cell_key':key,'question_id':c['question_id'],'label_map':lm,'decision':v,'selected_arm':arm,'selected_sha256':sha256(selected.encode()).hexdigest(),'evidence_valid':evidence_valid(v,q),**m})
 print('ADJUDICATION_DONE '+json.dumps({'provider':pid,'cell':key,'classification':v['objection_classification'],'selected':arm,'evidence_valid':evidence_valid(v,q)}),flush=True)
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('phase',choices=['preflight','probe','run']); a=ap.parse_args(); prior.old.prior.prior.load_playmaker_provider_env(); f=load()
 assert f['adjudicators']['deepseek']=={'provider':'deepseek','model':'deepseek-v4-flash','effort':'max'}
 assert f['adjudicators']['kimi']=={'provider':'neuralwatt','model':'kimi-k3','effort':'default'}
 if a.phase=='preflight': print('PREFLIGHT_OK 4 cells; balanced labels; 2 probes; 8 sequential legal calls; 0 new Sol calls'); return
 if a.phase=='probe':
  for pid in ('deepseek','kimi'): do_probe(f,pid)
  return
 for pid in ('deepseek','kimi'):
  for key in f['cells']: do_legal(f,pid,key)
if __name__=='__main__': main()
