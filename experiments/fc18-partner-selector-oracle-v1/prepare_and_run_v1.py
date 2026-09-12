#!/usr/bin/env python3
import argparse, json, time
from hashlib import sha256
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
SOURCE=ROOT/"experiments/source-adjudicated-pair-failures-partner-selector-v1/resolved-inputs-v1.json"
ORACLE=ROOT/"experiments/jit-v24-clean-new-questions-luna-v1/oracle-v3/FC-18/packet.md"
def digest(p): return sha256(Path(p).read_bytes()).hexdigest()
def read(rec):
    p=ROOT/rec["path"]
    if digest(p)!=rec["sha256"]: raise RuntimeError(f"changed: {p}")
    return p.read_text(encoding="utf-8")
def freeze():
    src=json.loads(SOURCE.read_text())["cells"]["BRANCH-LUNA-FC18"]
    resolved={"schema_version":1,"experiment_id":"fc18-partner-selector-oracle-v1","cell":src,"oracle":{"path":str(ORACLE.relative_to(ROOT)),"sha256":digest(ORACLE)}}
    rp=HERE/"resolved-inputs-v1.json"; rp.write_text(json.dumps(resolved,indent=2)+"\n")
    files=[HERE/n for n in ("selector-prompt-v1.md","selector-schema-v1.json","resolved-inputs-v1.json")]
    manifest={"schema_version":1,"experiment_id":resolved["experiment_id"],"status":"frozen","created_on":"2026-09-01","selector":{"provider":"chatgpt","model":"gpt-5.6-luna","effort":"medium"},"expected_calls":{"selector":1,"judge":0},"contrast":"add exact question-specific oracle law packet","frozen_artifacts":{str(p.relative_to(ROOT)):digest(p) for p in files}}
    (HERE/"freeze-manifest-v1.json").write_text(json.dumps(manifest,indent=2)+"\n")
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--phase",choices=("check","run"),default="run"); args=ap.parse_args(); freeze()
    frozen=json.loads((HERE/"freeze-manifest-v1.json").read_text()); resolved=json.loads((HERE/"resolved-inputs-v1.json").read_text()); c=resolved["cell"]
    for p,h in frozen["frozen_artifacts"].items():
        if digest(ROOT/p)!=h: raise RuntimeError(f"changed: {p}")
    q=c["question"]; facts="\n".join(f"- {x}" for x in q["facts"]); labels={k:read(c["answers"][v]) for k,v in c["labels"].items()}
    user=f"QUESTION\n{q['question']}\n\nFIXED FACTS\n{facts}\n\nDECISION REQUESTED\n{q['decision_requested']}\n\nSUPPLIED UNDERLYING LAW\n{read(c['authority']).rstrip()}\n\nQUESTION-SPECIFIC ORACLE TEXT\n{ORACLE.read_text().rstrip()}\n\nCandidate A\n{labels['Candidate A'].rstrip()}\n\nCandidate B\n{labels['Candidate B'].rstrip()}\n"
    messages=[{"role":"system","content":(HERE/"selector-prompt-v1.md").read_text().rstrip()},{"role":"user","content":user}]
    print(json.dumps({"status":"PASS","checks":{"one_cell":True,"oracle_hash":digest(ORACLE)==resolved["oracle"]["sha256"],"labels_fixed":c["labels"]=={"Candidate A":"target","Candidate B":"wrong"}}},indent=2))
    if args.phase=="check": return
    load_playmaker_provider_env(); d=HERE/"run-v1/selector/FC-18/attempt-1"; d.mkdir(parents=True,exist_ok=False); (d/"messages.json").write_text(json.dumps(messages,indent=2)+"\n")
    began=time.monotonic(); result=build_model_client(ModelChoice(**frozen["selector"])).call(messages,schema=json.loads((HERE/"selector-schema-v1.json").read_text())); val=json.loads(result.text or "")
    if val.get("selected_label") not in c["labels"] or not str(val.get("reasoning","")).strip(): raise RuntimeError("invalid output")
    arm=c["labels"][val["selected_label"]]; row={"status":"selected","selected_label":val["selected_label"],"selected_arm":arm,"target_match":arm=="target","reasoning":val["reasoning"].strip(),"latency_ms":round((time.monotonic()-began)*1000,3),"metrics":dict(result.metrics)}
    (d/"selection.json").write_text(json.dumps(val,indent=2)+"\n"); (HERE/"selector-result-v1.json").write_text(json.dumps(row,indent=2)+"\n"); print("SELECTOR_DONE "+json.dumps(row))
if __name__=="__main__": main()
