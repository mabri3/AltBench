#!/usr/bin/env python3
import argparse,json,time
from hashlib import sha256
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client,load_playmaker_provider_env
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
SOURCE=ROOT/"experiments/source-adjudicated-pair-failures-partner-oracle-v1/resolved-inputs-v1.json"
ORACLES={"CAL-DENIAL":"experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md","CAL-COUNTEROFFER":"experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-COUNTEROFFER.md","CAL-RB02":"experiments/fcra-wave-1c-isolated-question-guide-v2/packets/RB-02.md","BRANCH-TERRA-FC18N2":"experiments/jit-v24-clean-new-questions-luna-v1/oracle-v3/FC-18/packet.md","BRANCH-LUNA-FC18":"experiments/jit-v24-clean-new-questions-luna-v1/oracle-v3/FC-18/packet.md","BRANCH-LUNA-W1":"experiments/w1c-neighbor-oracle-vall-v1/oracle-v1/W1CCOUNTEROFFER-N4/packet.md","W1C-ORIGINAL-DENIAL":"experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md"}
def digest(p): return sha256(Path(p).read_bytes()).hexdigest()
def freeze():
 s=json.loads(SOURCE.read_text()); r={"schema_version":1,"experiment_id":"source-adjudicated-pair-failures-rule-interaction-v1","source_sha256":digest(SOURCE),"cells":s["cells"],"oracles":{k:{"path":v,"sha256":digest(ROOT/v)} for k,v in ORACLES.items()},"defective_key_diagnostics":["CAL-COUNTEROFFER","BRANCH-LUNA-W1"]}; (HERE/"resolved-inputs-v1.json").write_text(json.dumps(r,indent=2)+"\n")
 fs=[HERE/n for n in ("selector-prompt-v1.md","selector-schema-v1.json","resolved-inputs-v1.json","origin-v1.md","test-protocol-v1.md","source-coverage-v1.md")]; m={"schema_version":1,"experiment_id":r["experiment_id"],"status":"frozen","created_on":"2026-09-01","selector":{"provider":"chatgpt","model":"gpt-5.6-luna","effort":"medium"},"expected_calls":{"selector":7,"judge":0},"frozen_artifacts":{str(p.relative_to(ROOT)):digest(p) for p in fs}}; (HERE/"freeze-manifest-v1.json").write_text(json.dumps(m,indent=2)+"\n")
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--phase",choices=("check","run"),default="run"); a=ap.parse_args(); freeze(); m=json.loads((HERE/"freeze-manifest-v1.json").read_text()); r=json.loads((HERE/"resolved-inputs-v1.json").read_text())
 for p,h in m["frozen_artifacts"].items():
  if digest(ROOT/p)!=h: raise RuntimeError(p)
 print(json.dumps({"status":"PASS","checks":{"seven_cells":len(r["cells"])==7,"seven_calls":m["expected_calls"]=={"selector":7,"judge":0}}},indent=2));
 if a.phase=="check": return
 load_playmaker_provider_env(); c=build_model_client(ModelChoice(**m["selector"])); schema=json.loads((HERE/"selector-schema-v1.json").read_text()); system=(HERE/"selector-prompt-v1.md").read_text().rstrip(); rows=[]
 for cid,cell in r["cells"].items():
  q=cell["question"]; facts="\n".join(f"- {x}" for x in q["facts"]); ans={label:(ROOT/cell["answers"][arm]["path"]).read_text() for label,arm in cell["labels"].items()}; auth=(ROOT/cell["authority"]["path"]).read_text(); op=ROOT/r["oracles"][cid]["path"]; user=f"QUESTION\n{q['question']}\n\nFIXED FACTS\n{facts}\n\nDECISION REQUESTED\n{q.get('decision_requested',q['question'])}\n\nSUPPLIED UNDERLYING LAW\n{auth.rstrip()}\n\nQUESTION-SPECIFIC ORACLE TEXT\n{op.read_text().rstrip()}\n\nCandidate A\n{ans['Candidate A'].rstrip()}\n\nCandidate B\n{ans['Candidate B'].rstrip()}\n"; msgs=[{"role":"system","content":system},{"role":"user","content":user}]; d=HERE/"run-v1/selector"/cid/"attempt-1"; d.mkdir(parents=True,exist_ok=False); (d/"messages.json").write_text(json.dumps(msgs,indent=2)+"\n"); t=time.monotonic(); out=c.call(msgs,schema=schema); val=json.loads(out.text or ""); arm=cell["labels"].get(val.get("selected_label"));
  if arm is None or not str(val.get("reasoning","")).strip(): raise RuntimeError(cid)
  row={"cell_id":cid,"selected_label":val["selected_label"],"selected_arm":arm,"target_match":arm=="target","reasoning":val["reasoning"].strip(),"latency_ms":round((time.monotonic()-t)*1000,3),"metrics":dict(out.metrics)}; (d/"selection.json").write_text(json.dumps(val,indent=2)+"\n"); rows.append(row); print("SELECTOR_DONE "+json.dumps(row))
 (HERE/"selector-results-v1.json").write_text(json.dumps(rows,indent=2)+"\n")
if __name__=="__main__": main()
