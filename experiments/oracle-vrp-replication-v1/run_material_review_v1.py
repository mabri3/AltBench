"""Run a neutral-directory independent legal-material review."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "preflight" / "independent-material-review-v1"
QUESTIONS = ("RB-12", "RB-14", "RB-15", "RB-18", "RB-19")


def schema() -> dict:
    return {"type":"object","properties":{
        "status":{"type":"string","enum":["pass","repair_required"]},
        "coverage":{"type":"array","minItems":5,"maxItems":5,"items":{"type":"object","properties":{
            "question":{"type":"string","enum":list(QUESTIONS)},
            "oracle_complete":{"type":"boolean"},"aid_conflict_free":{"type":"boolean"},
            "current_rule_applied":{"type":"boolean"},"answerable_now":{"type":"boolean"},
            "explanation":{"type":"string"}},"required":["question","oracle_complete","aid_conflict_free","current_rule_applied","answerable_now","explanation"],"additionalProperties":False}},
        "findings":{"type":"array","items":{"type":"object","properties":{
            "severity":{"type":"string","enum":["material","minor"]},"file":{"type":"string"},
            "issue":{"type":"string"},"authority":{"type":"string"},"required_change":{"type":"string"}},
            "required":["severity","file","issue","authority","required_change"],"additionalProperties":False}},
        "summary":{"type":"string"}},"required":["status","coverage","findings","summary"],"additionalProperties":False}


def prompt() -> str:
    intro = """You are an independent legal-material reviewer. No candidate answers exist. Review this Regulation B experiment before calls. The supplied current CFPB text controls. Review all 40 private items, guards, oracle excerpts, and aid statements. Find missing operative text, definitions, exceptions, old law, wrong triggers, internal conflict, reopened fixed facts, leakage, or poor wording likely to cause error. Each oracle must independently cover its question. The questions must be answerable now. A rules aid is intentionally allowed to summarize governing rules, and a casebook is intentionally allowed to provide remote method analogies; those features are the experimental treatments and are not leakage by themselves. Leakage means private item IDs, scoring states, exact scored facts, or question-specific conclusions. Current §1002.5(b)(1), current no-effects-test §1002.6(a), and current §1002.8(b)(3) are especially important. Return repair_required for any material legal, coverage, answerability, separation, conflict, or leakage problem. Record minor findings even if pass."""
    files = [ROOT/"questions-v1.md", ROOT/"evaluator-controls-v1.md", ROOT/"source-coverage-v1.md",
             ROOT/"rules-v1.md", ROOT/"casebook-v1.md", ROOT/"playbook-v1.md", ROOT/"verifier-topics-v1.md",
             ROOT/"draft-prompt-v1.md", ROOT/"verifier-prompt-v1.md", ROOT/"revision-prompt-v1.md", ROOT/"audit-instructions-v1.md"]
    files += sorted((ROOT/"sources-v1"/"clean").glob("*.txt")) + sorted((ROOT/"sources-v1"/"oracle").glob("*.txt"))
    return intro + "".join(f"\n\n===== {p} =====\n{p.read_text()}" for p in files)


def main() -> None:
    ap=argparse.ArgumentParser(); ap.add_argument("--attempt",type=int,required=True); n=ap.parse_args().attempt
    d=OUT/f"attempt-{n}"; d.mkdir(parents=True,exist_ok=False)
    p=prompt(); s=schema(); (d/"input.txt").write_text(p); (d/"schema.json").write_text(json.dumps(s,indent=2)+"\n")
    with tempfile.TemporaryDirectory(prefix="altbench-vrp-review-") as td:
        cmd=["codex","--search","exec","--model","gpt-5.6-sol","-c",'model_reasoning_effort="medium"',"--ephemeral","--skip-git-repo-check","--sandbox","read-only","--output-schema",str((d/"schema.json").resolve()),"--output-last-message",str((d/"output.json").resolve()),"-"]
        began=time.monotonic(); r=subprocess.run(cmd,input=p,text=True,capture_output=True,cwd=td)
    (d/"stdout.txt").write_text(r.stdout); (d/"stderr.txt").write_text(r.stderr)
    rec={"attempt":n,"model":"gpt-5.6-sol","effort":"medium","neutral_directory":True,"prompt_sha256":sha256(p.encode()).hexdigest(),"returncode":r.returncode,"latency_ms":round((time.monotonic()-began)*1000,3),"output_exists":(d/"output.json").exists()}
    if (d/"output.json").exists(): rec["review_status"]=json.loads((d/"output.json").read_text())["status"]
    (d/"result.json").write_text(json.dumps(rec,indent=2)+"\n"); print(json.dumps(rec,indent=2))
    if r.returncode or not (d/"output.json").exists(): raise SystemExit(1)


if __name__ == "__main__": main()
