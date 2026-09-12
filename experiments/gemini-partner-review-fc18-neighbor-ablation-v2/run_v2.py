#!/usr/bin/env python3
from __future__ import annotations
import json, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]
V1=ROOT/'experiments/gemini-partner-review-fc18-neighbor-ablation-v1'; FAMILY=ROOT/'experiments/fc18-derived-neighbor-prompt-loop-v1'; PACKET=ROOT/'experiments/jit-v24-clean-new-questions-luna-v1/candidate/packets/FC-18.md'
G=ModelChoice(provider='antigravity',model='gemini-3.7-flash-medium',effort='medium'); S=ModelChoice(provider='chatgpt',model='gpt-5.6-sol',effort='medium')
ANSWER={'type':'object','properties':{'answer':{'type':'string','minLength':100}},'required':['answer'],'additionalProperties':False}
JUDGE={'type':'object','properties':{'candidates':{'type':'object','properties':{k:{'type':'object','properties':{'legal_accuracy':{'type':'number'},'coverage':{'type':'number'},'usefulness':{'type':'number'},'source_support':{'type':'number'},'communication':{'type':'number'},'items':{'type':'array'},'guards':{'type':'array'},'errors':{'type':'array'}},'required':['legal_accuracy','coverage','usefulness','source_support','communication','items','guards','errors'],'additionalProperties':False} for k in ['Candidate A','Candidate B']},'required':['Candidate A','Candidate B'],'additionalProperties':False}},'required':['candidates'],'additionalProperties':False}
def unwrap(value):
 for _ in range(3):
  if isinstance(value,dict) and set(value)=={'answer'}: value=value['answer']; continue
  if isinstance(value,str) and value.lstrip().startswith('{'):
   try: value=json.loads(value); continue
   except json.JSONDecodeError: pass
  break
 if not isinstance(value,str): raise RuntimeError(f'not answer text: {type(value)}')
 return value
def call(choice,msg,schema):
 r=build_model_client(choice).call(msg,schema=schema); return json.loads(r.text),dict(r.metrics)
def one(q,prior):
 d=HERE/'run-v2'/q['id']; d.mkdir(parents=True,exist_ok=False); authority=PACKET.read_text(); raw=unwrap(prior['raw'])
 base=f"QUESTION\n{q['question']}\n\nFIXED FACTS\n"+'\n'.join('- '+x for x in q['facts']+q['assumptions'])+f"\n\nDECISION REQUESTED\n{q['decision_requested']}\n\nOFFICIAL AUTHORITY\n{authority}"
 sys='You are a Partner at a law firm and you read and review statements for logical consistency and reject those that do not follow legal reasoning or misapply the law. Review the draft against the supplied authority. Map each relevant provision as trigger, covered actor, required or prohibited conduct, and exception. Apply provisions together. Test the draft’s strongest path and the fact or provision that defeats it. Remove unsupported claims and invented citations. Preserve correct material analysis. Return a corrected complete final answer, not a review narrative.'
 start=time.monotonic(); review_obj,rm=call(G,[{'role':'system','content':sys},{'role':'user','content':base+'\n\nDRAFT TO REVIEW\n'+raw}],ANSWER); reviewed=unwrap(review_obj)
 record=json.loads((FAMILY/'private/reference-records'/f"{q['id']}.json").read_text()); labels={'Candidate A':reviewed,'Candidate B':raw} if q['id'] in ('FC18-N3','FC18-N5') else {'Candidate A':raw,'Candidate B':reviewed}
 js='You are a blinded legal evaluator. Score each candidate independently only from the question, authority, required items, guards, and reference draft. Use 0-100 for each dimension. Each item must give id and status correct, partial, incorrect, or not_addressed. Each guard must give id and status passed or breached. List material errors.'
 ji=base+'\n\nPRIVATE REQUIRED ITEMS\n'+json.dumps(record['items'])+'\n\nPRIVATE GUARDS\n'+json.dumps(record['guards'])+'\n\nREFERENCE DRAFT\n'+record['reference_answer']+'\n\nCandidate A\n'+labels['Candidate A']+'\n\nCandidate B\n'+labels['Candidate B']
 judge,jm=call(S,[{'role':'system','content':js},{'role':'user','content':ji}],JUDGE)
 (d/'raw-clean.md').write_text(raw);(d/'reviewed-clean.md').write_text(reviewed);(d/'review-model-output.json').write_text(json.dumps(review_obj,indent=2));(d/'judge.json').write_text(json.dumps(judge,indent=2))
 return {'id':q['id'],'label_map':{'raw':next(k for k,v in labels.items() if v==raw),'reviewed':next(k for k,v in labels.items() if v==reviewed)},'judge':judge,'latency_ms':round((time.monotonic()-start)*1000,3),'metrics':{'review':rm,'judge':jm}}
def main():
 prior={x['id']:x for x in json.loads((V1/'results.json').read_text())}; qs=[q for q in json.loads((FAMILY/'input/questions.json').read_text())['questions'] if q['id'] in prior]
 load_playmaker_provider_env(); rows=[]; errors=[]
 with ThreadPoolExecutor(max_workers=3) as p:
  fs={p.submit(one,q,prior[q['id']]):q['id'] for q in qs}
  for f in as_completed(fs):
   try: rows.append(f.result())
   except Exception as e: errors.append({'id':fs[f],'error':repr(e)})
 rows.sort(key=lambda x:x['id']);(HERE/'results.json').write_text(json.dumps(rows,indent=2));(HERE/'errors.json').write_text(json.dumps(errors,indent=2));print(json.dumps({'complete':len(rows),'errors':errors},indent=2))
 if errors: raise SystemExit(1)
if __name__=='__main__': main()
