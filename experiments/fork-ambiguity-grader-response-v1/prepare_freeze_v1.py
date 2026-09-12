#!/usr/bin/env python3
from __future__ import annotations
from hashlib import sha256
import json
from pathlib import Path
from random import Random

ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
PRIOR=ROOT/"experiments/terra-evidence-first-disputed-branch-gate-v1"
def digest(p):return sha256(p.read_bytes()).hexdigest()
def rec(path):return {"path":str(path.relative_to(ROOT)),"sha256":digest(path)}
def rows(path):
 out={}
 for line in path.read_text().splitlines():
  if line.strip():x=json.loads(line);out[x["cell_key"]]=x
 return out
def main():
 old=json.loads((PRIOR/"freeze-manifest-v1.json").read_text());manifest=rows(PRIOR/"candidate-manifest-v1.jsonl")
 qout={};labels={}
 for i,(qid,q) in enumerate(old["questions"].items()):
  src=PRIOR/"run-v1"/qid;dest=HERE/"frozen-answers"/qid;dest.mkdir(parents=True,exist_ok=True)
  shared=(src/"shared-start.md").read_text();direct=(src/"direct-final.md").read_text();gated=(src/"gated-final.md").read_text();fork=shared
  if qid=="FC18-N2":
   fork=shared.rstrip()+"\n\n## Disputed branch for counsel review\n\nThe automated review raised a material interpretive fork. It has not changed the recommendation above.\n\n- **Current reading:** Section 1681m(f)(2) states that “The prohibitions of this subsection shall apply to all persons collecting” the notified debt after notice. Under this reading, the repurchase exception permits the required transfer only; it does not permit later direct collection.\n- **Alternative reading raised by the critic:** Section 1681m(f)(1) says, “No person shall sell, transfer for consideration, or place for collection” the notified debt. The critic argues that this list does not separately name first-party direct collection and that (f)(2) only extends the listed acts.\n- **Why this remains open in the automated process:** The two readings disagree about how (f)(2) applies the subsection’s prohibitions after the permitted repurchase. The same-model review did not supply an independent basis to resolve that interpretation.\n\n**Interim product direction:** Complete only the required repurchase. Keep all collection activity suppressed and do not begin direct collection unless counsel expressly resolves the branch. Continue the refurnishing controls stated above.\n"
  values={"shared_start":shared,"fork_display":fork,"direct_revision":direct,"gated_revision":gated}
  records={}
  for arm,text in values.items():
   p=dest/f"{arm}.md";p.write_text(text);records[arm]=rec(p)
  qout[qid]={**q,"answers":records,"prior_objection_admitted":manifest[f"{qid}:complete"]["objection_admitted"]}
  cells=list(values);Random(55220+i).shuffle(cells);labels[qid]={f"Candidate {chr(65+j)}":cell for j,cell in enumerate(cells)}
 artifacts={}
 for p in ("origin-v1.md","test-protocol-v1.md","source-coverage-v1.md"):
  artifacts[str((HERE/p).relative_to(ROOT))]=digest(HERE/p)
 for q in qout.values():
  for x in q["answers"].values():artifacts[x["path"]]=x["sha256"]
  for key in ("packet","evaluator_authority","reference"):
   if key in q:artifacts[q[key]["path"]]=q[key]["sha256"]
 freeze={"schema_version":1,"experiment_id":HERE.name,"status":"frozen","questions":qout,"judge":old["judge"],"judge_prompt":old["prompts"]["judge"],"weights":old["weights"],"blind_label_maps":labels,"expected_calls":{"candidate":0,"judge":4},"maximum_attempts":3,"timeout_seconds":1200,"frozen_artifacts":artifacts}
 (HERE/"freeze-manifest-v1.json").write_text(json.dumps(freeze,indent=2,ensure_ascii=False,sort_keys=True)+"\n")
if __name__=="__main__":main()
