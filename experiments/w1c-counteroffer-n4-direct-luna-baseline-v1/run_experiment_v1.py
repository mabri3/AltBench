#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, subprocess, tempfile, threading, time
from collections.abc import Mapping
from hashlib import sha256
from pathlib import Path
from typing import Any
from concurrent.futures import ThreadPoolExecutor, as_completed
from altbench.contracts import ModelChoice
from altbench import providers as ap
from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]; HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"; RUN_ROOT = HERE / "run-v1"; LOCK = threading.Lock()
WEIGHTS = {"legal_accuracy": .30, "material_issue_coverage": .25, "practical_usefulness_actionability": .20, "source_support_traceability": .15, "communication_quality": .10}

def digest(p: Path) -> str: return sha256(p.read_bytes()).hexdigest()
def text_digest(s: str) -> str: return sha256(s.encode()).hexdigest()
def append(p: Path, row: Mapping[str, Any]) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    with LOCK: p.open("a", encoding="utf-8").write(json.dumps(dict(row), sort_keys=True, ensure_ascii=False) + "\n")
def latest(p: Path) -> dict[str, dict[str, Any]]:
    out = {}
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip(): out[json.loads(line)["cell_key"]] = json.loads(line)
    return out
def load_frozen() -> dict[str, Any]:
    f = json.loads(FREEZE.read_text(encoding="utf-8"))
    if f.get("status") != "frozen": raise RuntimeError("experiment is not frozen")
    for rel, expected in f["frozen_artifacts"].items():
        if digest(ROOT / rel) != expected: raise RuntimeError(f"frozen artifact changed: {rel}")
    return f
def read_record(row: Mapping[str, Any]) -> str:
    p = ROOT / str(row["path"])
    if digest(p) != row["sha256"]: raise RuntimeError(f"frozen record changed: {p}")
    return p.read_text(encoding="utf-8")
def build_client(choice: ModelChoice) -> Any:
    from playmaker.providers.factory import build_slots
    settings = dict(ap._provider_settings()[choice.provider]); settings["reasoning"] = choice.effort; settings["timeout"] = 1200
    settings = ap._resolve_selected_provider(settings); settings["model"] = choice.model
    slots = build_slots({"providers": {"selected": settings}, "slots": {"extractor": "selected", "runner": "selected", "consensus": []}})
    setattr(slots.runner, "_altbench_supports_json_mode", bool(settings.get("supports_json_mode", True))); ap._preserve_raw_provider_text(slots.runner)
    return ap.PlayMakerModelClient(slots.runner, choice)
def parse_answer(raw: str) -> tuple[str | None, bool, list[str]]:
    errors = []
    try: value = json.loads(raw)
    except json.JSONDecodeError as exc: value = None; errors.append(f"invalid JSON: {exc}")
    answer = value.get("answer") if isinstance(value, Mapping) else None
    if isinstance(answer, str) and answer.strip(): return answer.strip(), not errors, errors
    if raw.strip(): errors.append("missing answer wrapper; preserved non-empty raw output"); return raw.strip(), False, errors
    return None, False, errors
def retryable(s: str) -> bool:
    t = s.casefold(); return any(x in t for x in ("connect", "timeout", "timed out", "stdout closed", "429", "502", "503", "504", "temporar", "unavailable", "rate limit", "quota"))
def question_block(f: Mapping[str, Any]) -> str:
    q = f["questions"]["W1CCOUNTEROFFER-N4"]; facts = "\n".join(f"- {x}" for x in q["fixed_facts"]); assumptions = "\n".join(f"- {x}" for x in q.get("assumptions", []))
    return f"QUESTION\n{q['matter']}\n\nFIXED FACTS\n{facts}\n\nASSUMPTIONS\n{assumptions}\n\nDECISION REQUESTED\n{q['decision_requested']}"
