#!/usr/bin/env python3
from __future__ import annotations
import argparse, importlib.util, json, threading, time
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from typing import Any

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
OLD=ROOT/'experiments/judge-directed-cross-examination-terra-luna-v1'
spec=importlib.util.spec_from_file_location('old',OLD/'run_candidates_v1.py'); old=importlib.util.module_from_spec(spec); assert spec.loader; spec.loader.exec_module(old)
MANIFEST=HERE/'candidate-manifest-v1.jsonl'; LOCK=threading.Lock()

def dig(p): return sha256(p.read_bytes()).hexdigest()
def read(r):
 p=ROOT/r['path'];
 if dig(p)!=r['sha256']: raise RuntimeError(f'frozen artifact changed {p}')
 return p.read_text()
def load():
 f=json.loads((HERE/'freeze-manifest-v1.json').read_text())
 if f['status']!='frozen': raise RuntimeError('not frozen')
 for p,h in f['frozen_artifacts'].items():
  if dig(ROOT/p)!=h: raise RuntimeError(f'frozen artifact changed {p}')
 return f
def append(x):
 with LOCK:
  with MANIFEST.open('a') as h: h.write(json.dumps(x,sort_keys=True,ensure_ascii=False)+'\n')
def done():
 if not MANIFEST.exists(): return set()
 return {x['cell_key'] for x in map(json.loads,MANIFEST.read_text().splitlines()) if x.get('status')=='complete'}
def obj(props,required): return {'type':'object','properties':props,'required':required,'additionalProperties':False}
def answer_schema(): return obj({'answer':{'type':'string'}},['answer'])
def issue_schema():
 i=obj({'issue_id':{'type':'string'},'statement':{'type':'string'}},['issue_id','statement'])
 return obj({'issues':{'type':'array','items':i,'minItems':1,'maxItems':3},'shared_error_hypotheses':{'type':'array','items':{'type':'string'},'maxItems':3}},['issues','shared_error_hypotheses'])
def advocate_schema():
 r=obj({'issue_id':{'type':'string'},'status':{'type':'string','enum':['supported','unsupported','unresolved']},'source_id':{'type':'string'},'exact_quote':{'type':'string'},'fact_ids':{'type':'array','items':{'type':'string'}},'application':{'type':'string'},'strongest_contrary_reading':{'type':'string'}},['issue_id','status','source_id','exact_quote','fact_ids','application','strongest_contrary_reading'])
 return obj({'side':{'type':'string','enum':['current','alternative']},'responses':{'type':'array','items':r,'minItems':1,'maxItems':3},'whole_answer_material_errors':{'type':'array','items':{'type':'string'}}},['side','responses','whole_answer_material_errors'])
def focus_schema(): return obj({'focus_issue_ids':{'type':'array','items':{'type':'string'},'minItems':1,'maxItems':3},'neutral_reasoning':{'type':'string'}},['focus_issue_ids','neutral_reasoning'])
def rebuttal_schema(): return obj({'side':{'type':'string','enum':['current','alternative']},'analysis':{'type':'string'},'remaining_material_errors':{'type':'array','items':{'type':'string'}},'source_id':{'type':'string'},'exact_quote':{'type':'string'},'fact_ids':{'type':'array','items':{'type':'string'}}},['side','analysis','remaining_material_errors','source_id','exact_quote','fact_ids'])
def final_schema(f):
 i=obj({'issue_id':{'type':'string'},'status':{'type':'string','enum':['current_supported','alternative_supported','both_supportable','neither_supported']},'source_id':{'type':'string'},'exact_quote':{'type':'string'},'fact_ids':{'type':'array','items':{'type':'string'}},'reasoning':{'type':'string'}},['issue_id','status','source_id','exact_quote','fact_ids','reasoning'])
 return obj({'disposition':{'type':'string','enum':f['dispositions']},'selected_base':{'type':'string','enum':['current','alternative']},'issue_ledger':{'type':'array','items':i,'minItems':1,'maxItems':3},'current_material_errors':{'type':'array','items':{'type':'string'}},'alternative_material_errors':{'type':'array','items':{'type':'string'}},'counsel_flag':{'type':'string'},'reasoning':{'type':'string'}},['disposition','selected_base','issue_ledger','current_material_errors','alternative_material_errors','counsel_flag','reasoning'])
