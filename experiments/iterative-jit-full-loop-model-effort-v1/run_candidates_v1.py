#!/usr/bin/env python3
from __future__ import annotations

import argparse
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import threading
import time
from typing import Any

from altbench import providers as altbench_providers
from altbench.contracts import ModelChoice
from altbench.jit_branch_map import (BranchMapFact, BranchMapInput, BranchMapSource,
    JitBranchMapCompiler, branch_map_schema, reference_warnings, render_branch_map_handoff,
    validate_branch_map)
from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
RUN = HERE / "run-v1"
MANIFEST = HERE / "candidate-manifest-v1.jsonl"
LOCK = threading.Lock()


def digest(path: Path) -> str: return sha256(path.read_bytes()).hexdigest()
def text_digest(value: str) -> str: return sha256(value.encode()).hexdigest()
def read(row: Mapping[str, Any]) -> str:
    path = ROOT / str(row["path"])
    if digest(path) != row["sha256"]: raise RuntimeError(f"frozen artifact changed: {path}")
    return path.read_text(encoding="utf-8")
def append(row: Mapping[str, Any]) -> None:
    with LOCK:
        with MANIFEST.open("a", encoding="utf-8") as f: f.write(json.dumps(dict(row), ensure_ascii=False, sort_keys=True) + "\n")
def latest() -> dict[str, dict[str, Any]]:
    out = {}
    if MANIFEST.exists():
        for line in MANIFEST.read_text().splitlines():
            if line.strip():
                row = json.loads(line); out[row["cell_key"]] = row
    return out
