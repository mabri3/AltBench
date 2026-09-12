#!/usr/bin/env python3
"""Run the frozen Luna Max comparison against exact stored Medium finals."""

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

from altbench.contracts import ModelChoice
from altbench import providers as altbench_providers
from altbench.providers import load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
RUN_ROOT = HERE / "run-v1"
LOCK = threading.Lock()
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}


def build_candidate_client(choice: ModelChoice) -> Any:
    """Use the existing ChatGPT adapter while passing the catalog-supported Max effort.

    AltBench's current selector allowlist stops at xhigh. This experiment does
    not change application configuration; it reuses the same provider factory
    and transport with only the reasoning value changed to max.
    """
    from playmaker.providers.factory import build_slots

    if choice != ModelChoice(provider="chatgpt", model="gpt-5.6-luna", effort="max"):
        raise ValueError("this experiment permits only Luna Max")
    settings = dict(altbench_providers._provider_settings()[choice.provider])
    settings["reasoning"] = choice.effort
    settings["timeout"] = 1200
    settings = altbench_providers._resolve_selected_provider(settings)
    settings["model"] = choice.model
    slots = build_slots({"providers": {"selected": settings}, "slots": {"extractor": "selected", "runner": "selected", "consensus": []}})
    setattr(slots.runner, "_altbench_supports_json_mode", bool(settings.get("supports_json_mode", True)))
    altbench_providers._preserve_raw_provider_text(slots.runner)
    return altbench_providers.PlayMakerModelClient(slots.runner, choice)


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


def question_block(frozen: Mapping[str, Any], qid: str) -> str:
    item = frozen["questions"][qid]
    facts = "\n".join(f"- {fact}" for fact in item["fixed_facts"])
    return f"QUESTION\n{item['matter']}\n\nFIXED FACTS\n{facts}\n\nDECISION REQUESTED\n{item['decision_requested']}"


def parse_answer(raw: str) -> tuple[str | None, bool, list[str]]:
    errors: list[str] = []
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        value = None
        errors.append(f"invalid JSON: {exc}")
    answer = value.get("answer") if isinstance(value, Mapping) else None
    if isinstance(answer, str) and answer.strip():
        return answer.strip(), not errors, errors
    if raw.strip():
        errors.append("missing answer wrapper; preserved non-empty raw output")
        return raw.strip(), False, errors
    return None, False, errors


def retryable(value: str) -> bool:
    text = value.casefold()
    return any(token in text for token in ("connect", "timeout", "timed out", "stdout closed", "429", "502", "503", "504", "temporar", "unavailable", "rate limit", "quota"))


def candidate_manifest() -> Path:
    return HERE / "candidate-manifest-luna-max-v1.jsonl"


def answer_from(row: Mapping[str, Any]) -> str:
    if row.get("status") != "answered":
        raise RuntimeError(f"answer unavailable: {row.get('cell_key')}")
    path = ROOT / str(row["artifact_dir"]) / "answer.md"
    value = path.read_text(encoding="utf-8")
    if text_digest(value) != row["answer_sha256"]:
        raise RuntimeError(f"answer changed: {row.get('cell_key')}")
    return value


