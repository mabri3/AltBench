#!/usr/bin/env python3
"""Run the frozen four-question Luna JIT v24/v19 transfer experiment."""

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
from altbench.jit_branch_map import (
    BranchMapFact,
    BranchMapInput,
    BranchMapSource,
    JitBranchMapCompiler,
    branch_map_schema,
    render_branch_map_handoff,
    render_branch_map_input,
)
from altbench.providers import build_model_client, load_playmaker_provider_env


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
QUESTIONS = ("FC-18", "FC-13", "FC-17", "CX-17")
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}
LOCK = threading.Lock()


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


def append(path: Path, row: Mapping[str, Any]) -> None:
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
        if digest(REPO / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    return frozen


def read_record(row: Mapping[str, Any]) -> str:
    path = REPO / str(row["path"])
    if digest(path) != row["sha256"]:
        raise RuntimeError(f"frozen record changed: {path}")
    return path.read_text(encoding="utf-8")


def question_block(frozen: Mapping[str, Any], qid: str) -> str:
    item = frozen["questions"][qid]
    facts = "\n".join(f"- {fact}" for fact in item["fixed_facts"])
    return f"QUESTION\n{item['matter']}\n\nFIXED FACTS\n{facts}\n\nDECISION REQUESTED\n{item['decision_requested']}"


def request_for(frozen: Mapping[str, Any], qid: str) -> BranchMapInput:
    item = frozen["questions"][qid]
    sources = tuple(
        BranchMapSource(
            id=row["id"], law_family=row["law_family"], authority_type=row["authority_type"],
            citation=row["citation"], locator=row["locator"], text=read_record(row),
        )
        for row in frozen["map_sources"][qid]
    )
    return BranchMapInput(
        question=item["matter"] + " " + item["decision_requested"],
        facts=tuple(BranchMapFact(id=f"F{index}", text=fact) for index, fact in enumerate(item["fixed_facts"], 1)),
        sources=sources,
        source_boundary="Use only these frozen clean official sections. Do not apply law outside them.",
    )


def parallel(calls: list[tuple[Any, ...]], function: Any) -> list[Any]:
    results = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(function, *args): args for args in calls}
        for future in as_completed(futures):
            results.append(future.result())
    return results


