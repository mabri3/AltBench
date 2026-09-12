#!/usr/bin/env python3
from __future__ import annotations
import json, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
FAMILY=ROOT/'experiments/fc18-derived-neighbor-prompt-loop-v1'
PACKET=ROOT/'experiments/jit-v24-clean-new-questions-luna-v1/candidate/packets/FC-18.md'
MODEL=ModelChoice(provider='antigravity',model='gemini-3.7-flash-medium',effort='medium')
JUDGE=ModelChoice(provider='chatgpt',model='gpt-5.6-sol',effort='medium')
ANSWER_SCHEMA={'type':'object','properties':{'answer':{'type':'string','minLength':100}},'required':['answer'],'additionalProperties':False}
JUDGE_SCHEMA={'type':'object','properties':{'candidates':{'type':'object','properties':{'Candidate A':{'type':'object','properties':{'legal_accuracy':{'type':'number','minimum':0,'maximum':100},'coverage':{'type':'number','minimum':0,'maximum':100},'usefulness':{'type':'number','minimum':0,'maximum':100},'source_support':{'type':'number','minimum':0,'maximum':100},'communication':{'type':'number','minimum':0,'maximum':100},'items':{'type':'array'},'guards':{'type':'array'},'errors':{'type':'array'}},'required':['legal_accuracy','coverage','usefulness','source_support','communication','items','guards','errors'],'additionalProperties':False},'Candidate B':{'type':'object','properties':{'legal_accuracy':{'type':'number','minimum':0,'maximum':100},'coverage':{'type':'number','minimum':0,'maximum':100},'usefulness':{'type':'number','minimum':0,'maximum':100},'source_support':{'type':'number','minimum':0,'maximum':100},'communication':{'type':'number','minimum':0,'maximum':100},'items':{'type':'array'},'guards':{'type':'array'},'errors':{'type':'array'}},'required':['legal_accuracy','coverage','usefulness','source_support','communication','items','guards','errors'],'additionalProperties':False}},'required':['Candidate A','Candidate B'],'additionalProperties':False}},'required':['candidates'],'additionalProperties':False}

def call(choice,messages,schema):
    out=build_model_client(choice).call(messages,schema=schema)
    return json.loads(out.text)['answer'] if schema is ANSWER_SCHEMA else json.loads(out.text), dict(out.metrics), list(out.diagnostics)
def work(q):
    qid=q['id']; d=HERE/'run-v1'/qid; d.mkdir(parents=True,exist_ok=False); authority=PACKET.read_text()
    raw_prompt=(HERE/'prompts.md').read_text().split('# Partner review prompt')[0]
    base=f"QUESTION\n{q['question']}\n\nFIXED FACTS\n"+'\n'.join('- '+x for x in q['facts']+q['assumptions'])+f"\n\nDECISION REQUESTED\n{q['decision_requested']}\n\nOFFICIAL AUTHORITY\n{authority}"
    start=time.monotonic(); raw,rm,rd=call(MODEL,[{'role':'system','content':raw_prompt},{'role':'user','content':base}],ANSWER_SCHEMA)
    review_prompt=(HERE/'prompts.md').read_text().split('# Partner review prompt')[1]
    revised,vm,vd=call(MODEL,[{'role':'system','content':review_prompt},{'role':'user','content':base+'\n\nDRAFT TO REVIEW\n'+raw}],ANSWER_SCHEMA)
    record=json.loads((FAMILY/'private/reference-records'/f'{qid}.json').read_text())
    # Balance labels: reviewed answer is A for N3/N5, B for N4.
    labels={'Candidate A':revised,'Candidate B':raw} if qid in ('FC18-N3','FC18-N5') else {'Candidate A':raw,'Candidate B':revised}
    judge_prompt='You are a blinded legal evaluator. Score each candidate independently only from the question, official authority, private required items, and critical guards. Do not reward label, length, or style alone. Use 0-100 for each dimension. For each item give its id and status correct, partial, incorrect, or not_addressed. For each guard give its id and status passed or breached. List material errors.'
    judge_input=base+'\n\nPRIVATE REQUIRED ITEMS\n'+json.dumps(record['items'])+'\n\nPRIVATE GUARDS\n'+json.dumps(record['guards'])+'\n\nSOURCE-GROUNDED REFERENCE DRAFT\n'+record['reference_answer']+'\n\nCandidate A\n'+labels['Candidate A']+'\n\nCandidate B\n'+labels['Candidate B']
    judged,jm,jd=call(JUDGE,[{'role':'system','content':judge_prompt},{'role':'user','content':judge_input}],JUDGE_SCHEMA)
    (d/'raw.md').write_text(raw); (d/'reviewed.md').write_text(revised); (d/'judge.json').write_text(json.dumps(judged,indent=2));
    return {'id':qid,'label_map':{'raw':next(k for k,v in labels.items() if v==raw),'reviewed':next(k for k,v in labels.items() if v==revised)},'raw':raw,'reviewed':revised,'judge':judged,'latency_ms':round((time.monotonic()-start)*1000,3),'metrics':{'raw':rm,'review':vm,'judge':jm},'diagnostics':{'raw':rd,'review':vd,'judge':jd}}
def main():
    qs=[q for q in json.loads((FAMILY/'input/questions.json').read_text())['questions'] if q['id'] in {'FC18-N3','FC18-N4','FC18-N5'}]
    if (HERE/'results.json').exists(): raise RuntimeError('existing output')
    load_playmaker_provider_env(); rows=[]; errors=[]
    with ThreadPoolExecutor(max_workers=3) as p:
      fs={p.submit(work,q):q['id'] for q in qs}
      for f in as_completed(fs):
       try: rows.append(f.result())
       except Exception as e: errors.append({'id':fs[f],'error':repr(e)})
    rows.sort(key=lambda x:x['id']); (HERE/'results.json').write_text(json.dumps(rows,indent=2)); (HERE/'errors.json').write_text(json.dumps(errors,indent=2)); print(json.dumps({'complete':len(rows),'errors':errors},indent=2))
    if errors: raise SystemExit(1)
if __name__=='__main__': main()