def call_answer(frozen: Mapping[str, Any], qid: str, stage: str, messages: list[dict[str, str]]) -> dict[str, Any]:
    manifest = candidate_manifest()
    key = f"luna:{qid}:{stage}"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"answered", "technical_exhausted"}:
        return prior
    schema = json.loads(read_record(frozen["prompts"]["answer_schema"]))
    input_characters = len(json.dumps(messages, ensure_ascii=False))
    if input_characters > frozen["input_limit_characters"]:
        raise RuntimeError(f"input_too_large: {key} has {input_characters} characters")
    client = build_candidate_client(ModelChoice(**frozen["candidate"]))
    for attempt in range(1, 4):
        artifact = RUN_ROOT / "luna" / qid / stage / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        started = {"cell_key": key, "status": "started", "question": qid, "stage": stage, "attempt": attempt, **frozen["candidate"], "input_characters": input_characters}
        append(manifest, started)
        began = time.monotonic()
        try:
            result = client.call(messages, schema=schema)
            raw = result.text or ""
            (artifact / "raw-output.txt").write_text(raw, encoding="utf-8")
            answer, schema_valid, errors = parse_answer(raw)
            if answer:
                (artifact / "answer.md").write_text(answer, encoding="utf-8")
            row = {
                **started,
                "status": "answered" if answer else "empty_output",
                "answer_sha256": text_digest(answer) if answer else None,
                "words": len(answer.split()) if answer else 0,
                "characters": len(answer) if answer else 0,
                "schema_valid": schema_valid,
                "parse_errors": errors,
                "metrics": dict(result.metrics),
                "diagnostics": list(result.diagnostics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            row = {**started, "status": "provider_error", "error": error, "retryable": retryable(error), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        append(manifest, row)
        print("CANDIDATE_DONE " + json.dumps(row, sort_keys=True), flush=True)
        if row["status"] == "answered":
            return row
        if attempt < 3 and (row["status"] == "empty_output" or row.get("retryable")):
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def verifier_messages(frozen: Mapping[str, Any], qid: str) -> list[dict[str, str]]:
    draft = read_record(frozen["drafts"][qid])
    user = f"""{read_record(frozen['prompts']['verifier']).rstrip()}

{question_block(frozen, qid)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

CANDIDATE PACKET
{read_record(frozen['packets'][qid]).rstrip()}

Return the complete issue ledger in `answer`."""
    return [{"role": "system", "content": read_record(frozen["prompts"]["core"]).rstrip()}, {"role": "user", "content": user}]


def revision_messages(frozen: Mapping[str, Any], qid: str, ledger: str) -> list[dict[str, str]]:
    draft = read_record(frozen["drafts"][qid])
    user = f"""{read_record(frozen['prompts']['revision']).rstrip()}

{question_block(frozen, qid)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT VERIFIER LEDGER
{ledger}

CANDIDATE PACKET
{read_record(frozen['packets'][qid]).rstrip()}

Return the complete final answer in `answer`."""
    return [{"role": "system", "content": read_record(frozen["prompts"]["core"]).rstrip()}, {"role": "user", "content": user}]


def parallel_qids(qids: list[str], function: Any, workers: int) -> list[dict[str, Any]]:
    rows = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(function, qid): qid for qid in qids}
        for future in as_completed(futures):
            rows.append(future.result())
    return rows


def run_candidates(frozen: Mapping[str, Any]) -> None:
    qids = list(frozen["question_ids"])
    verifiers = parallel_qids(qids, lambda qid: call_answer(frozen, qid, "verifier", verifier_messages(frozen, qid)), 2)
    verifier_by_id = {row["question"]: row for row in verifiers}
    eligible = [qid for qid in qids if verifier_by_id[qid]["status"] == "answered"]
    revisions = parallel_qids(eligible, lambda qid: call_answer(frozen, qid, "revision", revision_messages(frozen, qid, answer_from(verifier_by_id[qid]))), 2)
    if len(revisions) != len(qids) or any(row["status"] != "answered" for row in revisions):
        raise RuntimeError("candidate wave did not produce all ten final answers")


def judge_schema(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    item_ids = frozen["required_item_ids"][qid]
    guard_ids = frozen["critical_guard_ids"][qid]
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    item = {"type": "object", "properties": {"id": {"type": "string", "enum": item_ids}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["id", "status", "explanation"], "additionalProperties": False}
    guard = {"type": "object", "properties": {"id": {"type": "string", "enum": guard_ids}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}}, "required": ["id", "status", "explanation", "exact_answer_text"], "additionalProperties": False}
    profile = {"type": "object", "properties": {"dimensions": {"type": "object", "properties": {name: score for name in WEIGHTS}, "required": list(WEIGHTS), "additionalProperties": False}, "required_items": {"type": "array", "items": item, "minItems": len(item_ids), "maxItems": len(item_ids)}, "critical_guards": {"type": "array", "items": guard, "minItems": len(guard_ids), "maxItems": len(guard_ids)}, "material_legal_errors": {"type": "array", "items": {"type": "string"}}, "material_omissions": {"type": "array", "items": {"type": "string"}}, "citation_findings": {"type": "array", "items": {"type": "string"}}, "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}}, "overall_rationale": {"type": "string"}}, "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"], "additionalProperties": False}
    labels = ["Candidate A", "Candidate B"]
    return {
        "type": "object",
        "properties": {
            "question_id": {"type": "string", "enum": [qid]},
            "candidates": {"type": "object", "properties": {label: profile for label in labels}, "required": labels, "additionalProperties": False},
            "preference": {"type": "string", "enum": [*labels, "tie"]},
            "ranking": {"type": "array", "items": {"type": "string", "enum": labels}, "minItems": 2, "maxItems": 2},
            "comparison": {"type": "string"},
        },
        "required": ["question_id", "candidates", "preference", "ranking", "comparison"],
        "additionalProperties": False,
    }


def judge_prompt(frozen: Mapping[str, Any], qid: str, medium_answer: str, max_answer: str) -> tuple[str, dict[str, str]]:
    reference = json.loads(read_record(frozen["references"][qid]))
    items = []
    for row in reference["items"]:
        line = f"{row['id']}. {row['proposition']}"
        if row.get("boundaries"):
            line += "\nSTATE BOUNDARIES: " + json.dumps(row["boundaries"], ensure_ascii=False)
        items.append(line)
    guards = []
    for row in reference["guards"]:
        line = f"{row['id']}. {row.get('text', row.get('guard', ''))}"
        if row.get("breach"):
            line += f"\nBREACH DEFINITION: {row['breach']}"
        guards.append(line)
    gaps = "\n".join(f"- {gap}" for gap in reference["source_gaps"])
    max_label = frozen["labels"][qid]["max_label"]
    medium_label = "Candidate B" if max_label == "Candidate A" else "Candidate A"
    mapping = {max_label: "max", medium_label: "medium"}
    answers = {max_label: max_answer, medium_label: medium_answer}
    candidates = "\n\n".join(f"{label}\n{answers[label]}" for label in ("Candidate A", "Candidate B"))
    prompt = f"""{read_record(frozen['prompts']['judge_rubric']).rstrip()}

Score Candidate A and Candidate B independently before comparing them. Candidate identities are hidden. Do not infer or discuss model, effort, provider, prompt, treatment, experiment, runtime, or token identity. Use only the fixed facts and supplied official authority. The private reference is a source-grounded draft, not legal truth. Do not penalize a candidate for refusing to invent information listed as a source gap. For each candidate, return every frozen item and guard ID exactly once in the supplied order. Do not reward length.

{question_block(frozen, qid)}

SUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY
{read_record(frozen['evaluator_authority']).rstrip()}

PRIVATE SOURCE-GROUNDED REFERENCE
{reference['reference_answer']}

DECLARED SOURCE OR FACT GAPS
{gaps}

PRIVATE REQUIRED ITEMS AND STATE BOUNDARIES
{chr(10).join(items)}

PRIVATE CRITICAL GUARDS
{chr(10).join(guards)}

CANDIDATES
{candidates}"""
    return prompt, mapping


def control_answer(frozen: Mapping[str, Any], qid: str) -> str:
    return read_record(frozen["control_answers"][qid])


def normalize_judgment(frozen: Mapping[str, Any], qid: str, value: Mapping[str, Any], mapping: Mapping[str, str]) -> dict[str, Any]:
    reverse = {label: arm for label, arm in mapping.items()}
    profiles: dict[str, Any] = {}
    for label, arm in mapping.items():
        profile = dict(value["candidates"][label])
        if [row["id"] for row in profile["required_items"]] != frozen["required_item_ids"][qid]:
            raise RuntimeError(f"required-item order mismatch: {qid} {label}")
        if [row["id"] for row in profile["critical_guards"]] != frozen["critical_guard_ids"][qid]:
            raise RuntimeError(f"critical-guard order mismatch: {qid} {label}")
        profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
        profiles[arm] = profile
    return {
        "question_id": qid,
        "profiles": profiles,
        "preference": value["preference"] if value["preference"] == "tie" else reverse[value["preference"]],
        "ranking": [reverse[label] for label in value["ranking"]],
        "comparison": value["comparison"],
        "label_map": dict(mapping),
    }


def run_one_judge(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    manifest = HERE / "judge-manifest-sol-paired-v1.jsonl"
    key = f"sol:{qid}:paired"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted"}:
        return prior
    candidate = latest(candidate_manifest())[f"luna:{qid}:revision"]
    if candidate.get("status") != "answered":
        raise RuntimeError(f"final answer missing: {qid}")
    max_answer = answer_from(candidate)
    medium_answer = control_answer(frozen, qid)
    prompt, mapping = judge_prompt(frozen, qid, medium_answer, max_answer)
    if len(prompt) > frozen["input_limit_characters"]:
        raise RuntimeError(f"judge input too large: {qid}")
    for attempt in range(1, 4):
        artifact = RUN_ROOT / "judge" / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(judge_schema(frozen, qid), indent=2) + "\n", encoding="utf-8")
        (artifact / "input.txt").write_text(prompt, encoding="utf-8")
        started = {"cell_key": key, "status": "started", "question": qid, "attempt": attempt, **frozen["judge"], "medium_answer_sha256": text_digest(medium_answer), "max_answer_sha256": text_digest(max_answer), "label_map": mapping, "prompt_sha256": text_digest(prompt), "input_characters": len(prompt)}
        append(manifest, started)
        command = ["codex", "exec", "--model", frozen["judge"]["model"], "-c", f"model_reasoning_effort=\"{frozen['judge']['effort']}\"", "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix="altbench-w1c-vall-judge-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}: {completed.stderr[-800:]}")
            value = json.loads(output_path.read_text(encoding="utf-8"))
            if value["question_id"] != qid:
                raise RuntimeError("judge identity mismatch")
            normalized = normalize_judgment(frozen, qid, value, mapping)
            normalized_path = artifact / "judgment-normalized.json"
            normalized_path.write_text(json.dumps(normalized, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
            row = {**started, "status": "complete", "profiles": normalized["profiles"], "preference": normalized["preference"], "ranking": normalized["ranking"], "comparison": normalized["comparison"], "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            row = {**started, "status": "judge_error", "error": error, "retryable": retryable(error) or completed.returncode == 0, "returncode": completed.returncode, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        append(manifest, row)
        print("JUDGE_DONE " + json.dumps(row, sort_keys=True), flush=True)
        if row["status"] == "complete":
            return row
        if attempt < 3 and row.get("retryable"):
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def run_judges(frozen: Mapping[str, Any]) -> None:
    rows = parallel_qids(list(frozen["question_ids"]), lambda qid: run_one_judge(frozen, qid), 4)
    if len(rows) != len(frozen["question_ids"]) or any(row["status"] != "complete" for row in rows):
        raise RuntimeError("judge wave did not complete all ten cells")


def preflight(frozen: Mapping[str, Any]) -> None:
    checks = {
        "candidate_identity": frozen["candidate"] == {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "max"},
        "judge_identity": frozen["judge"] == {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "question_count": len(frozen["question_ids"]) == 10,
        "candidate_calls": frozen["expected_calls"]["max_candidate"] == 20,
        "judge_calls": frozen["expected_calls"]["paired_judge"] == 10,
        "label_balance": frozen["blind_label_balance"] == {"max_as_candidate_a": 5, "max_as_candidate_b": 5},
        "packet_preflight": frozen["preflight"]["source_coverage_passed"] and frozen["preflight"]["candidate_evaluator_separation_passed"],
    }
    if not all(checks.values()):
        raise RuntimeError(f"preflight failed: {checks}")
    print(json.dumps({"status": "PASS", "checks": checks, "expected_successful_calls": 30}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judges", "all"), default="all")
    args = parser.parse_args()
    frozen = load_frozen()
    preflight(frozen)
    if args.phase == "check":
        return
    load_playmaker_provider_env()
    if args.phase in {"candidates", "all"}:
        run_candidates(frozen)
    if args.phase in {"judges", "all"}:
        run_judges(frozen)


if __name__ == "__main__":
    main()
