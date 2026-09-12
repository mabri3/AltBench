#!/usr/bin/env python3
from __future__ import annotations
import argparse, importlib.util, json, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
cs=importlib.util.spec_from_file_location('cand',HERE/'run_candidates_v1.py'); cand=importlib.util.module_from_spec(cs); assert cs.loader; cs.loader.exec_module(cand)
J=ROOT/'experiments/iterative-jit-full-loop-model-effort-v1/run_judges_v1.py'; js=importlib.util.spec_from_file_location('pj',J); pj=importlib.util.module_from_spec(js); assert js.loader; js.loader.exec_module(pj)
MANIFEST=HERE/'judge-manifest-sol-v1.jsonl'; LOCK=threading.Lock()
def dig(p): return sha256(p.read_bytes()).hexdigest()
def read(r):
 p=ROOT/r['path'];
 if dig(p)!=r['sha256']: raise RuntimeError('answer hash')
 return p.read_text()
def done():
 if not MANIFEST.exists(): return set()
 return {r['cell_key'] for r in map(json.loads,MANIFEST.read_text().splitlines()) if r.get('status')=='complete'}
def schema(q,w,labels): return {'type':'object','properties':{'candidates':{'type':'object','properties':{x:pj.score_schema(q,w) for x in labels},'required':labels,'additionalProperties':False},'ranking':{'type':'array','items':{'type':'string','enum':labels},'minItems':10,'maxItems':10},'comparison':{'type':'string'}},'required':['candidates','ranking','comparison'],'additionalProperties':False}
def sig(p): return ({k:v['score'] for k,v in p['dimensions'].items()},[(x['id'],x['status']) for x in p['required_items']],[(x['id'],x['status']) for x in p['critical_guards']])
def one(f,fr,key):
 if key in done(): return
 c=f['cells'][key]; q=f['questions'][c['question_id']]; lm=f['blind_label_maps'][key]; labels=list(lm)
 shown='\n\n'.join(l+'\n'+read(fr['answers'][key][arm]) for l,arm in lm.items())
 prompt=cand.read(f['prompts']['sol_judge']).rstrip()+'\n\nScore all ten candidates independently before ranking. Identities are hidden. Do not infer process or model. Identical text must receive identical scores and item and guard states. Return every required item and guard once in frozen order.\n\n'+cand.old.prior.prior.question_block(q)+'\n\nSUPPLIED OFFICIAL AUTHORITY\n'+cand.read(q['evaluator_authority'])+'\n\n'+pj.private_material(q)+'\n\nCANDIDATES\n'+shown
 client=cand.old.prior.prior.build_client(f['judge'],f['timeout_seconds'])
 for a in range(1,f['maximum_attempts']+1):
  try: v,m=cand.old.prior.prior.call(client,[{'role':'user','content':prompt}],schema(q,f['weights'],labels),HERE/'run-v1/judge'/key/f'attempt-{a}',{}); break
  except Exception as e:
   if a==f['maximum_attempts'] or not cand.old.prior.prior.retryable(e): raise
   time.sleep(2**a)
 profiles={}; hs={}
 for label,arm in lm.items():
  p=v['candidates'][label]
  if [x['id'] for x in p['required_items']]!=q['required_item_ids'] or [x['id'] for x in p['critical_guards']]!=q['critical_guard_ids']: raise RuntimeError('item order')
  p['aggregate']=round(sum(p['dimensions'][n]['score']*w for n,w in f['weights'].items()),3); h=fr['answers'][key][arm]['sha256']; s=sig(p)
  if h in hs and hs[h]!=s: raise RuntimeError('identical answer scored differently')
  hs[h]=s; profiles[arm]=p
 row={'cell_key':key,'status':'complete','lane':c['lane'],'question_id':c['question_id'],'profiles':profiles,'ranking':[lm[x] for x in v['ranking']],'comparison':v['comparison'],'label_map':lm,'metrics':m}
 with LOCK:
  with MANIFEST.open('a') as h: h.write(json.dumps(row,sort_keys=True,ensure_ascii=False)+'\n')
 print('JUDGE_DONE '+json.dumps({'cell':key,'scores':{a:p['aggregate'] for a,p in profiles.items()}}),flush=True)
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('phase',choices=['preflight','run']); a=ap.parse_args(); cand.old.prior.prior.load_playmaker_provider_env(); f=cand.load(); fr=json.loads((HERE/'candidate-freeze-v1.json').read_text())
 if fr['status']!='frozen_before_judging' or dig(HERE/'candidate-manifest-v1.jsonl')!=fr['candidate_manifest_sha256']: raise RuntimeError('candidate freeze')
 assert sum(len(x) for x in fr['answers'].values())==40
 if a.phase=='preflight': print('PREFLIGHT_OK 4 cells; 40 frozen answers; 4 blind ten-way judges; no model calls'); return
 with ThreadPoolExecutor(max_workers=4) as pool:
  for x in as_completed([pool.submit(one,f,fr,k) for k in f['cells']]): x.result()
if __name__=='__main__': main()
