#!/usr/bin/env python3
from __future__ import annotations

import argparse
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile
import threading
import time
from typing import Any

from altbench import providers as altbench_providers
from altbench.contracts import ModelChoice
from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
RUN_ROOT = HERE / "run-v1"
MANIFEST = HERE / "candidate-manifest-v1.jsonl"
JUDGE_MANIFEST = HERE / "judge-manifest-sol-four-way-v1.jsonl"
LOCK = threading.Lock()

def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()

def text_digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()

def append(path: Path, row: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with LOCK:
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(dict(row), sort_keys=True, ensure_ascii=False) + "\n")

def latest(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                row = json.loads(line)
                state[row["cell_key"]] = row
    return state

def load_frozen() -> dict[str, Any]:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    return frozen

def read_record(row: Mapping[str, Any]) -> str:
    path = ROOT / str(row["path"])
    if digest(path) != row["sha256"]:
        raise RuntimeError(f"frozen record changed: {path}")
    return path.read_text(encoding="utf-8")

def retryable(value: str) -> bool:
    text = value.casefold()
    return any(token in text for token in ("connect", "timeout", "timed out", "stdout closed", "429", "502", "503", "504", "temporar", "unavailable", "rate limit", "quota"))

def build_client(choice: ModelChoice, timeout: int) -> Any:
    from playmaker.providers.factory import build_slots
    settings = dict(altbench_providers._provider_settings()[choice.provider])
    settings["reasoning"] = choice.effort
    settings["timeout"] = timeout
    settings = altbench_providers._resolve_selected_provider(settings)
    settings["model"] = choice.model
    slots = build_slots({"providers": {"selected": settings}, "slots": {"extractor": "selected", "runner": "selected", "consensus": []}})
    setattr(slots.runner, "_altbench_supports_json_mode", bool(settings.get("supports_json_mode", True)))
    altbench_providers._preserve_raw_provider_text(slots.runner)
    return altbench_providers.PlayMakerModelClient(slots.runner, choice)

def question_block(frozen: Mapping[str, Any]) -> str:
    q = frozen["question"]
    facts = "\n".join(f"- {item}" for item in q["facts"])
    assumptions = "\n".join(f"- {item}" for item in q["assumptions"])
    return f"QUESTION\n{q['question']}\n\nFIXED FACTS\n{facts}\n\nASSUMPTIONS\n{assumptions}\n\nDECISION REQUESTED\n{q['decision_requested']}"

def initial_messages(frozen: Mapping[str, Any], arm: str) -> list[dict[str, str]]:
    system = read_record(frozen["prompts"]["core"]).rstrip() + "\n\n" + read_record(frozen["prompts"]["loop"]).rstrip()
    if arm == "counterargument":
        system += "\n\n" + read_record(frozen["prompts"]["counterargument"]).rstrip()
    user = f"""Begin iteration 1. You have at least {frozen['minimum_iterations']} and at most {frozen['maximum_iterations']} total iterations. Build the plan and do the single most useful next piece of work. Do not finish before the minimum iteration.

{question_block(frozen)}

SUPPLIED OFFICIAL AUTHORITY
{read_record(frozen['candidate_packet']).rstrip()}"""
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]

def treatment_gate(states: list[Mapping[str, Any]]) -> tuple[bool, list[str]]:
    current = states[-1]
    reasons: list[str] = []
    material_ids = {row["id"] for row in current["conclusions"] if row["material"]}
    challenged = {row["conclusion_id"] for row in current["counterarguments"]}
    if not material_ids:
        reasons.append("no material conclusions recorded")
    if material_ids - challenged:
        reasons.append("material conclusions lack counterarguments: " + ", ".join(sorted(material_ids - challenged)))
    unresolved = list(current["unresolved_action_changing_counterarguments"])
    unresolved += [row["argument"] for row in current["counterarguments"] if row["status"] == "unresolved" and row["changes_product_action"]]
    if unresolved:
        reasons.append("action-changing counterarguments remain unresolved")
    if len(states) < 2 or not all(bool(row["no_new_material_counterarguments"]) and not row["new_material_counterarguments"] for row in states[-2:]):
        reasons.append("two consecutive no-new-material-counterargument passes not complete")
    return not reasons, reasons

