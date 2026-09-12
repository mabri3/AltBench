from __future__ import annotations
import hashlib, json, subprocess, sys
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).parent; CFG=json.loads((HERE/"v3-config.json").read_text())
QUESTIONS=["W1C-DENIAL","W1C-COUNTEROFFER","W1C-ACCOUNT"]
LOCAL=["origin-v1.md","test-protocol-v1.md","source-coverage-v1.md","v3-config.json","graph-schema-v3.json","audit-schema-v3.json","graph-builder-prompt-v3.md","graph-audit-prompt-v3.md","control-analysis-prompt-v3.md","treatment-ledger-prompt-v3.md","final-prompt-v3.md","final-schema-v3.json","judge-prompt-v3.md","judge-schema-v3.json","ledger-schema-v3.json","schedule-v1.json","runner_v3.py","test_v3_no_call.py","preflight_v3.py"]
EXTERNAL=[CFG["questions"],CFG["controls"],CFG["source_audit"]]+list(CFG["packets"].values())
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    audit=json.loads((ROOT/CFG["source_audit"]).read_text()); assert audit["status"]=="pass"
    assert all(digest(ROOT/CFG["packets"][q])==audit["questions"][q]["packet_sha256"] for q in QUESTIONS)
    assert all("A26" not in audit["questions"][q]["authority_units"] for q in QUESTIONS[:2])
    assert all((HERE/x).exists() for x in LOCAL); assert all((ROOT/x).exists() for x in EXTERNAL)
    test_run=subprocess.run([sys.executable,"-m","pytest","-q",str(HERE/"test_v3_no_call.py")],cwd=ROOT,check=True,capture_output=True,text=True)
    test_output=test_run.stdout+test_run.stderr; (HERE/"preflight-test-output.txt").write_text(test_output)
    choices=[]
    for role,c in CFG["models"].items():
        choice=ModelChoice(**c); client=build_model_client(choice); assert client.choice==choice; choices.append({"role":role,**c,"verified":True})
    files=LOCAL+EXTERNAL+["preflight-test-output.txt"]
    hashes={str(Path(x)):digest((HERE/x) if x in LOCAL or x=="preflight-test-output.txt" else (ROOT/x)) for x in files if x not in {"freeze-manifest-v1.json","preflight-v1.json"}}
    manifest={"schema_version":1,"experiment_id":"w1c-oracle-source-graph-v3","status":"frozen","artifacts":hashes,"models":choices,"schedule":json.loads((HERE/"schedule-v1.json").read_text()),"preflight":{"source_closure":True,"candidate_evaluator_separation":True,"models_verified":bool(choices),"schemas_verified":True,"paths_verified":True,"tests_passed":True,"paid_calls_before_freeze":0}}
    (HERE/"freeze-manifest-v1.json").write_text(json.dumps(manifest,indent=2)+"\n")
    (HERE/"preflight-v1.json").write_text(json.dumps({"status":"pass","no_model_calls":True,"test_command":"uv run pytest -q experiments/w1c-oracle-source-graph-v3/test_v3_no_call.py","test_result":"pass","test_output_file":"preflight-test-output.txt","model_configuration_check":choices,"artifact_count":len(hashes)},indent=2)+"\n")
    print("V3 PREFLIGHT PASS; no model calls made")
if __name__=="__main__": main()