def retryable(exc: Exception) -> bool:
    value = f"{type(exc).__name__}: {exc}".casefold()
    return any(token in value for token in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit", "quota"))


def ensure_input_size(frozen: Mapping[str, Any], label: str, value: Any) -> None:
    characters = len(json.dumps(value, ensure_ascii=False)) if not isinstance(value, str) else len(value)
    limit = int(frozen["input_limit_characters"])
    if characters > limit:
        raise RuntimeError(f"input_too_large: {label} has {characters} characters; provider limit is {limit}")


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


def call_answer(frozen: Mapping[str, Any], qid: str, stage: str, messages: list[dict[str, str]]) -> dict[str, Any]:
    manifest = HERE / "candidate-manifest-luna-v1.jsonl"
    key = f"luna:{qid}:{stage}"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"answered", "technical_exhausted"}:
        return prior
    schema = json.loads(read_record(frozen["prompts"]["answer_schema"]))
    ensure_input_size(frozen, f"{qid}:{stage}", messages)
    for attempt in range(1, 4):
        artifact = HERE / "run-v1/luna" / qid / stage / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        started = {"cell_key": key, "status": "started", "question": qid, "stage": stage, "attempt": attempt, **frozen["candidate"]}
        append(manifest, started)
        began = time.monotonic()
        try:
            client = build_model_client(ModelChoice(**frozen["candidate"]))
            result = client.call(messages, schema=schema)
            raw = result.text or ""
            (artifact / "raw-output.txt").write_text(raw, encoding="utf-8")
            answer, schema_valid, errors = parse_answer(raw)
            if answer:
                (artifact / "answer.md").write_text(answer, encoding="utf-8")
            row = {**started, "status": "answered" if answer else "empty_output", "answer_sha256": text_digest(answer) if answer else None, "words": len(answer.split()) if answer else 0, "characters": len(answer) if answer else 0, "schema_valid": schema_valid, "parse_errors": errors, "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(REPO))}
        except Exception as exc:
            row = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable": retryable(exc), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(REPO))}
        append(manifest, row)
        print(stage.upper() + "_DONE " + json.dumps(row, sort_keys=True), flush=True)
        if row["status"] == "answered":
            return row
        if (row["status"] == "empty_output" or row.get("retryable")) and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def run_draft(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    user = f"{read_record(frozen['prompts']['draft']).rstrip()}\n\n{question_block(frozen, qid)}\n\nReturn the complete draft in `answer`."
    return call_answer(frozen, qid, "draft", [{"role": "system", "content": read_record(frozen["prompts"]["core"]).rstrip()}, {"role": "user", "content": user}])


def run_map(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    manifest = HERE / "candidate-manifest-luna-v1.jsonl"
    key = f"luna:{qid}:map"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"compiled", "invalid_map", "technical_exhausted"}:
        return prior
    request = request_for(frozen, qid)
    prompt = read_record(frozen["prompts"]["map"])
    messages = [{"role": "system", "content": prompt.strip()}, {"role": "user", "content": render_branch_map_input(request)}]
    ensure_input_size(frozen, f"{qid}:map", messages)
    for attempt in range(1, 4):
        artifact = HERE / "run-v1/luna" / qid / "map" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (artifact / "schema.json").write_text(json.dumps(branch_map_schema(), indent=2) + "\n", encoding="utf-8")
        started = {"cell_key": key, "status": "started", "question": qid, "stage": "map", "attempt": attempt, **frozen["candidate"]}
        append(manifest, started)
        began = time.monotonic()
        try:
            result = JitBranchMapCompiler(build_model_client(ModelChoice(**frozen["candidate"])), prompt).compile(request)
            (artifact / "raw-output.txt").write_text(result.raw_output, encoding="utf-8")
            if result.map is not None:
                (artifact / "branch-map.json").write_text(json.dumps(result.map, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            status = "compiled" if result.valid else ("invalid_map" if result.raw_output.strip() else "empty_output")
            row = {**started, "status": status, "map_valid": result.valid, "validation_errors": list(result.validation_errors), "reference_warnings": list(result.reference_warnings), "diagnostics": list(result.model_diagnostics), "metrics": dict(result.metrics), "words": len(result.raw_output.split()), "characters": len(result.raw_output), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(REPO))}
        except Exception as exc:
            row = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable": retryable(exc), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(REPO))}
        append(manifest, row)
        print("MAP_DONE " + json.dumps(row, sort_keys=True), flush=True)
        if row["status"] in {"compiled", "invalid_map"}:
            return row
        if (row["status"] == "empty_output" or row.get("retryable")) and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def map_handoff(row: Mapping[str, Any]) -> str:
    artifact = REPO / row["artifact_dir"]
    map_path, raw_path = artifact / "branch-map.json", artifact / "raw-output.txt"
    value = json.loads(map_path.read_text(encoding="utf-8")) if map_path.exists() else None
    raw = raw_path.read_text(encoding="utf-8") if raw_path.exists() else ""
    diagnostics = tuple(row.get("validation_errors", ())) + tuple(row.get("reference_warnings", ()))
    return render_branch_map_handoff(value, raw, diagnostics)


def run_revision(frozen: Mapping[str, Any], qid: str, draft_row: Mapping[str, Any], map_row: Mapping[str, Any]) -> dict[str, Any]:
    draft = (REPO / draft_row["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
    user = f"""{read_record(frozen['prompts']['revision']).rstrip()}

{question_block(frozen, qid)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT JIT BRANCH MAP
{map_handoff(map_row)}

CANDIDATE PACKET
{read_record(frozen['packets'][qid]).rstrip()}

Return the complete final answer in `answer`."""
    return call_answer(frozen, qid, "revision", [{"role": "system", "content": read_record(frozen["prompts"]["core"]).rstrip()}, {"role": "user", "content": user}])


def score_schema(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    score = {"type": "object", "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"], "additionalProperties": False}
    item = {"type": "object", "properties": {"id": {"type": "string", "enum": frozen["required_item_ids"][qid]}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["id", "status", "explanation"], "additionalProperties": False}
    guard = {"type": "object", "properties": {"id": {"type": "string", "enum": frozen["critical_guard_ids"][qid]}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}}, "required": ["id", "status", "explanation", "exact_answer_text"], "additionalProperties": False}
    profile = {"type": "object", "properties": {"dimensions": {"type": "object", "properties": {name: score for name in WEIGHTS}, "required": list(WEIGHTS), "additionalProperties": False}, "required_items": {"type": "array", "items": item, "minItems": len(frozen["required_item_ids"][qid]), "maxItems": len(frozen["required_item_ids"][qid])}, "critical_guards": {"type": "array", "items": guard, "minItems": len(frozen["critical_guard_ids"][qid]), "maxItems": len(frozen["critical_guard_ids"][qid])}, "material_legal_errors": {"type": "array", "items": {"type": "string"}}, "material_omissions": {"type": "array", "items": {"type": "string"}}, "citation_findings": {"type": "array", "items": {"type": "string"}}, "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}}, "overall_rationale": {"type": "string"}}, "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"], "additionalProperties": False}
    return {"type": "object", "properties": {"question_id": {"type": "string", "enum": [qid]}, "candidate": profile}, "required": ["question_id", "candidate"], "additionalProperties": False}


def judge_prompt(frozen: Mapping[str, Any], qid: str, answer: str) -> str:
    required = "\n".join(f"{row['id']}. {row['proposition']}" for row in frozen["required_items"][qid])
    guards = "\n".join(f"{row['id']}. {row['text']}" for row in frozen["critical_guards"][qid])
    return f"""{read_record(frozen['prompts']['judge_rubric']).rstrip()}

{question_block(frozen, qid)}

SUPPLIED CLEAN OFFICIAL AUTHORITY
{read_record(frozen['packets'][qid]).rstrip()}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATE A
{answer}"""


def run_judge(frozen: Mapping[str, Any], qid: str, revision_row: Mapping[str, Any]) -> dict[str, Any]:
    manifest = HERE / "judge-manifest-sol-v1.jsonl"
    key = f"sol:{qid}:judge"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted", "malformed_usable"}:
        return prior
    answer = (REPO / revision_row["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
    prompt = judge_prompt(frozen, qid, answer)
    ensure_input_size(frozen, f"{qid}:judge", prompt)
    for attempt in range(1, 4):
        artifact = HERE / "run-v1/judge" / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path, output_path = artifact / "schema.json", artifact / "output.json"
        schema_path.write_text(json.dumps(score_schema(frozen, qid), indent=2) + "\n", encoding="utf-8")
        (artifact / "input.txt").write_text(prompt, encoding="utf-8")
        started = {"cell_key": key, "status": "started", "question": qid, "stage": "judge", "attempt": attempt, "neutral_label": "Candidate A", "answer_sha256": text_digest(answer), "prompt_sha256": text_digest(prompt), **frozen["judge"]}
        append(manifest, started)
        command = ["codex", "exec", "--model", frozen["judge"]["model"], "-c", f'model_reasoning_effort="{frozen["judge"]["effort"]}"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix=f"altbench-jit-new-{qid.lower()}-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        latency = round((time.monotonic() - began) * 1000, 3)
        output = output_path.read_text(encoding="utf-8") if output_path.exists() else ""
        if completed.returncode == 0 and output.strip():
            try:
                profile = json.loads(output)["candidate"]
                item_ids = [row["id"] for row in profile["required_items"]]
                guard_ids = [row["id"] for row in profile["critical_guards"]]
                if item_ids != frozen["required_item_ids"][qid] or guard_ids != frozen["critical_guard_ids"][qid]:
                    raise ValueError("judge control IDs or order changed")
                aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
                row = {**started, "status": "complete", "aggregate": aggregate, "profile": profile, "latency_ms": latency, "returncode": completed.returncode, "artifact_dir": str(artifact.relative_to(REPO))}
            except Exception as exc:
                row = {**started, "status": "malformed_usable", "error": f"{type(exc).__name__}: {exc}", "latency_ms": latency, "returncode": completed.returncode, "artifact_dir": str(artifact.relative_to(REPO))}
            append(manifest, row)
            print("JUDGE_DONE " + json.dumps(row, sort_keys=True), flush=True)
            return row
        error = completed.stderr[-1500:]
        retry = completed.returncode != 0 and any(token in error.casefold() for token in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit", "quota"))
        row = {**started, "status": "judge_error", "returncode": completed.returncode, "error": error, "retryable": retry, "latency_ms": latency, "artifact_dir": str(artifact.relative_to(REPO))}
        append(manifest, row)
        if (not output.strip() or retry) and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def candidates(frozen: Mapping[str, Any]) -> None:
    drafts = parallel([(frozen, qid) for qid in QUESTIONS], run_draft)
    draft_by_id = {row["question"]: row for row in drafts}
    if any(draft_by_id[qid]["status"] != "answered" for qid in QUESTIONS):
        raise RuntimeError("draft wave incomplete")
    maps = parallel([(frozen, qid) for qid in QUESTIONS], run_map)
    map_by_id = {row["question"]: row for row in maps}
    if any(map_by_id[qid]["status"] not in {"compiled", "invalid_map"} for qid in QUESTIONS):
        raise RuntimeError("map wave incomplete")
    revisions = parallel([(frozen, qid, draft_by_id[qid], map_by_id[qid]) for qid in QUESTIONS], run_revision)
    if any(row["status"] != "answered" for row in revisions):
        raise RuntimeError("revision wave incomplete")


def judges(frozen: Mapping[str, Any]) -> None:
    records = latest(HERE / "candidate-manifest-luna-v1.jsonl")
    calls = []
    for qid in QUESTIONS:
        row = records.get(f"luna:{qid}:revision")
        if not row or row.get("status") != "answered":
            raise RuntimeError(f"missing frozen answer: {qid}")
        calls.append((frozen, qid, row))
    results = parallel(calls, run_judge)
    if any(row["status"] != "complete" for row in results):
        raise RuntimeError("judge wave incomplete")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("check", "candidates", "judge", "all"))
    args = parser.parse_args()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=REPO, check=True)
        return
    frozen = load_frozen()
    load_playmaker_provider_env()
    if args.phase in {"candidates", "all"}:
        candidates(frozen)
    if args.phase in {"judge", "all"}:
        judges(frozen)


if __name__ == "__main__":
    main()