def repair_schema():
 r=obj({'issue_id':{'type':'string'},'source_id':{'type':'string'},'exact_quote':{'type':'string'},'fact_ids':{'type':'array','items':{'type':'string'}}},['issue_id','source_id','exact_quote','fact_ids'])
 return obj({'repairs':{'type':'array','items':r,'minItems':1,'maxItems':3}},['repairs'])
def sources(q): return [{'id':s['id'],'citation':s['citation'],'locator':s['locator'],'text':read(s)} for s in q['map_sources']]
def qblock(q): return old.prior.prior.question_block(q)+'\n\nSOURCE RECORDS\n'+json.dumps(sources(q),ensure_ascii=False)
def call(f,key,prompt,user,schema,path,validator=None):
 client=old.prior.prior.build_client(f['candidate'],f['timeout_seconds']); errors=[]
 for attempt in range(1,f['maximum_attempts']+1):
  try:
   v,m=old.prior.prior.call(client,[{'role':'system','content':prompt},{'role':'user','content':user}],schema,path/f'attempt-{attempt}',{})
   if validator:
    ok,why=validator(v)
    if not ok: raise ValueError(why)
   return v,{'attempt':attempt,'metrics':m,'artifact_dir':str((path/f'attempt-{attempt}').relative_to(ROOT)),'prior_errors':errors}
  except Exception as e:
   err=f'{type(e).__name__}: {e}'; errors.append(err); append({'cell_key':f'{key}:attempt:{attempt}','status':'error','error':err})
   if attempt==f['maximum_attempts'] or not (isinstance(e,ValueError) or old.prior.prior.retryable(e)): raise
   time.sleep(2**attempt)
 raise RuntimeError
def transcript(c): return '\n\n'.join(f'PRIOR DEBATE RECORD {i}\n{read(r)}' for i,r in enumerate(c['prior_transcript'],1))
def build_final(dec,current,alternative):
 base=current if dec['selected_base']=='current' else alternative
 if dec['disposition'] in ('both_supportable','neither_passes'):
  flag=' '.join(dec['counsel_flag'].split())
  if not flag or len(flag.split())>100: raise ValueError('counsel flag must be 1-100 words')
  return base.rstrip()+'\n\nCounsel flag: '+flag
 return base
def repair_locked(f,key,q,common,decision,path,calls):
 locked=deepcopy(decision); invalid=[x['issue_id'] for x in decision['issue_ledger'] if not old.evidence_valid(x,q)]; merged=[]
 if invalid:
  user=common+'\n\nLOCKED DECISION\n'+json.dumps(locked,ensure_ascii=False)+'\n\nINVALID IDS\n'+json.dumps(invalid)
  v,m=call(f,key+':repair',read(f['prompts']['repair']),user,repair_schema(),path/'evidence-repair'); calls.append({'stage':'evidence_repair',**m})
  for x in v['repairs']:
   if x['issue_id'] in invalid and old.evidence_valid(x,q):
    for y in decision['issue_ledger']:
     if y['issue_id']==x['issue_id']:
      before={z:y[z] for z in ('source_id','exact_quote','fact_ids')}
      for z in ('source_id','exact_quote','fact_ids'): y[z]=x[z]
      merged.append({'issue_id':x['issue_id'],'before':before,'after':x})
 if any(decision[k]!=locked[k] for k in ('disposition','selected_base','current_material_errors','alternative_material_errors','counsel_flag','reasoning')): raise RuntimeError('repair changed decision')
 decision['remaining_invalid_evidence_issue_ids']=[x['issue_id'] for x in decision['issue_ledger'] if not old.evidence_valid(x,q)]
 return merged
