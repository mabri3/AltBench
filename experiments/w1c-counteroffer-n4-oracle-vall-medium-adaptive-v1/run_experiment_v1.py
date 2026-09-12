#!/usr/bin/env python3
from __future__ import annotations
import argparse, importlib.util, json, subprocess, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OLD = ROOT / "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-v1/run_experiment_v1.py"
spec = importlib.util.spec_from_file_location("adaptive_base", OLD)
base = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(base)
base.HERE = HERE; base.FREEZE = HERE / "freeze-manifest-v1.json"; base.RUN_ROOT = HERE / "run-v1"; base.MANIFEST = HERE / "candidate-manifest-v1.jsonl"
JMAN = HERE / "judge-manifest-sol-pair-v1.jsonl"

def frozen(): return base.load_frozen()

def preflight(f):
    packet = base.read_record(f["candidate_packet"])
    checks = {"identity": f["candidate_identity"] == {"provider":"chatgpt","model":"gpt-5.6-luna"}, "effort": f["effort"] == "medium", "bounds": (f["minimum_iterations"],f["maximum_iterations"]) == (6,20), "calls": f["expected_calls"] == {"candidate_minimum":6,"candidate_maximum":20,"judge":1}, "judge": f["judge"] == {"provider":"chatgpt","model":"gpt-5.6-sol","effort":"medium"}, "vall_marker": "Oracle VALL Candidate Packet" in packet and "Teaching aids are not legal authority" in packet, "private_ids_absent": not any(x in packet for x in f["required_item_ids"] + f["critical_guard_ids"]), "source_gate": all(f["preflight"].values())}
    if not all(checks.values()): raise RuntimeError(checks)
    print(json.dumps({"status":"PASS","checks":checks}, indent=2))

def treatment_answer():
    row = base.latest(base.MANIFEST)["medium:adaptive:final"]
    return (ROOT / row["artifact_dir"] / "final-answer.md").read_text()

def schema(f):
    score={"type":"object","properties":{"score":{"type":"number","minimum":0,"maximum":100},"rationale":{"type":"string"}},"required":["score","rationale"],"additionalProperties":False}
    item={"type":"object","properties":{"id":{"type":"string","enum":f["required_item_ids"]},"status":{"type":"string","enum":["correct","partial","incorrect","not_addressed"]},"explanation":{"type":"string"}},"required":["id","status","explanation"],"additionalProperties":False}
    guard={"type":"object","properties":{"id":{"type":"string","enum":f["critical_guard_ids"]},"status":{"type":"string","enum":["passed","breached"]},"explanation":{"type":"string"},"exact_answer_text":{"type":"string"}},"required":["id","status","explanation","exact_answer_text"],"additionalProperties":False}
    profile={"type":"object","properties":{"dimensions":{"type":"object","properties":{n:score for n in f["weights"]},"required":list(f["weights"]),"additionalProperties":False},"required_items":{"type":"array","items":item,"minItems":8,"maxItems":8},"critical_guards":{"type":"array","items":guard,"minItems":4,"maxItems":4},"material_legal_errors":{"type":"array","items":{"type":"string"}},"material_omissions":{"type":"array","items":{"type":"string"}},"citation_findings":{"type":"array","items":{"type":"string"}},"invented_or_changed_facts":{"type":"array","items":{"type":"string"}},"overall_rationale":{"type":"string"}},"required":["dimensions","required_items","critical_guards","material_legal_errors","material_omissions","citation_findings","invented_or_changed_facts","overall_rationale"],"additionalProperties":False}
    labels=list(f["blind_label_map"])
    return {"type":"object","properties":{"question_id":{"type":"string","enum":[f["question_id"]]},"candidates":{"type":"object","properties":{x:profile for x in labels},"required":labels,"additionalProperties":False},"winner":{"type":"string","enum":[*labels,"tie"]},"comparison":{"type":"string"}},"required":["question_id","candidates","winner","comparison"],"additionalProperties":False}

