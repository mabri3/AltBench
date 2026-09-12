#!/usr/bin/env python3
from __future__ import annotations
from hashlib import sha256
import json
from pathlib import Path
from random import Random

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
PRIOR=ROOT/"experiments/iterative-jit-full-loop-model-effort-v1"

def digest(p:Path)->str:return sha256(p.read_bytes()).hexdigest()
def rec(path:str)->dict[str,str]:return {"path":path,"sha256":digest(ROOT/path)}

def main()->None:
 old=json.loads((PRIOR/"freeze-manifest-v1.json").read_text())
 state_paths={
  "W1CCOUNTEROFFER-N4":"experiments/iterative-jit-full-loop-model-effort-v1/run-w1-source-id-repair-v2/candidate/W1CCOUNTEROFFER-N4/terra-medium/full-loop/iteration-1/attempt-1/state.json",
  "FC18-N2":"experiments/iterative-jit-full-loop-model-effort-v1/run-v1/candidate/FC18-N2/terra-medium/full-loop/iteration-1/attempt-1/state.json",
  "CX-17":"experiments/iterative-jit-full-loop-model-effort-v1/run-v1/candidate/CX-17/terra-medium/full-loop/iteration-1/attempt-1/state.json",
  "FC-18":"experiments/iterative-jit-full-loop-model-effort-v1/run-v1/candidate/FC-18/terra-medium/full-loop/iteration-1/attempt-1/state.json"}
 questions={}
 for qid,q in old["questions"].items():
  q=dict(q); q["shared_state"]=rec(state_paths[qid])
  if qid=="W1CCOUNTEROFFER-N4":
   q["map_sources"]=[{"id":"W1CCOUNTEROFFER-N4","law_family":"Regulation B / FCRA / Regulation V","authority_type":"frozen official authority packet","citation":"Frozen W1 counteroffer packet","locator":"complete packet",**q["packet"]}]
  questions[qid]=q
 prompts={name:rec(str((HERE/name).relative_to(ROOT))) for name in ("critic-prompt-v1.md","advocate-prompt-v1.md","adjudicator-prompt-v1.md","revision-prompt-v1.md")}
 prompts["judge"]=old["prompts"]["judge"]
 labels={}
 for i,qid in enumerate(questions):
  cells=["shared_start","direct_control","gated_treatment"]; Random(91000+i).shuffle(cells)
  labels[qid]={f"Candidate {chr(65+j)}":cell for j,cell in enumerate(cells)}
 artifacts={}
 for p in ("origin-v1.md","test-protocol-v1.md","source-coverage-v1.md"):
  artifacts[str((HERE/p).relative_to(ROOT))]=digest(HERE/p)
 for x in prompts.values():artifacts[x["path"]]=x["sha256"]
 for q in questions.values():
  for key in ("packet","evaluator_authority","reference","shared_state"):
   if key in q:artifacts[q[key]["path"]]=q[key]["sha256"]
  for s in q["map_sources"]:artifacts[s["path"]]=s["sha256"]
 freeze={"schema_version":1,"experiment_id":HERE.name,"status":"frozen","questions":questions,
  "candidate":{"provider":"chatgpt","model":"gpt-5.6-terra","effort":"medium"},
  "judge":{"provider":"chatgpt","model":"gpt-5.6-sol","effort":"medium"},"prompts":prompts,
  "weights":old["weights"],"blind_label_maps":labels,"maximum_attempts":3,"timeout_seconds":1200,
  "input_limit_characters":900000,"expected_calls":{"critics":4,"direct_revisions_max":4,"advocates_max":8,"adjudicators_max":4,"gated_revisions_max":4,"candidate_max":24,"judges":4},
  "frozen_artifacts":artifacts,"candidate_exclusions":["required item IDs","critical guard IDs","reference answers","prior scores","prior judgments"]}
 (HERE/"freeze-manifest-v1.json").write_text(json.dumps(freeze,indent=2,ensure_ascii=False,sort_keys=True)+"\n")

if __name__=="__main__":main()
