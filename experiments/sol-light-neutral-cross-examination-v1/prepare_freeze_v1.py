#!/usr/bin/env python3
from __future__ import annotations
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
PRIOR=ROOT/'experiments/judge-directed-cross-examination-terra-luna-v1'

def digest(p): return sha256(p.read_bytes()).hexdigest()
def rec(p): return {'path':str(p.relative_to(ROOT)),'sha256':digest(p)}

def main():
    pf=json.loads((PRIOR/'freeze-manifest-v1.json').read_text())
    pa=json.loads((PRIOR/'candidate-freeze-v1.json').read_text())
    cells=[('terra_medium','FC18-N2'),('luna_medium','FC18-N2'),('luna_medium','FC-18'),('luna_medium','W1CCOUNTEROFFER-N4')]
    accepted={
      'terra_medium:FC18-N2':{'r1c':2,'follow':1},
      'luna_medium:FC18-N2':{'r1c':1,'follow':1},
      'luna_medium:FC-18':{'r1c':1,'follow':3},
      'luna_medium:W1CCOUNTEROFFER-N4':{'r1c':1,'follow':1},
    }
    cell_records={}
    for lane,qid in cells:
        key=f'{lane}:{qid}'; b=PRIOR/'run-v1'/lane/qid; a=accepted[key]
        transcript=[
          b/'01-judge-initial/attempt-1/raw-output.txt',
          b/f'02-round1-current/attempt-{a["r1c"]}/raw-output.txt',
          b/'02-round1-alternative/attempt-1/raw-output.txt',
          b/f'03-judge-followup/attempt-{a["follow"]}/raw-output.txt',
          b/'04-round2-current/attempt-1/raw-output.txt',
          b/'04-round2-alternative/attempt-1/raw-output.txt',
        ]
        cell_records[key]={
          'lane':lane,'question_id':qid,'answers':pa['answers'][lane][qid],
          'objection':pf['lanes'][lane]['objections'][qid],
          'prior_transcript':[rec(p) for p in transcript],
        }
    prompt_files={
      'raw':'raw-answer-prompt-v1.md','direct':'direct-revision-prompt-v1.md',
      'issue':'issue-selector-prompt-v1.md','advocate':'neutral-advocate-prompt-v1.md',
      'focus':'focus-selector-prompt-v1.md','rebuttal':'neutral-rebuttal-prompt-v1.md',
      'final':'final-classifier-prompt-v1.md','repair':'evidence-repair-prompt-v1.md',
    }
    prompts={k:rec(HERE/v) for k,v in prompt_files.items()}; prompts['sol_judge']=pf['prompts']['sol_judge']
    arms=['shared_start','old_fork','direct_revision','gated_revision','one_shot_comparative','prior_cross_examination','sol_raw','sol_direct','sol_final_classifier','sol_neutral_cross']
    labels={}
    for idx,(lane,qid) in enumerate(cells):
        rotated=arms[(idx*3)%len(arms):]+arms[:(idx*3)%len(arms)]
        labels[f'{lane}:{qid}']={f'Candidate {chr(65+i)}':arm for i,arm in enumerate(rotated)}
    artifacts={}
    for name in ['origin-v1.md','test-protocol-v1.md','source-coverage-v1.md',*prompt_files.values(),'prepare_freeze_v1.py','run_candidates_v1.py','freeze_candidates_v1.py','run_judges_v1.py','analyze_v1.py']:
        artifacts[str((HERE/name).relative_to(ROOT))]=digest(HERE/name)
    artifacts[prompts['sol_judge']['path']]=prompts['sol_judge']['sha256']
    for q in pf['questions'].values():
        for k in ('packet','evaluator_authority'):
            artifacts[q[k]['path']]=q[k]['sha256']
        if 'reference' in q: artifacts[q['reference']['path']]=q['reference']['sha256']
        for s in q['map_sources']: artifacts[s['path']]=s['sha256']
    for c in cell_records.values():
        artifacts[c['objection']['path']]=c['objection']['sha256']
        for a in c['answers'].values(): artifacts[a['path']]=a['sha256']
        for t in c['prior_transcript']: artifacts[t['path']]=t['sha256']
    freeze={'schema_version':1,'experiment_id':HERE.name,'status':'frozen','cells':cell_records,'questions':pf['questions'],
      'candidate':{'provider':'chatgpt','model':'gpt-5.6-sol','effort':'low'},'judge':pf['judge'],'weights':pf['weights'],
      'prompts':prompts,'arms':arms,'blind_label_maps':labels,'maximum_attempts':3,'maximum_field_repairs':1,'timeout_seconds':1200,
      'dispositions':['current_wins','alternative_wins','both_supportable','neither_passes'],
      'expected_calls':{'raw':3,'direct':4,'final_only':4,'neutral_loop':28,'candidate_base':39,'repairs_max':8,'judges':4},
      'frozen_artifacts':artifacts,'candidate_exclusions':['required items','critical guards','reference answers','prior scores','prior judgments','prior final classifications']}
    (HERE/'freeze-manifest-v1.json').write_text(json.dumps(freeze,indent=2,sort_keys=True)+'\n')
    print('FROZEN 4 cells; 10 arms; 39 base candidate calls; 4 judges')
if __name__=='__main__': main()