def retryable(exc: Exception) -> bool:
    text = f"{type(exc).__name__}: {exc}".casefold()
    return any(x in text for x in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit", "quota"))


def load_frozen() -> dict[str, Any]:
    value = json.loads(FREEZE.read_text())
    if value.get("status") != "frozen": raise RuntimeError("experiment is not frozen")
    for path, expected in value["frozen_artifacts"].items():
        if digest(ROOT / path) != expected: raise RuntimeError(f"frozen artifact changed: {path}")
    return value


def build_client(config: Mapping[str, str], timeout: int) -> Any:
    from playmaker.providers.factory import build_slots
    choice = ModelChoice(provider=config["provider"], model=config["model"], effort=config["effort"])
    settings = dict(altbench_providers._provider_settings()[choice.provider])
    settings.update(reasoning=choice.effort, timeout=timeout)
    settings = altbench_providers._resolve_selected_provider(settings); settings["model"] = choice.model
    slots = build_slots({"providers": {"selected": settings}, "slots": {"extractor": "selected", "runner": "selected", "consensus": []}})
    setattr(slots.runner, "_altbench_supports_json_mode", bool(settings.get("supports_json_mode", True)))
    altbench_providers._preserve_raw_provider_text(slots.runner)
    return altbench_providers.PlayMakerModelClient(slots.runner, choice)


def question_block(q: Mapping[str, Any]) -> str:
    facts = "\n".join(f"F{i}: {x}" for i, x in enumerate(q["facts"], 1))
    assumptions = "\n".join(f"- {x}" for x in q.get("assumptions", [])) or "- None beyond the fixed facts."
    return f"QUESTION\n{q['question']}\n\nFIXED FACTS\n{facts}\n\nASSUMPTIONS\n{assumptions}\n\nDECISION REQUESTED\n{q['decision_requested']}"


def map_request(q: Mapping[str, Any]) -> BranchMapInput:
    sources = tuple(BranchMapSource(id=s["id"], law_family=s["law_family"], authority_type=s["authority_type"], citation=s["citation"], locator=s["locator"], text=read(s)) for s in q["map_sources"])
    return BranchMapInput(question=q["question"] + " " + q["decision_requested"], facts=tuple(BranchMapFact(id=f"F{i}", text=x) for i, x in enumerate(q["facts"], 1)), sources=sources, source_boundary="Use only the supplied frozen authority. Do not apply law outside it.")


def answer_schema(frozen: Mapping[str, Any]) -> dict[str, Any]: return json.loads(read(frozen["prompts"]["answer_schema"]))


def call(client: Any, messages: list[dict[str, str]], schema: dict[str, Any], artifact: Path, meta: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    artifact.mkdir(parents=True, exist_ok=False)
    (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n")
    began = time.monotonic()
    result = client.call(messages, schema=schema)
    raw = result.text or ""; (artifact / "raw-output.txt").write_text(raw)
    value = json.loads(raw)
    metrics = {"metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic()-began)*1000, 3)}
    return value, metrics


def one_pass(frozen: Mapping[str, Any], qid: str, cfg: Mapping[str, str]) -> dict[str, Any]:
    cell = f"{qid}:{cfg['id']}"; final_key = f"{cell}:one-pass"
    prior = latest().get(final_key)
    if prior and prior.get("status") == "answered": return prior
    q = frozen["questions"][qid]; client = build_client(cfg, frozen["candidate_timeout_seconds"])
    base = RUN / "candidate" / qid / cfg["id"] / "one-pass"
    stages = []
    draft_messages = [{"role":"system","content":read(frozen["prompts"]["core"]).rstrip()}, {"role":"user","content":read(frozen["prompts"]["draft"]).rstrip()+"\n\n"+question_block(q)+"\n\nReturn the complete draft in `answer`."}]
    draft, m = call(client, draft_messages, answer_schema(frozen), base/"draft", {"stage":"draft"}); stages.append(m)
    request = map_request(q); began = time.monotonic()
    compiler = JitBranchMapCompiler(client, read(frozen["prompts"]["map"]))
    mapped = compiler.compile(request)
    map_dir = base/"map"; map_dir.mkdir(parents=True, exist_ok=False)
    (map_dir/"raw-output.txt").write_text(mapped.raw_output)
    if mapped.map is not None: (map_dir/"branch-map.json").write_text(json.dumps(mapped.map, indent=2, ensure_ascii=False)+"\n")
    stages.append({"metrics":dict(mapped.metrics), "diagnostics":list(mapped.model_diagnostics), "latency_ms":round((time.monotonic()-began)*1000,3)})
    handoff = render_branch_map_handoff(mapped.map, mapped.raw_output, mapped.validation_errors+mapped.reference_warnings)
    revision_user = f"{read(frozen['prompts']['revision']).rstrip()}\n\n{question_block(q)}\n\nEXACT SHARED SOURCE-FREE DRAFT\n{draft['answer']}\n\nEXACT JIT BRANCH MAP\n{handoff}\n\nCANDIDATE PACKET\n{read(q['packet']).rstrip()}\n\nReturn the complete final answer in `answer`."
    revised, m = call(client, [{"role":"system","content":read(frozen["prompts"]["core"]).rstrip()}, {"role":"user","content":revision_user}], answer_schema(frozen), base/"revision", {"stage":"revision"}); stages.append(m)
    answer = revised["answer"].strip(); (base/"answer.md").write_text(answer)
    row = {"cell_key":final_key,"status":"answered","question_id":qid,"config_id":cfg["id"],"arm":"one-pass",**{k:cfg[k] for k in ("provider","model","effort")},"answer_sha256":text_digest(answer),"map_valid":mapped.valid,"map_errors":list(mapped.validation_errors),"map_warnings":list(mapped.reference_warnings),"stages":stages,"artifact_dir":str(base.relative_to(ROOT))}
    append(row); print("ONE_PASS_DONE "+json.dumps(row,sort_keys=True),flush=True); return row


def loop_schema() -> dict[str, Any]:
    plan_item={"type":"object","properties":{"id":{"type":"string"},"task":{"type":"string"},"status":{"type":"string","enum":["pending","in_progress","complete"]}},"required":["id","task","status"],"additionalProperties":False}
    fork={"type":"object","properties":{"requested":{"type":"boolean"},"issue":{"type":"string"},"position_a":{"type":"string"},"position_b":{"type":"string"}},"required":["requested","issue","position_a","position_b"],"additionalProperties":False}
    return {"type":"object","properties":{"status":{"type":"string","enum":["continue","finish"]},"iteration_summary":{"type":"string"},"plan":{"type":"array","items":plan_item,"minItems":1},"next_action":{"type":"string"},"branch_map":branch_map_schema(),"current_answer":{"type":"string"},"fork_request":fork,"changes":{"type":"array","items":{"type":"string"}}},"required":["status","iteration_summary","plan","next_action","branch_map","current_answer","fork_request","changes"],"additionalProperties":False}


def verifier_schema() -> dict[str, Any]:
    finding={"type":"object","properties":{"description":{"type":"string"},"severity":{"type":"string","enum":["material","non_material"]},"source_ids":{"type":"array","items":{"type":"string"},"minItems":1},"fact_ids":{"type":"array","items":{"type":"string"},"minItems":1},"proposed_correction":{"type":"string"}},"required":["description","severity","source_ids","fact_ids","proposed_correction"],"additionalProperties":False}
    return {"type":"object","properties":{"findings":{"type":"array","items":finding},"summary":{"type":"string"}},"required":["findings","summary"],"additionalProperties":False}


def fork_schema() -> dict[str, Any]:
    return {"type":"object","properties":{"assigned_position":{"type":"string"},"source_grounded_case":{"type":"string"},"defeating_points":{"type":"array","items":{"type":"string"}},"best_resolution":{"type":"string"},"source_ids":{"type":"array","items":{"type":"string"}},"fact_ids":{"type":"array","items":{"type":"string"}}},"required":["assigned_position","source_grounded_case","defeating_points","best_resolution","source_ids","fact_ids"],"additionalProperties":False}


def full_loop(frozen: Mapping[str, Any], qid: str, cfg: Mapping[str, str]) -> dict[str, Any]:
    cell=f"{qid}:{cfg['id']}"; final_key=f"{cell}:full-loop"; prior=latest().get(final_key)
    if prior and prior.get("status") == "answered": return prior
    one=latest().get(f"{cell}:one-pass")
    if not one: raise RuntimeError(f"missing one-pass: {cell}")
    q=frozen["questions"][qid]; request=map_request(q); base=RUN/"candidate"/qid/cfg["id"]/"full-loop"; client=build_client(cfg,frozen["candidate_timeout_seconds"])
    one_dir=ROOT/one["artifact_dir"]; current_answer=(one_dir/"answer.md").read_text(); current_map=json.loads((one_dir/"map"/"branch-map.json").read_text())
    system=read(frozen["prompts"]["core"]).rstrip()+"\n\n"+read(frozen["prompts"]["loop"]).rstrip()
    initial=f"Begin reconsideration iteration 1 from the exact one-pass state.\n\n{question_block(q)}\n\nSUPPLIED AUTHORITY\n{read(q['packet']).rstrip()}\n\nCURRENT JIT MAP\n{json.dumps(current_map,ensure_ascii=False)}\n\nCURRENT ANSWER\n{current_answer}"
    messages=[{"role":"system","content":system},{"role":"user","content":initial}]
    snapshots=[]; verifier_feedback=None; fork_feedback=None; verifier_count=0; fork_count=0; completion="forced_at_limit"
    for iteration in range(1,frozen["maximum_iterations"]+1):
        key=f"{cell}:loop:{iteration}"; value=None; metrics=None; last_error=None
        for attempt in range(1,4):
            art=base/f"iteration-{iteration}"/f"attempt-{attempt}"
            try:
                value,metrics=call(client,messages,loop_schema(),art,{})
                errors=validate_branch_map(value["branch_map"],request); warnings=reference_warnings(value["branch_map"],request)
                if errors: raise ValueError("; ".join(errors))
                (art/"state.json").write_text(json.dumps(value,indent=2,ensure_ascii=False)+"\n")
                break
            except Exception as exc:
                last_error=f"{type(exc).__name__}: {exc}"
                if attempt==3 or not retryable(exc): raise
                time.sleep(2**attempt)
        current_answer=value["current_answer"].strip(); current_map=value["branch_map"]
        snap={"iteration":iteration,"answer_sha256":text_digest(current_answer),"map_warnings":list(warnings),"model_status":value["status"],"metrics":metrics,"artifact_dir":str(art.relative_to(ROOT))}
        snapshots.append(snap); append({"cell_key":key,"status":"state_complete","question_id":qid,"config_id":cfg["id"],**snap})
        if value["fork_request"]["requested"] and fork_count < frozen["maximum_forks"]:
            fr=value["fork_request"]; fork_results=[]
            for label,position in (("A",fr["position_a"]),("B",fr["position_b"])):
                fm=[{"role":"system","content":read(frozen["prompts"]["fork"]).rstrip()},{"role":"user","content":f"{question_block(q)}\n\nAUTHORITY\n{read(q['packet'])}\n\nDISPUTED ISSUE\n{fr['issue']}\n\nASSIGNED POSITION\n{position}"}]
                fv,_=call(build_client(cfg,frozen["candidate_timeout_seconds"]),fm,fork_schema(),base/f"fork-{fork_count+1}-{label}",{})
                fork_results.append(fv)
            fork_count+=1; fork_feedback={"issue":fr["issue"],"positions":fork_results}
            messages += [{"role":"assistant","content":json.dumps(value,ensure_ascii=False)},{"role":"user","content":"HOST FORK RESULTS\n"+json.dumps(fork_feedback,ensure_ascii=False)+"\nUse these as analysis, update the complete state, and continue."}]
            continue
        if value["status"]=="finish" and iteration>=frozen["minimum_iterations"]:
            vm=[{"role":"system","content":read(frozen["prompts"]["verifier"]).rstrip()},{"role":"user","content":f"{question_block(q)}\n\nAUTHORITY\n{read(q['packet'])}\n\nJIT MAP\n{json.dumps(current_map,ensure_ascii=False)}\n\nPROPOSED ANSWER\n{current_answer}"}]
            vv,_=call(build_client(cfg,frozen["candidate_timeout_seconds"]),vm,verifier_schema(),base/f"verifier-{verifier_count+1}",{})
            verifier_count+=1
            source_ids={s.id for s in request.sources}; fact_ids={f.id for f in request.facts}
            valid=[f for f in vv["findings"] if f["severity"]=="material" and set(f["source_ids"])<=source_ids and set(f["fact_ids"])<=fact_ids]
            verifier_feedback={"raw":vv,"valid_material_findings":valid}
            if not valid: completion="verified_completion"; break
            if verifier_count>=frozen["maximum_verifiers"]: completion="verifier_limit"; break
            messages += [{"role":"assistant","content":json.dumps(value,ensure_ascii=False)},{"role":"user","content":"HOST VERIFIER FOUND SUPPORTED MATERIAL OBJECTIONS\n"+json.dumps(valid,ensure_ascii=False)+"\nReplan and return a corrected complete map and answer."}]
            continue
        messages += [{"role":"assistant","content":json.dumps(value,ensure_ascii=False)},{"role":"user","content":f"Begin iteration {iteration+1}. Reconsider the current result, choose the single most useful next action, and return the complete updated state."}]
    base.mkdir(parents=True,exist_ok=True); (base/"final-answer.md").write_text(current_answer); (base/"final-map.json").write_text(json.dumps(current_map,indent=2,ensure_ascii=False)+"\n")
    row={"cell_key":final_key,"status":"answered","question_id":qid,"config_id":cfg["id"],"arm":"full-loop",**{k:cfg[k] for k in ("provider","model","effort")},"answer_sha256":text_digest(current_answer),"iterations":len(snapshots),"verifier_calls":verifier_count,"forks":fork_count,"completion":completion,"snapshots":snapshots,"last_verifier":verifier_feedback,"artifact_dir":str(base.relative_to(ROOT))}
    append(row); print("FULL_LOOP_DONE "+json.dumps(row,sort_keys=True),flush=True); return row


def parallel(calls: list[tuple[Any,...]], fn: Any, workers: int=3) -> None:
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures=[pool.submit(fn,*args) for args in calls]
        for future in as_completed(futures): future.result()


def main() -> None:
    parser=argparse.ArgumentParser(); parser.add_argument("phase",choices=["preflight","one-pass","full-loop","all"]); args=parser.parse_args()
    load_playmaker_provider_env(); frozen=load_frozen(); calls=[(frozen,qid,cfg) for qid in frozen["questions"] for cfg in frozen["configs"]]
    if args.phase=="preflight":
        for qid in frozen["questions"]: map_request(frozen["questions"][qid])
        assert len(calls)==12 and len(frozen["blind_label_maps"])==4
        print("PREFLIGHT_OK 12 matched pairs; 24 final cells; no model calls")
        return
    if args.phase in ("one-pass","all"): parallel(calls,one_pass)
    if args.phase in ("full-loop","all"): parallel(calls,full_loop)


if __name__=="__main__": main()
