#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
PRIOR=ROOT/'experiments/sol-light-neutral-cross-examination-v1'
def dig(p): return sha256(p.read_bytes()).hexdigest()
def rec(p): return {'path':str(p.relative_to(ROOT)),'sha256':dig(p)}
def main():
 f=json.loads((PRIOR/'freeze-manifest-v1.json').read_text()); a=json.loads((PRIOR/'candidate-freeze-v1.json').read_text())
 cells={}; keys=['terra_medium:FC18-N2','luna_medium:FC18-N2','luna_medium:FC-18','luna_medium:W1CCOUNTEROFFER-N4']
 for key in keys:
  c=f['cells'][key]; cells[key]={'lane':c['lane'],'question_id':c['question_id'],'objection':c['objection'],'answers':{'raw':a['answers'][key]['sol_raw'],'direct':a['answers'][key]['sol_direct']}}
 models={'deepseek':{'provider':'deepseek','model':'deepseek-v4-flash','effort':'max'},'kimi':{'provider':'neuralwatt','model':'kimi-k3','effort':'default'}}
 maps={}
 for pi,pid in enumerate(models):
  maps[pid]={}
  for i,key in enumerate(keys):
   raw_a=(i+pi)%2==0; maps[pid][key]={'Answer A':'raw' if raw_a else 'direct','Answer B':'direct' if raw_a else 'raw'}
 own=['origin-v1.md','test-protocol-v1.md','source-coverage-v1.md','adjudicator-prompt-v1.md','provider-probe-prompt-v1.md','prepare_freeze_v1.py','run_adjudicators_v1.py','freeze_selections_v1.py','analyze_v1.py']
 arts={str((HERE/x).relative_to(ROOT)):dig(HERE/x) for x in own}
 for p in [PRIOR/'freeze-manifest-v1.json',PRIOR/'candidate-freeze-v1.json',PRIOR/'judge-manifest-sol-v1.jsonl',PRIOR/'manual-review-v1.md']: arts[str(p.relative_to(ROOT))]=dig(p)
 for q in f['questions'].values():
  for s in q['map_sources']: arts[s['path']]=s['sha256']
 for c in cells.values():
  arts[c['objection']['path']]=c['objection']['sha256']
  for x in c['answers'].values(): arts[x['path']]=x['sha256']
 out={'schema_version':1,'experiment_id':HERE.name,'status':'frozen','cells':cells,'questions':f['questions'],'adjudicators':models,'answer_label_maps':maps,'weights':f['weights'],'sol_judge':f['judge'],'prior_judge_manifest':rec(PRIOR/'judge-manifest-sol-v1.jsonl'),'prompts':{'adjudicator':rec(HERE/'adjudicator-prompt-v1.md'),'probe':rec(HERE/'provider-probe-prompt-v1.md')},'maximum_attempts':3,'timeout_seconds':1200,'expected_calls':{'provider_probes':2,'legal_base':8,'new_sol_judges':0},'frozen_artifacts':arts,'candidate_exclusions':['prior debate','model identities','other adjudicator output','required items','critical guards','reference answers','prior scores','prior judgments']}
 (HERE/'freeze-manifest-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n'); print('FROZEN 4 cells; 2 adjudicators; 2 probes; 8 legal calls; 0 new Sol calls')
if __name__=='__main__': main()