def completion_status(frozen: Mapping[str, Any], arm: str, states: list[Mapping[str, Any]]) -> tuple[bool, str, list[str]]:
    iteration = len(states)
    current = states[-1]
    reasons: list[str] = []
    if iteration < frozen["minimum_iterations"]:
        reasons.append(f"minimum {frozen['minimum_iterations']} iterations not reached")
    if current["status"] != "finish":
        reasons.append("model did not request finish")
    if not current["final_answer"].strip():
        reasons.append("final answer is empty")
    if arm == "counterargument":
        passed, treatment_reasons = treatment_gate(states)
        if not passed:
            reasons.extend(treatment_reasons)
    if not reasons:
        return True, "normal_completion", []
    if iteration >= frozen["maximum_iterations"] and current["final_answer"].strip():
        return True, "forced_at_limit", reasons
    return False, "continue", reasons

def continuation_message(frozen: Mapping[str, Any], arm: str, states: list[Mapping[str, Any]], reasons: list[str]) -> str:
    next_iteration = len(states) + 1
    reason_text = "\n".join(f"- {reason}" for reason in reasons) or "- continue the model-chosen plan"
    final_instruction = ""
    if next_iteration == frozen["maximum_iterations"]:
        final_instruction = "This is the final permitted iteration. Return the best complete final answer in `final_answer`, disclose unresolved uncertainty, and set `status` to `finish`."
    treatment = ""
    if arm == "counterargument":
        treatment = "Continue the mandatory adversarial search. A no-new pass counts only when `new_material_counterarguments` is empty and `no_new_material_counterarguments` is true."
    return f"""HOST LOOP STATUS: iteration {len(states)} is preserved. Completion is not yet accepted:
{reason_text}

Begin iteration {next_iteration}. Review the complete prior state, choose the next action that most reduces legal or product-decision risk, do that work, and return the complete updated state. {treatment} {final_instruction}"""

def parse_state(raw: str) -> dict[str, Any]:
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError("loop output is not an object")
    return value

def load_existing_states(cell: str) -> list[dict[str, Any]]:
    rows = latest(MANIFEST)
    states: list[dict[str, Any]] = []
    for iteration in range(1, 21):
        row = rows.get(f"{cell}:iteration:{iteration}")
        if not row or row.get("status") != "state_complete":
            break
        state_path = ROOT / row["artifact_dir"] / "state.json"
        state = json.loads(state_path.read_text(encoding="utf-8"))
        if text_digest(json.dumps(state, sort_keys=True, ensure_ascii=False)) != row["state_sha256"]:
            raise RuntimeError(f"state changed: {cell} iteration {iteration}")
        states.append(state)
    return states