def raw_answers(f):
 qids=sorted({c['question_id'] for c in f['cells'].values()})
 def one(qid):
  key=f'raw:{qid}'
  if key in done(): return
  q=f['questions'][qid]; v,m=call(f,key,read(f['prompts']['raw']),qblock(q),answer_schema(),HERE/'run-v1/raw'/qid)
  a=v['answer'].strip();
  if not a: raise RuntimeError('empty raw')
  p=HERE/'run-v1/raw'/qid/'sol-raw.md'; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(a)
  append({'cell_key':key,'status':'complete','question_id':qid,'calls':[{'stage':'raw',**m}],'sha256':sha256(a.encode()).hexdigest()})
 with ThreadPoolExecutor(max_workers=3) as pool:
  for x in as_completed([pool.submit(one,q) for q in qids]): x.result()
def run_cell(f,key,c):
 if key in done(): return
 q=f['questions'][c['question_id']]; base=HERE/'run-v1'/key; base.mkdir(parents=True,exist_ok=True); calls=[]; repairs=[]
 raw=(HERE/'run-v1/raw'/c['question_id']/'sol-raw.md').read_text(); objection=json.loads(read(c['objection']))['objection']
 common=qblock(q)+'\n\nFROZEN OBJECTION\n'+json.dumps(objection,ensure_ascii=False)
 v,m=call(f,key+':direct',read(f['prompts']['direct']),common+'\n\nSOL RAW DRAFT\n'+raw,answer_schema(),base/'01-sol-direct'); calls.append({'stage':'sol_direct',**m}); direct=v['answer'].strip(); (base/'sol-raw.md').write_text(raw); (base/'sol-direct.md').write_text(direct)
 prior_current=read(c['answers']['shared_start']); prior_alt=read(c['answers']['direct_revision']); old_common=qblock(q)+'\n\nCURRENT COMPLETE ANSWER\n'+prior_current+'\n\nALTERNATIVE COMPLETE ANSWER\n'+prior_alt+'\n\nPRIOR DEBATE WITHOUT FINAL DECISION\n'+transcript(c)
 d1,m=call(f,key+':final-only',read(f['prompts']['final']),old_common,final_schema(f),base/'02-final-only'); calls.append({'stage':'final_only',**m}); repairs+=repair_locked(f,key+':final-only',q,old_common,d1,base/'02-final-only',calls); final_only=build_final(d1,prior_current,prior_alt); (base/'sol-final-classifier.md').write_text(final_only); (base/'final-only-decision.json').write_text(json.dumps(d1,indent=2,sort_keys=True)+'\n')
 neutral_common=qblock(q)+'\n\nCURRENT COMPLETE ANSWER\n'+raw+'\n\nALTERNATIVE COMPLETE ANSWER\n'+direct
 issues,m=call(f,key+':issues',read(f['prompts']['issue']),neutral_common,issue_schema(),base/'03-neutral/01-issues',lambda x:(len({i['issue_id'] for i in x['issues']})==len(x['issues']) and all(i['statement'].startswith('Whether ') for i in x['issues']),'issues must be unique neutral Whether statements')); calls.append({'stage':'issue_selector',**m}); ids=[i['issue_id'] for i in issues['issues']]
 exam='\n'.join(f"{i['issue_id']}: {i['statement']} Identify the controlling authority and facts; classify the assigned answer as supported, unsupported, or unresolved; state the strongest contrary reading and any whole-answer material error." for i in issues['issues'])
 def adv(side):
  u=neutral_common+'\n\nNEUTRAL EXAMINATION GIVEN IDENTICALLY TO BOTH SIDES\n'+exam+f'\n\nASSIGNED SIDE\n{side}'
  return call(f,key+':r1:'+side,read(f['prompts']['advocate']),u,advocate_schema(),base/f'03-neutral/02-r1-{side}',lambda x:(x['side']==side and [r['issue_id'] for r in x['responses']]==ids,'side or IDs mismatch'))
 with ThreadPoolExecutor(max_workers=2) as pool:
  fs={s:pool.submit(adv,s) for s in ('current','alternative')}; rr={s:x.result() for s,x in fs.items()}
 r1c,mc=rr['current']; r1a,ma=rr['alternative']; calls += [{'stage':'r1_current',**mc},{'stage':'r1_alternative',**ma}]
 tr1=neutral_common+'\n\nISSUES\n'+json.dumps(issues,ensure_ascii=False)+'\n\nCURRENT R1\n'+json.dumps(r1c,ensure_ascii=False)+'\n\nALTERNATIVE R1\n'+json.dumps(r1a,ensure_ascii=False)
 focus,m=call(f,key+':focus',read(f['prompts']['focus']),tr1,focus_schema(),base/'03-neutral/03-focus',lambda x:(set(x['focus_issue_ids'])<=set(ids),'unknown focus ID')); calls.append({'stage':'focus_selector',**m})
 selected=[i for i in issues['issues'] if i['issue_id'] in focus['focus_issue_ids']]
 fixed='For each selected issue, compare both round-one applications to exact authority and fixed facts; identify the strongest supported and unsupported point in each; correct the assigned side only when authority requires it; state remaining whole-answer errors.\n'+'\n'.join(f"{i['issue_id']}: {i['statement']}" for i in selected)
 def reb(side):
  u=tr1+'\n\nFOCUS IDS\n'+json.dumps(focus,ensure_ascii=False)+'\n\nIDENTICAL REBUTTAL INSTRUCTION\n'+fixed+f'\n\nASSIGNED SIDE\n{side}'
  return call(f,key+':r2:'+side,read(f['prompts']['rebuttal']),u,rebuttal_schema(),base/f'03-neutral/04-r2-{side}',lambda x:(x['side']==side,'wrong side'))
 with ThreadPoolExecutor(max_workers=2) as pool:
  fs={s:pool.submit(reb,s) for s in ('current','alternative')}; rr2={s:x.result() for s,x in fs.items()}
 r2c,m2c=rr2['current']; r2a,m2a=rr2['alternative']; calls += [{'stage':'r2_current',**m2c},{'stage':'r2_alternative',**m2a}]
 full=tr1+'\n\nFOCUS\n'+json.dumps(focus,ensure_ascii=False)+'\n\nIDENTICAL REBUTTAL INSTRUCTION\n'+fixed+'\n\nCURRENT R2\n'+json.dumps(r2c,ensure_ascii=False)+'\n\nALTERNATIVE R2\n'+json.dumps(r2a,ensure_ascii=False)
 d2,m=call(f,key+':neutral-final',read(f['prompts']['final']),full,final_schema(f),base/'03-neutral/05-final'); calls.append({'stage':'neutral_final',**m}); repairs+=repair_locked(f,key+':neutral-final',q,full,d2,base/'03-neutral/05-final',calls); neutral=build_final(d2,raw,direct); (base/'sol-neutral-cross.md').write_text(neutral); (base/'neutral-decision.json').write_text(json.dumps(d2,indent=2,sort_keys=True)+'\n')
 append({'cell_key':key,'status':'complete','lane':c['lane'],'question_id':c['question_id'],'calls':calls,'field_repairs':repairs,'final_only':d1,'neutral':d2,'neutrality':{'issue_statements':all(i['statement'].startswith('Whether ') for i in issues['issues']),'same_round1_question':True,'same_round2_instruction':True}})
 print('CELL_DONE '+json.dumps({'cell':key,'direct_words':len(direct.split()),'final_only':d1['disposition'],'neutral':d2['disposition'],'repairs':len(repairs)}),flush=True)
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('phase',choices=['preflight','run']); a=ap.parse_args(); old.prior.prior.load_playmaker_provider_env(); f=load()
 assert len(f['cells'])==4 and f['candidate']['model']=='gpt-5.6-sol' and f['candidate']['effort']=='low'
 if a.phase=='preflight': print('PREFLIGHT_OK 4 disputed cells; 10 arms; 39 base Sol Light calls; up to 8 repairs; 4 judges; no model calls'); return
 raw_answers(f)
 with ThreadPoolExecutor(max_workers=4) as pool:
  for x in as_completed([pool.submit(run_cell,f,k,c) for k,c in f['cells'].items()]): x.result()
if __name__=='__main__': main()