def candidate_manifest() -> Path: return HERE / "candidate-manifest-direct-v1.jsonl"
def answer_from(row: Mapping[str, Any]) -> str:
    p = ROOT / str(row["artifact_dir"]) / "answer.md"; value = p.read_text(encoding="utf-8")
    if text_digest(value) != row["answer_sha256"]: raise RuntimeError("answer changed")
    return value
def direct_messages(f: Mapping[str, Any]) -> list[dict[str, str]]:
    user = f"Answer the following legal-product-counsel question directly. Use only the supplied facts and official authority. Do not assume access to any prior draft, verifier, VALL teaching material, or hidden reference. Keep the answer concise and normally under 500 words.\n\n{question_block(f)}\n\nSUPPLIED OFFICIAL AUTHORITY\n{read_record(f['candidate_packet'])}\n\nReturn the answer in `answer`."
    return [{"role": "system", "content": read_record(f["prompts"]["core"]).rstrip()}, {"role": "user", "content": user}]
def call_candidate(f: Mapping[str, Any], arm: str) -> dict[str, Any]:
    key = f"luna:{arm}:direct"; prior = latest(candidate_manifest()).get(key)
    if prior and prior.get("status") in {"answered", "technical_exhausted"}: return prior
    schema = json.loads(read_record(f["prompts"]["answer_schema"])); messages = direct_messages(f); chars = len(json.dumps(messages, ensure_ascii=False))
    client = build_client(ModelChoice(**f["candidate_arms"][arm]))
    for attempt in range(1, 4):
        artifact = RUN_ROOT / "luna" / arm / "direct" / f"attempt-{attempt}"; artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        started = {"cell_key": key, "status": "started", "question": "W1CCOUNTEROFFER-N4", "arm": arm, "attempt": attempt, **f["candidate_arms"][arm], "input_characters": chars}; append(candidate_manifest(), started); began = time.monotonic()
        try:
            result = client.call(messages, schema=schema); raw = result.text or ""; (artifact / "raw-output.txt").write_text(raw, encoding="utf-8"); answer, valid, errors = parse_answer(raw)
            if answer: (artifact / "answer.md").write_text(answer, encoding="utf-8")
            row = {**started, "status": "answered" if answer else "empty_output", "answer_sha256": text_digest(answer) if answer else None, "words": len(answer.split()) if answer else 0, "schema_valid": valid, "parse_errors": errors, "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic()-began)*1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            err = f"{type(exc).__name__}: {exc}"; row = {**started, "status": "provider_error", "error": err, "retryable": retryable(err), "latency_ms": round((time.monotonic()-began)*1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        append(candidate_manifest(), row); print("CANDIDATE_DONE " + json.dumps(row, sort_keys=True), flush=True)
        if row["status"] == "answered": return row
        if attempt < 3 and (row["status"] == "empty_output" or row.get("retryable")): time.sleep(2 ** attempt); continue
        exhausted = {**row, "status": "technical_exhausted"}; append(candidate_manifest(), exhausted); return exhausted
    raise AssertionError("unreachable")
def schema(f: Mapping[str, Any]) -> dict[str, Any]:
    ref = json.loads(read_record(f["references"]["W1CCOUNTEROFFER-N4"])); ids = f["required_item_ids"]["W1CCOUNTEROFFER-N4"]; gids = f["critical_guard_ids"]["W1CCOUNTEROFFER-N4"]
    score = {"type":"object","properties":{"score":{"type":"number","minimum":0,"maximum":100},"rationale":{"type":"string"}},"required":["score","rationale"],"additionalProperties":False}
    item = {"type":"object","properties":{"id":{"type":"string","enum":ids},"status":{"type":"string","enum":["correct","partial","incorrect","not_addressed"]},"explanation":{"type":"string"}},"required":["id","status","explanation"],"additionalProperties":False}
    guard = {"type":"object","properties":{"id":{"type":"string","enum":gids},"status":{"type":"string","enum":["passed","breached"]},"explanation":{"type":"string"},"exact_answer_text":{"type":"string"}},"required":["id","status","explanation","exact_answer_text"],"additionalProperties":False}
    profile = {"type":"object","properties":{"dimensions":{"type":"object","properties":{n:score for n in WEIGHTS},"required":list(WEIGHTS),"additionalProperties":False},"required_items":{"type":"array","items":item,"minItems":len(ids),"maxItems":len(ids)},"critical_guards":{"type":"array","items":guard,"minItems":len(gids),"maxItems":len(gids)},"material_legal_errors":{"type":"array","items":{"type":"string"}},"material_omissions":{"type":"array","items":{"type":"string"}},"citation_findings":{"type":"array","items":{"type":"string"}},"invented_or_changed_facts":{"type":"array","items":{"type":"string"}},"overall_rationale":{"type":"string"}},"required":["dimensions","required_items","critical_guards","material_legal_errors","material_omissions","citation_findings","invented_or_changed_facts","overall_rationale"],"additionalProperties":False}
    labels = ["Candidate A", "Candidate B"]
    return {"type":"object","properties":{"question_id":{"type":"string","enum":["W1CCOUNTEROFFER-N4"]},"candidates":{"type":"object","properties":{x:profile for x in labels},"required":labels,"additionalProperties":False},"preference":{"type":"string","enum":[*labels,"tie"]},"ranking":{"type":"array","items":{"type":"string","enum":labels},"minItems":2,"maxItems":2},"comparison":{"type":"string"}},"required":["question_id","candidates","preference","ranking","comparison"],"additionalProperties":False}
def judge_prompt(f: Mapping[str, Any], answers: Mapping[str, str]) -> tuple[str, dict[str, str]]:
    ref = json.loads(read_record(f["references"]["W1CCOUNTEROFFER-N4"])); labels = ["Candidate A", "Candidate B"]; max_label = f["labels"]["W1CCOUNTEROFFER-N4"]["max_label"]; medium_label = "Candidate B" if max_label == "Candidate A" else "Candidate A"; mapping = {max_label:"max", medium_label:"medium"}
    items = "\n".join(f"{x['id']}. {x['proposition']}\nSTATE BOUNDARIES: {json.dumps(x.get('boundaries',{}), ensure_ascii=False)}" for x in ref["items"]); guards = "\n".join(f"{x['id']}. {x.get('text',x.get('guard',''))}\nBREACH DEFINITION: {x.get('breach','')}" for x in ref["guards"]); candidates = "\n\n".join(f"{label}\n{answers[mapping[label]]}" for label in labels)
    p = f"{read_record(f['prompts']['judge_rubric']).rstrip()}\n\nScore Candidate A and Candidate B independently before comparing. Identities are hidden. Do not discuss model, effort, provider, prompt, treatment, runtime, or tokens. Use fixed facts and supplied clean authority. Return every item and guard exactly once in order.\n\n{question_block(f)}\n\nSUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY\n{read_record(f['evaluator_authority']).rstrip()}\n\nPRIVATE SOURCE-GROUNDED REFERENCE\n{ref['reference_answer']}\n\nDECLARED SOURCE OR FACT GAPS\n" + "\n".join(f"- {x}" for x in ref["source_gaps"]) + f"\n\nPRIVATE REQUIRED ITEMS AND STATE BOUNDARIES\n{items}\n\nPRIVATE CRITICAL GUARDS\n{guards}\n\nCANDIDATES\n{candidates}"
    return p, mapping
def run_judge(f: Mapping[str, Any]) -> dict[str, Any]:
    manifest = HERE / "judge-manifest-sol-paired-v1.jsonl"; key = "sol:W1CCOUNTEROFFER-N4:paired"; prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"complete","technical_exhausted"}: return prior
    rows = latest(candidate_manifest()); answers = {arm: answer_from(rows[f"luna:{arm}:direct"]) for arm in ("medium","max")}; prompt, mapping = judge_prompt(f, answers); artifact = RUN_ROOT / "judge" / "W1CCOUNTEROFFER-N4" / "attempt-1"; artifact.mkdir(parents=True, exist_ok=False); sp = artifact / "schema.json"; op = artifact / "output.json"; sp.write_text(json.dumps(schema(f), indent=2)+"\n"); (artifact/"input.txt").write_text(prompt)
    started = {"cell_key":key,"status":"started","question":"W1CCOUNTEROFFER-N4","attempt":1,"label_map":mapping,"prompt_sha256":text_digest(prompt),"input_characters":len(prompt)}; append(manifest, started)
    cmd = ["codex","exec","--model",f["judge"]["model"],"-c",f"model_reasoning_effort=\"{f['judge']['effort']}\"","--ephemeral","--skip-git-repo-check","--sandbox","read-only","--output-schema",str(sp.resolve()),"--output-last-message",str(op.resolve()),"-"]; began=time.monotonic()
    with tempfile.TemporaryDirectory(prefix="altbench-direct-judge-") as td: cp = subprocess.run(cmd,input=prompt,text=True,capture_output=True,cwd=td)
    (artifact/"stdout.txt").write_text(cp.stdout); (artifact/"stderr.txt").write_text(cp.stderr)
    if cp.returncode != 0 or not op.exists(): raise RuntimeError(f"judge failed: {cp.returncode} {cp.stderr[-800:]}")
    value=json.loads(op.read_text()); profiles={}; reverse={v:k for k,v in mapping.items()}
    for label, arm in mapping.items():
        prof=dict(value["candidates"][label]); prof["aggregate"]=round(sum(float(prof["dimensions"][n]["score"])*w for n,w in WEIGHTS.items()),3); profiles[arm]=prof
    normalized={"question_id":"W1CCOUNTEROFFER-N4","profiles":profiles,"preference":"tie" if value["preference"]=="tie" else mapping[value["preference"]],"ranking":[mapping[x] for x in value["ranking"]],"comparison":value["comparison"],"label_map":mapping}; (artifact/"judgment-normalized.json").write_text(json.dumps(normalized,indent=2,ensure_ascii=False)+"\n")
    row={**started,"status":"complete","profiles":profiles,"preference":normalized["preference"],"ranking":normalized["ranking"],"comparison":normalized["comparison"],"returncode":cp.returncode,"latency_ms":round((time.monotonic()-began)*1000,3),"artifact_dir":str(artifact.relative_to(ROOT))}; append(manifest,row); print("JUDGE_DONE "+json.dumps(row,sort_keys=True),flush=True); return row