def judge_prompt(f):
    ref=json.loads(base.read_record(f["reference"])); q=base.question_block(f)
    items="\n".join(f"{x['id']}. {x['proposition']}" for x in ref["items"]); guards="\n".join(f"{x['id']}. {x.get('text',x.get('guard',''))}" for x in ref["guards"])
    answers={"control":base.read_record(f["control_answer"]),"oracle_vall_adaptive":treatment_answer()}
    candidates="\n\n".join(f"{label}\n{answers[cell]}" for label,cell in f["blind_label_map"].items())
    return f"""{base.read_record(f['prompts']['judge'])}\n\nScore both candidates independently before comparing them. Identities are hidden. Use only the fixed facts and supplied authority. Return every item and guard exactly once in order. Do not reward length.\n\n{q}\n\nSUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY\n{base.read_record(f['evaluator_authority'])}\n\nPRIVATE REFERENCE\n{ref['reference_answer']}\n\nREQUIRED ITEMS\n{items}\n\nCRITICAL GUARDS\n{guards}\n\nCANDIDATES\n{candidates}"""

def run_judge(f):
    prior=base.latest(JMAN).get("sol:pair")
    if prior and prior.get("status")=="complete": return
    prompt=judge_prompt(f)
    for attempt in range(1,4):
        art=HERE/"run-v1"/"judge"/f"attempt-{attempt}"; art.mkdir(parents=True,exist_ok=False)
        sp=art/"schema.json"; op=art/"output.json"; sp.write_text(json.dumps(schema(f),indent=2)+"\n"); (art/"input.txt").write_text(prompt)
        cmd=["codex","exec","--model",f["judge"]["model"],"-c",f'model_reasoning_effort="{f["judge"]["effort"]}"',"--ephemeral","--skip-git-repo-check","--sandbox","read-only","--output-schema",str(sp),"--output-last-message",str(op),"-"]
        began=time.monotonic()
        with tempfile.TemporaryDirectory(prefix="altbench-vall-adaptive-judge-") as tmp: cp=subprocess.run(cmd,input=prompt,text=True,capture_output=True,cwd=tmp)
        (art/"stdout.txt").write_text(cp.stdout); (art/"stderr.txt").write_text(cp.stderr)
        try:
            if cp.returncode or not op.exists(): raise RuntimeError(f"Sol returned {cp.returncode}: {cp.stderr[-800:]}")
            value=json.loads(op.read_text()); profiles={}
            for label,cell in f["blind_label_map"].items():
                p=value["candidates"][label]; p["aggregate"]=round(sum(p["dimensions"][n]["score"]*w for n,w in f["weights"].items()),3); profiles[cell]=p
            norm={"question_id":f["question_id"],"profiles":profiles,"winner":"tie" if value["winner"]=="tie" else f["blind_label_map"][value["winner"]],"comparison":value["comparison"],"label_map":f["blind_label_map"]}; (art/"judgment-normalized.json").write_text(json.dumps(norm,indent=2,ensure_ascii=False)+"\n")
            row={"cell_key":"sol:pair","status":"complete",**norm,"latency_ms":round((time.monotonic()-began)*1000,3),"artifact_dir":str(art.relative_to(ROOT))}; base.append(JMAN,row); print("JUDGE_DONE "+json.dumps(row)); return
        except Exception as e:
            row={"cell_key":"sol:pair","status":"judge_error","attempt":attempt,"error":f"{type(e).__name__}: {e}","artifact_dir":str(art.relative_to(ROOT))}; base.append(JMAN,row)
            if attempt==3: raise

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--phase",choices=("check","candidate","judge","all"),default="all"); a=ap.parse_args(); f=frozen(); preflight(f)
    if a.phase=="check": return
    base.load_playmaker_provider_env()
    if a.phase in ("candidate","all"):
        row=base.run_cell(f,"medium","adaptive")
        if row["status"]!="answered": raise RuntimeError("candidate did not answer")
    if a.phase in ("judge","all"): run_judge(f)

if __name__=="__main__": main()
