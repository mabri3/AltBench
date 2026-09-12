#!/usr/bin/env python3
import argparse, json, time
from hashlib import sha256
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
SOURCE=ROOT/"experiments/source-adjudicated-pair-failures-partner-oracle-v1/resolved-inputs-v1.json"
PRIOR=ROOT/"experiments/source-adjudicated-pair-failures-partner-oracle-v1/run-v1/selector/BRANCH-TERRA-FC18N2/attempt-1/messages.json"
def digest(p): return sha256(Path(p).read_bytes()).hexdigest()
def freeze():
    source=json.loads(SOURCE.read_text()); resolved={"schema_version":1,"experiment_id":"fc18-n2-partner-oracle-rule-interaction-v1","cell":source["cells"]["BRANCH-TERRA-FC18N2"],"source_sha256":digest(SOURCE),"prior_messages_sha256":digest(PRIOR),"oracle":source["oracles"]["BRANCH-TERRA-FC18N2"]}
    (HERE/"resolved-inputs-v1.json").write_text(json.dumps(resolved,indent=2)+"\n")
    files=[HERE/n for n in ("selector-prompt-v1.md","selector-schema-v1.json","resolved-inputs-v1.json","origin-v1.md","test-protocol-v1.md","source-coverage-v1.md")]
    manifest={"schema_version":1,"experiment_id":resolved["experiment_id"],"status":"frozen","created_on":"2026-09-01","selector":{"provider":"chatgpt","model":"gpt-5.6-luna","effort":"medium"},"expected_calls":{"selector":1,"judge":0},"contrast":"append general rule-interaction map and two-sided candidate diagnostic","frozen_artifacts":{str(p.relative_to(ROOT)):digest(p) for p in files}}
    (HERE/"freeze-manifest-v1.json").write_text(json.dumps(manifest,indent=2)+"\n")
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--phase",choices=("check","run"),default="run"); args=ap.parse_args(); freeze()
    manifest=json.loads((HERE/"freeze-manifest-v1.json").read_text()); resolved=json.loads((HERE/"resolved-inputs-v1.json").read_text()); prior=json.loads(PRIOR.read_text())
    for p,h in manifest["frozen_artifacts"].items():
        if digest(ROOT/p)!=h: raise RuntimeError(f"changed frozen artifact: {p}")
    messages=[{"role":"system","content":(HERE/"selector-prompt-v1.md").read_text().rstrip()},prior[1]]
    base=prior[0]["content"]; added=messages[0]["content"][len(base):]
    checks={"one_cell":resolved["cell"]["labels"]=={"Candidate B":"target","Candidate A":"wrong"},"prior_user_message_exact":messages[1]==prior[1],"base_prompt_exact":messages[0]["content"].startswith(base+"\n\n"),"diagnostic_present":"For each candidate, state the strongest statutory path" in added,"one_call_no_judge":manifest["expected_calls"]=={"selector":1,"judge":0}}
    if not all(checks.values()): raise RuntimeError(checks)
    print(json.dumps({"status":"PASS","checks":checks},indent=2))
    if args.phase=="check": return
    d=HERE/"run-v1/selector/FC18-N2/attempt-1"; d.mkdir(parents=True,exist_ok=False); (d/"messages.json").write_text(json.dumps(messages,indent=2)+"\n")
    load_playmaker_provider_env(); began=time.monotonic(); result=build_model_client(ModelChoice(**manifest["selector"])).call(messages,schema=json.loads((HERE/"selector-schema-v1.json").read_text())); value=json.loads(result.text or "")
    if value.get("selected_label") not in resolved["cell"]["labels"] or not str(value.get("reasoning","")).strip(): raise RuntimeError("invalid output")
    arm=resolved["cell"]["labels"][value["selected_label"]]; row={"selected_label":value["selected_label"],"selected_arm":arm,"target_match":arm=="target","reasoning":value["reasoning"].strip(),"latency_ms":round((time.monotonic()-began)*1000,3),"metrics":dict(result.metrics)}
    (d/"selection.json").write_text(json.dumps(value,indent=2)+"\n"); (HERE/"selector-result-v1.json").write_text(json.dumps(row,indent=2)+"\n"); print("SELECTOR_DONE "+json.dumps(row))
if __name__=="__main__": main()