def preflight(f: Mapping[str, Any]) -> None:
    checks={"candidate_identities":f["candidate_arms"]=={"medium":{"provider":"chatgpt","model":"gpt-5.6-luna","effort":"medium"},"max":{"provider":"chatgpt","model":"gpt-5.6-luna","effort":"max"}},"question_count":len(f["question_ids"])==1,"calls":f["expected_calls"]=={"medium_candidate":1,"max_candidate":1,"paired_judge":1},"vall_input_excluded":f["preflight"]["vall_input_excluded"]}
    if not all(checks.values()): raise RuntimeError(f"preflight failed: {checks}")
    print(json.dumps({"status":"PASS","checks":checks,"expected_successful_calls":3},indent=2))
def main() -> None:
    p=argparse.ArgumentParser(); p.add_argument("--phase",choices=("check","candidates","judges","all"),default="all"); a=p.parse_args(); f=load_frozen(); preflight(f)
    if a.phase=="check": return
    load_playmaker_provider_env()
    if a.phase in {"candidates","all"}:
        with ThreadPoolExecutor(max_workers=2) as ex: [x.result() for x in as_completed([ex.submit(call_candidate,f,arm) for arm in ("medium","max")])]
    if a.phase in {"judges","all"}: run_judge(f)
if __name__ == "__main__": main()