def run_cell(frozen: Mapping[str, Any], effort: str, arm: str) -> dict[str, Any]:
    cell = f"{effort}:{arm}"
    final_key = f"{cell}:final"
    prior_final = latest(MANIFEST).get(final_key)
    if prior_final and prior_final.get("status") in {"answered", "technical_exhausted"}:
        return prior_final
    choice = ModelChoice(provider=frozen["candidate_identity"]["provider"], model=frozen["candidate_identity"]["model"], effort=effort)
    client = build_client(choice, frozen["candidate_timeout_seconds"])
    schema = json.loads(read_record(frozen["loop_schema"]))
    messages = initial_messages(frozen, arm)
    states = load_existing_states(cell)
    for index, prior in enumerate(states, start=1):
        messages.append({"role": "assistant", "content": json.dumps(prior, ensure_ascii=False)})
        accepted, _, reasons = completion_status(frozen, arm, states[:index])
        if not accepted:
            messages.append({"role": "user", "content": continuation_message(frozen, arm, states[:index], reasons)})
    start_iteration = len(states) + 1
    for iteration in range(start_iteration, frozen["maximum_iterations"] + 1):
        key = f"{cell}:iteration:{iteration}"
        input_characters = len(json.dumps(messages, ensure_ascii=False))
        if input_characters > frozen["input_limit_characters"]:
            raise RuntimeError(f"input_too_large: {key} has {input_characters} characters")
        state: dict[str, Any] | None = None
        last_row: dict[str, Any] | None = None
        for attempt in range(1, 4):
            artifact = RUN_ROOT / "candidate" / effort / arm / f"iteration-{iteration}" / f"attempt-{attempt}"
            artifact.mkdir(parents=True, exist_ok=False)
            (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            started = {"cell_key": key, "status": "started", "effort": effort, "arm": arm, "iteration": iteration, "attempt": attempt, "provider": choice.provider, "model": choice.model, "input_characters": input_characters}
            append(MANIFEST, started)
            began = time.monotonic()
            try:
                result = client.call(messages, schema=schema)
                raw = result.text or ""
                (artifact / "raw-output.txt").write_text(raw, encoding="utf-8")
                state = parse_state(raw)
                if iteration == frozen["maximum_iterations"] and not state["final_answer"].strip():
                    raise ValueError("empty final answer at maximum iteration")
                (artifact / "state.json").write_text(json.dumps(state, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
                row = {**started, "status": "state_complete", "state_sha256": text_digest(json.dumps(state, sort_keys=True, ensure_ascii=False)), "model_status": state["status"], "new_counterarguments": len(state["new_material_counterarguments"]), "counterarguments": len(state["counterarguments"]), "open_issues": len(state["open_issues"]), "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
            except Exception as exc:
                error = f"{type(exc).__name__}: {exc}"
                row = {**started, "status": "iteration_error", "error": error, "retryable": retryable(error) or "empty final answer" in error, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
            append(MANIFEST, row)
            print("ITERATION_DONE " + json.dumps(row, sort_keys=True), flush=True)
            last_row = row
            if row["status"] == "state_complete":
                break
            if attempt < 3 and row.get("retryable"):
                time.sleep(2 ** attempt)
                continue
            exhausted = {"cell_key": final_key, "status": "technical_exhausted", "effort": effort, "arm": arm, "failed_iteration": iteration, "last_error": row.get("error"), "artifact_dir": row["artifact_dir"]}
            append(MANIFEST, exhausted)
            return exhausted
        if state is None or last_row is None:
            raise AssertionError("iteration did not produce state")
        states.append(state)
        accepted, finish_kind, reasons = completion_status(frozen, arm, states)
        if accepted:
            final_dir = RUN_ROOT / "candidate" / effort / arm
            (final_dir / "final-answer.md").write_text(state["final_answer"].strip(), encoding="utf-8")
            final = {"cell_key": final_key, "status": "answered", "effort": effort, "arm": arm, "iterations": iteration, "completion": finish_kind, "completion_gate_reasons": reasons, "answer_sha256": text_digest(state["final_answer"].strip()), "words": len(state["final_answer"].split()), "artifact_dir": str(final_dir.relative_to(ROOT))}
            append(MANIFEST, final)
            print("CELL_DONE " + json.dumps(final, sort_keys=True), flush=True)
            return final
        messages.append({"role": "assistant", "content": json.dumps(state, ensure_ascii=False)})
        messages.append({"role": "user", "content": continuation_message(frozen, arm, states, reasons)})
    raise AssertionError("maximum iteration loop did not terminate")

def run_candidates(frozen: Mapping[str, Any]) -> None:
    cells = [(effort, arm) for effort in frozen["efforts"] for arm in frozen["arms"]]
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(run_cell, frozen, effort, arm): (effort, arm) for effort, arm in cells}
        rows = [future.result() for future in as_completed(futures)]
    if len(rows) != 4 or any(row["status"] != "answered" for row in rows):
        raise RuntimeError("not all candidate cells produced final answers")

def answer_for(cell: str) -> str:
    row = latest(MANIFEST)[f"{cell}:final"]
    path = ROOT / row["artifact_dir"] / "final-answer.md"
    answer = path.read_text(encoding="utf-8")
    if text_digest(answer) != row["answer_sha256"]:
        raise RuntimeError(f"final answer changed: {cell}")
    return answer

def judge_schema(frozen: Mapping[str, Any]) -> dict[str, Any]:
    item_ids = frozen["required_item_ids"]
    guard_ids = frozen["critical_guard_ids"]
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    item = {"type": "object", "properties": {"id": {"type": "string", "enum": item_ids}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["id", "status", "explanation"], "additionalProperties": False}
    guard = {"type": "object", "properties": {"id": {"type": "string", "enum": guard_ids}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}}, "required": ["id", "status", "explanation", "exact_answer_text"], "additionalProperties": False}
    profile = {"type": "object", "properties": {"dimensions": {"type": "object", "properties": {name: score for name in frozen["weights"]}, "required": list(frozen["weights"]), "additionalProperties": False}, "required_items": {"type": "array", "items": item, "minItems": len(item_ids), "maxItems": len(item_ids)}, "critical_guards": {"type": "array", "items": guard, "minItems": len(guard_ids), "maxItems": len(guard_ids)}, "material_legal_errors": {"type": "array", "items": {"type": "string"}}, "material_omissions": {"type": "array", "items": {"type": "string"}}, "citation_findings": {"type": "array", "items": {"type": "string"}}, "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}}, "overall_rationale": {"type": "string"}}, "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"], "additionalProperties": False}
    labels = list(frozen["blind_label_map"])
    pair = {"type": "object", "properties": {"candidate_1": {"type": "string", "enum": labels}, "candidate_2": {"type": "string", "enum": labels}, "winner": {"type": "string", "enum": [*labels, "tie"]}, "comparison": {"type": "string"}}, "required": ["candidate_1", "candidate_2", "winner", "comparison"], "additionalProperties": False}
    return {"type": "object", "properties": {"question_id": {"type": "string", "enum": [frozen["question_id"]]}, "candidates": {"type": "object", "properties": {label: profile for label in labels}, "required": labels, "additionalProperties": False}, "ranking": {"type": "array", "items": {"type": "string", "enum": labels}, "minItems": 4, "maxItems": 4}, "overall_winner": {"type": "string", "enum": labels}, "pairwise": {"type": "object", "properties": {"pair_1": pair, "pair_2": pair}, "required": ["pair_1", "pair_2"], "additionalProperties": False}, "overall_comparison": {"type": "string"}}, "required": ["question_id", "candidates", "ranking", "overall_winner", "pairwise", "overall_comparison"], "additionalProperties": False}

def judge_prompt(frozen: Mapping[str, Any]) -> str:
    ref = json.loads(read_record(frozen["reference"]))
    items = []
    for row in ref["items"]:
        line = f"{row['id']}. {row['proposition']}"
        if row.get("boundaries"):
            line += "\nSTATE BOUNDARIES: " + json.dumps(row["boundaries"], ensure_ascii=False)
        items.append(line)
    guards = []
    for row in ref["guards"]:
        line = f"{row['id']}. {row.get('text', row.get('guard', ''))}"
        if row.get("breach"):
            line += "\nBREACH DEFINITION: " + row["breach"]
        guards.append(line)
    candidates = "\n\n".join(f"{label}\n{answer_for(cell)}" for label, cell in frozen["blind_label_map"].items())
    pairs = "\n".join(f"{pair_id}: {labels[0]} versus {labels[1]}" for pair_id, labels in frozen["blind_pairs"].items())
    gaps = "\n".join(f"- {gap}" for gap in ref["source_gaps"])
    return f"""{read_record(frozen['prompts']['judge']).rstrip()}

Score all four candidates independently before ranking or comparing them. Candidate identities are hidden. Do not infer or discuss model, effort, provider, prompt, treatment, experiment, runtime, or token identity. Use only the fixed facts and supplied official authority. Return every frozen item and guard ID exactly once in order for every candidate. Do not reward length. After independent scoring, compare the two neutral pairs listed below and rank all four candidates.

{question_block(frozen)}

SUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY
{read_record(frozen['evaluator_authority']).rstrip()}

PRIVATE SOURCE-GROUNDED REFERENCE
{ref['reference_answer']}

DECLARED SOURCE OR FACT GAPS
{gaps}

PRIVATE REQUIRED ITEMS AND STATE BOUNDARIES
{chr(10).join(items)}

PRIVATE CRITICAL GUARDS
{chr(10).join(guards)}

NEUTRAL PAIRS
{pairs}

CANDIDATES
{candidates}"""

def run_judge(frozen: Mapping[str, Any]) -> dict[str, Any]:
    key = "sol:four-way"
    prior = latest(JUDGE_MANIFEST).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted"}:
        return prior
    prompt = judge_prompt(frozen)
    if len(prompt) > frozen["input_limit_characters"]:
        raise RuntimeError(f"judge input too large: {len(prompt)}")
    for attempt in range(1, 4):
        artifact = RUN_ROOT / "judge" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(judge_schema(frozen), indent=2) + "\n", encoding="utf-8")
        (artifact / "input.txt").write_text(prompt, encoding="utf-8")
        started = {"cell_key": key, "status": "started", "attempt": attempt, **frozen["judge"], "prompt_sha256": text_digest(prompt), "input_characters": len(prompt), "label_map": frozen["blind_label_map"]}
        append(JUDGE_MANIFEST, started)
        command = ["codex", "exec", "--model", frozen["judge"]["model"], "-c", f"model_reasoning_effort=\"{frozen['judge']['effort']}\"", "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix="altbench-counterargument-judge-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}: {completed.stderr[-800:]}")
            value = json.loads(output_path.read_text(encoding="utf-8"))
            profiles: dict[str, Any] = {}
            for label, cell in frozen["blind_label_map"].items():
                profile = dict(value["candidates"][label])
                if [row["id"] for row in profile["required_items"]] != frozen["required_item_ids"]:
                    raise RuntimeError(f"required-item order mismatch: {label}")
                if [row["id"] for row in profile["critical_guards"]] != frozen["critical_guard_ids"]:
                    raise RuntimeError(f"guard order mismatch: {label}")
                profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in frozen["weights"].items()), 3)
                profiles[cell] = profile
            normalized_pairs = {}
            for pair_id, pair in value["pairwise"].items():
                normalized_pairs[pair_id] = {"candidate_1": frozen["blind_label_map"][pair["candidate_1"]], "candidate_2": frozen["blind_label_map"][pair["candidate_2"]], "winner": "tie" if pair["winner"] == "tie" else frozen["blind_label_map"][pair["winner"]], "comparison": pair["comparison"]}
            normalized = {"question_id": frozen["question_id"], "profiles": profiles, "ranking": [frozen["blind_label_map"][label] for label in value["ranking"]], "overall_winner": frozen["blind_label_map"][value["overall_winner"]], "pairwise": normalized_pairs, "overall_comparison": value["overall_comparison"], "label_map": frozen["blind_label_map"]}
            (artifact / "judgment-normalized.json").write_text(json.dumps(normalized, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
            row = {**started, "status": "complete", **normalized, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            row = {**started, "status": "judge_error", "error": error, "retryable": retryable(error) or completed.returncode == 0, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        append(JUDGE_MANIFEST, row)
        print("JUDGE_DONE " + json.dumps(row, sort_keys=True), flush=True)
        if row["status"] == "complete":
            return row
        if attempt < 3 and row.get("retryable"):
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append(JUDGE_MANIFEST, exhausted)
        return exhausted
    raise AssertionError("unreachable")

def preflight(frozen: Mapping[str, Any]) -> None:
    packet = read_record(frozen["candidate_packet"])
    checks = {
        "candidate_identity": frozen["candidate_identity"] == {"provider": "chatgpt", "model": "gpt-5.6-terra"},
        "efforts": frozen["efforts"] == ["medium", "high"],
        "arms": frozen["arms"] == ["adaptive", "counterargument"],
        "iteration_bounds": frozen["minimum_iterations"] == 6 and frozen["maximum_iterations"] == 20,
        "expected_calls": frozen["expected_calls"] == {"candidate_minimum": 24, "candidate_maximum": 80, "judge": 1},
        "judge_identity": frozen["judge"] == {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "four_unique_labels": len(set(frozen["blind_label_map"].values())) == 4,
        "source_gate": all(frozen["preflight"].values()),
        "no_vall_teaching_marker": "Reviewed teaching aids" not in packet,
        "private_ids_absent": not any(item in packet for item in frozen["required_item_ids"] + frozen["critical_guard_ids"]),
    }
    if not all(checks.values()):
        raise RuntimeError(f"preflight failed: {checks}")
    print(json.dumps({"status": "PASS", "checks": checks, "candidate_calls": "24-80", "judge_calls": 1}, indent=2))

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all"), default="all")
    args = parser.parse_args()
    frozen = load_frozen()
    preflight(frozen)
    if args.phase == "check":
        return
    load_playmaker_provider_env()
    if args.phase in {"candidates", "all"}:
        run_candidates(frozen)
    if args.phase in {"judge", "all"}:
        result = run_judge(frozen)
        if result["status"] != "complete":
            raise RuntimeError("judge did not complete")

if __name__ == "__main__":
    main()
