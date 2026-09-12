#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]; HERE = Path(__file__).resolve().parent
FREEZE = HERE/"freeze-manifest-v1.json"; RESOLVED = HERE/"resolved-inputs-v1.json"; MANIFEST = HERE/"selector-manifest-luna-v1.jsonl"; RUN = HERE/"run-v1/selector"; LOCK=threading.Lock()
def digest(p): return sha256(Path(p).read_bytes()).hexdigest()
def read(rec):
    p=ROOT/rec["path"]
    if digest(p)!=rec["sha256"]: raise RuntimeError(f"changed: {p}")
    return p.read_text(encoding="utf-8")
def append(row):
    with LOCK:
        with MANIFEST.open("a",encoding="utf-8") as h: h.write(json.dumps(row,sort_keys=True,ensure_ascii=False)+"\n")
def messages(cell):
    q=cell["question"]; facts="\n".join(f"- {x}" for x in q.get("facts",[])); labels={k:read(cell["answers"][v]) for k,v in cell["labels"].items()}
    user=f"QUESTION\n{q['question']}\n\nFIXED FACTS\n{facts}\n\nDECISION REQUESTED\n{q.get('decision_requested','Select the legally sound answer.')}\n\nSUPPLIED OFFICIAL AUTHORITY\n{read(cell['authority']).rstrip()}\n\nCandidate A\n{labels['Candidate A'].rstrip()}\n\nCandidate B\n{labels['Candidate B'].rstrip()}\n"
    return [{"role":"system","content":(HERE/"selector-prompt-v1.md").read_text().rstrip()},{"role":"user","content":user}]
def run_one(frozen,key,cell):
    payload=messages(cell); schema=json.loads((HERE/"selector-schema-v1.json").read_text()); client=build_model_client(ModelChoice(**frozen["selector"]))
    for attempt in range(1,4):
        d=RUN/key/f"attempt-{attempt}"; d.mkdir(parents=True,exist_ok=False); (d/"messages.json").write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
        started={"cell_key":key,"attempt":attempt,"status":"started",**frozen["selector"]}; append(started); began=time.monotonic()
        try:
            result=client.call(payload,schema=schema); raw=result.text or ""; (d/"raw-output.txt").write_text(raw); val=json.loads(raw)
            if val.get("selected_label") not in {"Candidate A","Candidate B"} or not str(val.get("reasoning","")).strip(): raise ValueError("schema-invalid")
            arm=cell["labels"][val["selected_label"]]; ans=read(cell["answers"][arm]); (d/"selection.json").write_text(json.dumps(val,indent=2)+"\n"); (d/"selected-answer.md").write_text(ans)
            row={**started,"status":"selected","selected_label":val["selected_label"],"selected_arm":arm,"target_match":arm=="target","reasoning":val["reasoning"].strip(),"selected_answer_sha256":sha256(ans.encode()).hexdigest(),"latency_ms":round((time.monotonic()-began)*1000,3),"metrics":dict(result.metrics),"artifact_dir":str(d.relative_to(ROOT))}
        except Exception as e:
            err=f"{type(e).__name__}: {e}"; retry=any(x in err.lower() for x in ("connect","timeout","429","502","503","504","rate","schema","json")); row={**started,"status":"error","error":err,"retryable":retry,"latency_ms":round((time.monotonic()-began)*1000,3),"artifact_dir":str(d.relative_to(ROOT))}
        append(row); print("SELECTOR_DONE "+json.dumps(row,sort_keys=True),flush=True)
        if row["status"]=="selected": return row
        if attempt<3 and row.get("retryable"): time.sleep(2**attempt); continue
        return {**row,"status":"technical_exhausted"}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--phase",choices=("check","run"),default="run"); args=ap.parse_args(); frozen=json.loads(FREEZE.read_text()); resolved=json.loads(RESOLVED.read_text())
    for p,h in frozen["frozen_artifacts"].items():
        if digest(ROOT/p)!=h: raise RuntimeError(f"frozen input changed: {p}")
    checks={"cells":len(resolved["cells"])==7,"calls":frozen["expected_calls"]["selector"]==7,"labels":sum(c["labels"].get("Candidate A")=="target" for c in resolved["cells"].values())==4}
    for c in resolved["cells"].values(): read(c["authority"]); [read(a) for a in c["answers"].values()]
    if not all(checks.values()): raise RuntimeError(checks)
    print(json.dumps({"status":"PASS","checks":checks},indent=2))
    if args.phase=="check": return
    load_playmaker_provider_env()
    with ThreadPoolExecutor(max_workers=4) as ex: rows=[f.result() for f in as_completed([ex.submit(run_one,frozen,k,c) for k,c in resolved["cells"].items()])]
    if len(rows)!=7 or any(r["status"]!="selected" for r in rows): raise RuntimeError("incomplete wave")
if __name__=="__main__": main()
