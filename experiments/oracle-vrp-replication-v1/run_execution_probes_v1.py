"""Verify candidate models and both six-way judge schemas before freeze."""

import argparse, importlib.util, json, subprocess, tempfile, time
from hashlib import sha256
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT=Path(__file__).resolve().parent; OUT=ROOT/"preflight/execution-probes-v1"
MODELS={"luna":ModelChoice(provider="chatgpt",model="gpt-5.6-luna",effort="medium"),"gemini":ModelChoice(provider="antigravity",model="gemini-3.7-flash-medium",effort="medium")}
spec=importlib.util.spec_from_file_location("vrp_runner_probe",ROOT/"run_vrp_replication_v1.py"); runner=importlib.util.module_from_spec(spec); spec.loader.exec_module(runner)
SCHEMA={"type":"object","properties":{"answer":{"type":"string"}},"required":["answer"],"additionalProperties":False}

def add(v):
    OUT.mkdir(parents=True,exist_ok=True)
    with (OUT/"manifest.jsonl").open("a") as f:f.write(json.dumps(v,sort_keys=True)+"\n")

def candidate(lane):
    model=build_model_client(MODELS[lane]); messages=[{"role":"system","content":"Connectivity probe only."},{"role":"user","content":"Return probe-ok in answer."}]
    for attempt in range(1,4):
        d=OUT/lane/f"attempt-{attempt}"; d.mkdir(parents=True,exist_ok=False); began=time.monotonic()
        try:
            r=model.call(messages,schema=SCHEMA); raw=r.text or ""; (d/"raw-output.txt").write_text(raw); v=json.loads(raw); ans=v.get("answer")
            if isinstance(ans,str) and ans.startswith("{"): ans=json.loads(ans).get("answer")
            rec={"kind":"candidate_model_probe","lane":lane,"provider":MODELS[lane].provider,"model":MODELS[lane].model,"effort":"medium","attempt":attempt,"status":"pass" if ans=="probe-ok" else "invalid_output","metrics":dict(r.metrics),"diagnostics":list(r.diagnostics),"latency_ms":round((time.monotonic()-began)*1000,3)}
        except Exception as e: rec={"kind":"candidate_model_probe","lane":lane,"provider":MODELS[lane].provider,"model":MODELS[lane].model,"effort":"medium","attempt":attempt,"status":"error","error":f"{type(e).__name__}: {e}","latency_ms":round((time.monotonic()-began)*1000,3)}
        add(rec); print(json.dumps(rec),flush=True)
        if rec["status"]=="pass":return
        time.sleep(2**attempt)
    raise RuntimeError(f"{lane} probe failed")

def judge(effort):
    d=OUT/f"judge-{effort}"/"attempt-1"; d.mkdir(parents=True,exist_ok=False); schema=runner.judge_schema(); (d/"schema.json").write_text(json.dumps(schema,indent=2)); out=d/"output.json"
    prompt="Schema probe only. For Candidates A through F use score 50, rationale probe, issues 1 through 8 correct with explanation probe, no findings. Preference Candidate A. Rank A through F. Comparison probe."
    with tempfile.TemporaryDirectory(prefix="altbench-vrp-probe-") as td:
        cmd=["codex","exec","--model","gpt-5.6-sol","-c",f'model_reasoning_effort="{effort}"',"--ephemeral","--skip-git-repo-check","--sandbox","read-only","--output-schema",str((d/"schema.json").resolve()),"--output-last-message",str(out.resolve()),"-"]; began=time.monotonic(); r=subprocess.run(cmd,input=prompt,text=True,capture_output=True,cwd=td)
    (d/"stdout.txt").write_text(r.stdout);(d/"stderr.txt").write_text(r.stderr);v=json.loads(out.read_text()) if out.exists() else {}; passed=r.returncode==0 and set(v.get("candidates",{}))==set(runner.LABELS) and v.get("ranking")==list(runner.LABELS)
    rec={"kind":"judge_schema_probe","provider":"chatgpt","model":"gpt-5.6-sol","effort":effort,"attempt":1,"neutral_directory":True,"returncode":r.returncode,"status":"pass" if passed else "error","schema_sha256":sha256((d/"schema.json").read_bytes()).hexdigest(),"latency_ms":round((time.monotonic()-began)*1000,3)};add(rec);print(json.dumps(rec),flush=True)
    if not passed:raise RuntimeError("judge probe failed")

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--target",choices=("luna","gemini","judge-medium","judge-high","all"),default="all");a=ap.parse_args()
    if OUT.exists():raise RuntimeError("probe folder exists")
    load_playmaker_provider_env()
    if a.target in ("luna","all"):candidate("luna")
    if a.target in ("gemini","all"):candidate("gemini")
    if a.target in ("judge-medium","all"):judge("medium")
    if a.target in ("judge-high","all"):judge("high")
if __name__=="__main__":main()
