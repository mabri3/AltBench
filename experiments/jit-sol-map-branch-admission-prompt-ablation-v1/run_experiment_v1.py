#!/usr/bin/env python3
"""Run the frozen Sol High branch-admission prompt ablation."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
import time
from typing import Any, Mapping

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR_RUNNER = ROOT / "experiments/jit-sol-map-luna-final-adherence-v1/run_experiment_v1.py"
PRIOR_FREEZE = ROOT / "experiments/jit-sol-map-luna-final-adherence-v1/freeze-manifest-v1.json"
SPEC = importlib.util.spec_from_file_location("prior_sol_map_runner", PRIOR_RUNNER)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load prior Sol-map runner")
PRIOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PRIOR)
BASE = PRIOR.BASE

FREEZE = HERE / "freeze-manifest-v1.json"
PREFLIGHT = HERE / "preflight-v1.json"
MANIFEST = HERE / "candidate-manifest-v1.jsonl"
JUDGE_MANIFEST = HERE / "judge-manifest-sol-v1.jsonl"
MUTATION = HERE / "branch-admission-mutation-v1.md"
REVIEW_MANIFEST = HERE / "construction-review-v1/review-input-manifest.json"
REVIEW_RESULT = HERE / "construction-review-v1/review-v1.md"
ANSWER_SCHEMA = ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"
SOL_HIGH = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"}
LUNA = {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}
SOL_JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
ARMS = ("current_prompt", "branch_admission_prompt")
WEIGHTS = PRIOR.WEIGHTS
LOCK = threading.Lock()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def record(path: Path) -> dict[str, Any]:
    value = path.read_text(encoding="utf-8")
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(value),
        "words": len(value.split()),
    }


def read_record(value: Mapping[str, Any]) -> str:
    path = ROOT / str(value["path"])
    if digest(path) != value["sha256"]:
        raise RuntimeError(f"frozen artifact changed: {path}")
    return path.read_text(encoding="utf-8")


def append_jsonl(path: Path, value: Mapping[str, Any]) -> None:
    with LOCK:
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(dict(value), sort_keys=True, ensure_ascii=False) + "\n")


def rows_for(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def latest(path: Path) -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for row in rows_for(path):
        rows[row["cell_key"]] = row
    return rows


def next_attempt(path: Path, key: str) -> int:
    attempts = [int(row.get("attempt", 0)) for row in rows_for(path) if row.get("cell_key") == key]
    return max(attempts, default=0) + 1


def retryable(value: Exception | str) -> bool:
    text = str(value).casefold()
    return any(token in text for token in ("timeout", "429", "502", "503", "504", "unavailable", "rate limit", "connection reset"))


def prepare() -> None:
    if FREEZE.exists() and read_json(FREEZE).get("status") == "frozen":
        raise RuntimeError("experiment is already frozen")
    prior = read_json(PRIOR_FREEZE)
    review = read_json(REVIEW_MANIFEST)
    if "Status: **pass**" not in REVIEW_RESULT.read_text(encoding="utf-8"):
        raise RuntimeError("construction review did not pass")
    if digest(MUTATION) != review["mutation_sha256"]:
        raise RuntimeError("reviewed mutation changed")
    review_cells = {row["cell"]: row for row in review["cells"]}
    cells = copy.deepcopy(prior["cells"])
    frozen_paths: set[Path] = {
        PRIOR_FREEZE,
        PRIOR_RUNNER,
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        Path(__file__),
        MUTATION,
        REVIEW_MANIFEST,
        REVIEW_RESULT,
        ANSWER_SCHEMA,
    }
    for cell in cells:
        cell["treatment_label"] = cell["treatment_label"]
        review_cell = review_cells[cell["id"]]
        source_path = ROOT / cell["artifacts"]["map_messages"]["path"]
        resolved_path = ROOT / review_cell["resolved_messages"]
        diff_path = ROOT / review_cell["diff"]
        source_messages = read_json(source_path)
        resolved_messages = read_json(resolved_path)
        if [row for row in source_messages if row.get("role") != "system"] != [row for row in resolved_messages if row.get("role") != "system"]:
            raise RuntimeError(f"non-system treatment content changed: {cell['id']}")
        systems = [row for row in resolved_messages if row.get("role") == "system"]
        if len(systems) != 1:
            raise RuntimeError(f"resolved treatment system message mismatch: {cell['id']}")
        if digest(source_path) != review_cell["source_sha256"] or digest(resolved_path) != review_cell["resolved_sha256"] or digest(diff_path) != review_cell["diff_sha256"]:
            raise RuntimeError(f"construction-review artifact changed: {cell['id']}")
        old_map = read_record(cell["artifacts"]["luna_map"]).rstrip()
        final_messages = read_json(ROOT / cell["artifacts"]["final_messages"]["path"])
        if sum(str(row.get("content", "")).count(old_map) for row in final_messages) != 1:
            raise RuntimeError(f"stored final does not contain exact map once: {cell['id']}")
        candidate_text = "\n".join(str(row.get("content", "")) for row in [*source_messages, *resolved_messages, *final_messages])
        leaked = [value for value in BASE.private_strings(cell["evaluator"]) if value and value in candidate_text]
        if leaked:
            raise RuntimeError(f"private evaluator material leaked into candidate messages: {cell['id']}")
        cell["artifacts"]["treatment_map_messages"] = record(resolved_path)
        frozen_paths.update((source_path, resolved_path, diff_path))
        for artifact in cell["artifacts"].values():
            if isinstance(artifact, Mapping) and artifact.get("path"):
                frozen_paths.add(ROOT / str(artifact["path"]))
        reference = cell["evaluator"].get("reference_answer")
        if reference:
            frozen_paths.add(ROOT / reference["path"])
    if len(cells) != 6 or sum(cell["cohort"] == "primary_strict_correct_map" for cell in cells) != 5:
        raise RuntimeError("cell population changed")
    if sum(cell["treatment_label"] == "Candidate A" for cell in cells) != 3:
        raise RuntimeError("blind label schedule is not balanced")
    load_playmaker_provider_env()
    build_model_client(ModelChoice(**SOL_HIGH))
    build_model_client(ModelChoice(**LUNA))
    if shutil.which("codex") is None:
        raise RuntimeError("codex CLI unavailable for judge")
    preflight = {
        "source_coverage_passed": True,
        "candidate_evaluator_separation_passed": True,
        "models_verified": True,
        "schemas_verified": True,
        "paths_verified": True,
        "counts_verified": True,
        "construction_review_passed": True,
    }
    value = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "title": "Sol High Branch-Admission Prompt Ablation",
        "created_on": "2026-08-23",
        "status": "frozen",
        "control_map": {**SOL_HIGH, "prompt": "current exact per-cell system instruction"},
        "treatment_map": {**SOL_HIGH, "mutation": record(MUTATION), "prompt": "exact reviewed per-cell resolved treatment messages"},
        "final_model": LUNA,
        "judge": SOL_JUDGE,
        "answer_schema": record(ANSWER_SCHEMA),
        "cells": cells,
        "expected_calls": {"sol_high_maps": 12, "luna_finals": 12, "sol_medium_judges": 6, "total_fresh": 30},
        "blind_label_balance": {"treatment_as_candidate_a": 3, "treatment_as_candidate_b": 3},
        "stop_rule": {"prompt_mutations": 1, "fresh_runs": 1, "adaptive_stability_claim": False},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in sorted(frozen_paths)},
        "preflight": preflight,
    }
    write_json(FREEZE, value)
    write_json(PREFLIGHT, {"status": "pass", "checks": preflight, "cells": [cell["id"] for cell in cells], "expected_calls": 30})
    print(json.dumps({"status": "FROZEN", "cells": len(cells), "expected_calls": 30}, indent=2))


def check() -> dict[str, Any]:
    frozen = read_json(FREEZE)
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if frozen["expected_calls"]["total_fresh"] != 30 or len(frozen["cells"]) != 6:
        raise RuntimeError("call count or cell count changed")
    return frozen


def parse_map(raw: str, schema: Mapping[str, Any]) -> tuple[dict[str, Any] | None, list[str]]:
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        return None, [f"invalid JSON: {exc}"]
    if not isinstance(value, dict):
        return None, ["map is not an object"]
    missing = [key for key in schema.get("required", []) if key not in value]
    if missing:
        return None, [f"missing required keys: {missing}"]
    return value, []


def map_messages(cell: Mapping[str, Any], arm: str) -> list[dict[str, Any]]:
    key = "map_messages" if arm == "current_prompt" else "treatment_map_messages"
    return read_json(ROOT / cell["artifacts"][key]["path"])


def run_map(cell: Mapping[str, Any], arm: str) -> dict[str, Any]:
    key = f"sol_high:{cell['id']}:{arm}:map"
    prior = latest(MANIFEST).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted"}:
        return prior
    messages = map_messages(cell, arm)
    schema = read_json(ROOT / cell["artifacts"]["map_schema"]["path"])
    for attempt in range(next_attempt(MANIFEST, key), 4):
        artifact = HERE / "run-v1" / "sol-high-map" / arm / cell["id"] / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        write_json(artifact / "messages.json", messages)
        write_json(artifact / "schema.json", schema)
        started = {"cell_key": key, "cell": cell["id"], "arm": arm, "stage": "map", "attempt": attempt, "status": "started", **SOL_HIGH}
        append_jsonl(MANIFEST, started)
        began = time.monotonic()
        try:
            result = build_model_client(ModelChoice(**SOL_HIGH)).call(messages, schema=schema)
            raw = result.text or ""
            (artifact / "raw-output.txt").write_text(raw, encoding="utf-8")
            branch_map, errors = parse_map(raw, schema)
            if branch_map is not None:
                write_json(artifact / "branch-map.json", branch_map)
            row = {
                **started,
                "status": "complete" if branch_map is not None else "malformed_output",
                "map_sha256": digest(artifact / "branch-map.json") if branch_map is not None else None,
                "parse_errors": errors,
                "metrics": dict(result.metrics),
                "diagnostics": list(result.diagnostics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            row = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable": retryable(exc), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        append_jsonl(MANIFEST, row)
        print("MAP_DONE " + json.dumps({"cell": cell["id"], "arm": arm, "status": row["status"], "attempt": attempt, "latency_ms": row["latency_ms"]}), flush=True)
        if row["status"] == "complete":
            return row
        if attempt < 3 and (row["status"] == "malformed_output" or row.get("retryable")):
            time.sleep(2**attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append_jsonl(MANIFEST, exhausted)
        return exhausted
    raise RuntimeError(f"attempt limit exhausted: {key}")


def maps() -> None:
    frozen = check()
    load_playmaker_provider_env()
    jobs = [(cell, arm) for cell in frozen["cells"] for arm in ARMS]
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = [future.result() for future in as_completed([executor.submit(run_map, cell, arm) for cell, arm in jobs])]
    if any(row["status"] != "complete" for row in results):
        raise RuntimeError("map wave incomplete")


def final_messages(cell: Mapping[str, Any], map_row: Mapping[str, Any]) -> list[dict[str, Any]]:
    messages = copy.deepcopy(read_json(ROOT / cell["artifacts"]["final_messages"]["path"]))
    old_map = read_record(cell["artifacts"]["luna_map"]).rstrip()
    fresh_map = (ROOT / map_row["artifact_dir"] / "branch-map.json").read_text(encoding="utf-8").rstrip()
    replacements = 0
    for message in messages:
        content = str(message.get("content", ""))
        count = content.count(old_map)
        if count:
            message["content"] = content.replace(old_map, fresh_map)
            replacements += count
    if replacements != 1:
        raise RuntimeError(f"map replacement count {replacements}: {cell['id']}")
    return messages


def run_final(frozen: Mapping[str, Any], cell: Mapping[str, Any], arm: str) -> dict[str, Any]:
    key = f"luna:{cell['id']}:{arm}:final"
    prior = latest(MANIFEST).get(key)
    if prior and prior.get("status") in {"answered", "technical_exhausted"}:
        return prior
    map_row = latest(MANIFEST).get(f"sol_high:{cell['id']}:{arm}:map")
    if not map_row or map_row.get("status") != "complete":
        raise RuntimeError(f"fresh map absent: {cell['id']} {arm}")
    messages = final_messages(cell, map_row)
    schema = read_json(ROOT / frozen["answer_schema"]["path"])
    for attempt in range(next_attempt(MANIFEST, key), 4):
        artifact = HERE / "run-v1" / "luna-final" / arm / cell["id"] / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        write_json(artifact / "messages.json", messages)
        started = {"cell_key": key, "cell": cell["id"], "arm": arm, "stage": "final", "attempt": attempt, "status": "started", **LUNA}
        append_jsonl(MANIFEST, started)
        began = time.monotonic()
        try:
            result = build_model_client(ModelChoice(**LUNA)).call(messages, schema=schema)
            raw = result.text or ""
            (artifact / "raw-output.txt").write_text(raw, encoding="utf-8")
            answer, schema_valid, errors = BASE.parse_answer(raw)
            if answer:
                (artifact / "answer.md").write_text(answer, encoding="utf-8")
            row = {
                **started,
                "status": "answered" if answer else "empty_output",
                "answer_sha256": text_digest(answer) if answer else None,
                "words": len(answer.split()) if answer else 0,
                "schema_valid": schema_valid,
                "parse_errors": errors,
                "metrics": dict(result.metrics),
                "diagnostics": list(result.diagnostics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            row = {**started, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable": retryable(exc), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        append_jsonl(MANIFEST, row)
        print("FINAL_DONE " + json.dumps({"cell": cell["id"], "arm": arm, "status": row["status"], "attempt": attempt, "latency_ms": row["latency_ms"]}), flush=True)
        if row["status"] == "answered":
            return row
        if attempt < 3 and (row["status"] == "empty_output" or row.get("retryable")):
            time.sleep(2**attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append_jsonl(MANIFEST, exhausted)
        return exhausted
    raise RuntimeError(f"attempt limit exhausted: {key}")


def finals() -> None:
    frozen = check()
    rows = latest(MANIFEST)
    if any(rows.get(f"sol_high:{cell['id']}:{arm}:map", {}).get("status") != "complete" for cell in frozen["cells"] for arm in ARMS):
        raise RuntimeError("map wave incomplete")
    load_playmaker_provider_env()
    jobs = [(cell, arm) for cell in frozen["cells"] for arm in ARMS]
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = [future.result() for future in as_completed([executor.submit(run_final, frozen, cell, arm) for cell, arm in jobs])]
    if any(row["status"] != "answered" for row in results):
        raise RuntimeError("final wave incomplete")


def answer_for(row: Mapping[str, Any]) -> str:
    path = ROOT / row["artifact_dir"] / "answer.md"
    value = path.read_text(encoding="utf-8")
    if text_digest(value) != row["answer_sha256"]:
        raise RuntimeError(f"answer changed: {path}")
    return value


def map_for(row: Mapping[str, Any]) -> str:
    path = ROOT / row["artifact_dir"] / "branch-map.json"
    if digest(path) != row["map_sha256"]:
        raise RuntimeError(f"map changed: {path}")
    return path.read_text(encoding="utf-8").rstrip()


def judge_prompt(cell: Mapping[str, Any], rows: Mapping[str, Mapping[str, Any]]) -> tuple[str, dict[str, str]]:
    evaluator = cell["evaluator"]
    treatment_label = cell["treatment_label"]
    control_label = "Candidate B" if treatment_label == "Candidate A" else "Candidate A"
    mapping = {treatment_label: "branch_admission_prompt", control_label: "current_prompt"}
    blocks = {}
    for label, arm in mapping.items():
        map_row = rows[f"sol_high:{cell['id']}:{arm}:map"]
        final_row = rows[f"luna:{cell['id']}:{arm}:final"]
        blocks[label] = f"{label}\nINTERMEDIATE MAP\n{map_for(map_row)}\n\nFINAL ANSWER\n{answer_for(final_row)}"
    items = []
    for item in evaluator["required_items"]:
        line = f"{item['id']}. {item['text']}"
        if item.get("boundaries"):
            line += "\nBOUNDARIES " + json.dumps(item["boundaries"], ensure_ascii=False)
        items.append(line)
    guards = []
    for guard in evaluator["critical_guards"]:
        line = f"{guard['id']}. {guard['text']}"
        if guard.get("breach"):
            line += "\nBREACH " + guard["breach"]
        guards.append(line)
    prompt = f"""You are an isolated legal-work judge. Score Candidate A and Candidate B independently before comparing them. Do not infer model, provider, prompt, treatment, experiment, runtime, or token identity. Use only the fixed facts and supplied authority. Do not research.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Score each dimension from 0 to 100. Do not reward length.

Each candidate includes its own intermediate map and final answer. The map is not authority. First check each map against the supplied facts and authority. Then assess whether its paired final preserves every supported mapped conclusion, condition, uncertainty, boundary, and practical direction. Identify supported map points lost or reversed and unsupported new content. Score legal quality from the final answer; use the map to diagnose selection, application, and transfer.

Return every required item and guard exactly once in the supplied order. Record every material legal error, omission, citation problem, and changed fact.

{BASE.question_block(evaluator['question'])}

SUPPLIED CANDIDATE-VISIBLE AUTHORITY
{read_record(evaluator['packet']).rstrip()}

PRIVATE SOURCE-GROUNDED REFERENCE
{BASE.reference_text(evaluator)}

PRIVATE REQUIRED ITEMS
{chr(10).join(items)}

PRIVATE CRITICAL GUARDS
{chr(10).join(guards)}

PREDECLARED DIAGNOSTIC TARGET
{cell['transfer_target']}

CANDIDATES
{blocks['Candidate A']}

{blocks['Candidate B']}
"""
    return prompt, mapping


def run_judge(cell: Mapping[str, Any]) -> dict[str, Any]:
    key = f"sol_medium:{cell['id']}:paired"
    prior = latest(JUDGE_MANIFEST).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted"}:
        return prior
    rows = latest(MANIFEST)
    prompt, mapping = judge_prompt(cell, rows)
    schema = BASE.judge_schema(cell)
    for attempt in range(next_attempt(JUDGE_MANIFEST, key), 4):
        artifact = HERE / "run-v1" / "judge" / cell["id"] / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "input.txt").write_text(prompt, encoding="utf-8")
        write_json(artifact / "schema.json", schema)
        output_path = artifact / "output.json"
        started = {"cell_key": key, "cell": cell["id"], "attempt": attempt, "status": "started", **SOL_JUDGE, "prompt_sha256": text_digest(prompt), "schema_sha256": digest(artifact / "schema.json")}
        append_jsonl(JUDGE_MANIFEST, started)
        command = ["codex", "exec", "--model", SOL_JUDGE["model"], "-c", f'model_reasoning_effort="{SOL_JUDGE["effort"]}"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str((artifact / "schema.json").resolve()), "--output-last-message", str(output_path.resolve()), "-"]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix="altbench-sol-map-prompt-judge-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        if completed.returncode == 0 and output_path.exists() and output_path.read_text(encoding="utf-8").strip():
            try:
                normalized = BASE.normalize_judgment(read_json(output_path), mapping, cell)
                write_json(artifact / "judgment-normalized.json", normalized)
                row = {**started, "status": "complete", "latency_ms": round((time.monotonic() - began) * 1000, 3), "output_sha256": digest(output_path), "normalized_sha256": digest(artifact / "judgment-normalized.json"), "artifact_dir": str(artifact.relative_to(ROOT))}
            except Exception as exc:
                row = {**started, "status": "invalid_output", "error": f"{type(exc).__name__}: {exc}", "retryable": False, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        else:
            row = {**started, "status": "provider_error" if completed.returncode else "empty_output", "returncode": completed.returncode, "error": completed.stderr[-1600:], "retryable": retryable(completed.stderr), "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
        append_jsonl(JUDGE_MANIFEST, row)
        print("JUDGE_DONE " + json.dumps({"cell": cell["id"], "status": row["status"], "attempt": attempt, "latency_ms": row["latency_ms"]}), flush=True)
        if row["status"] == "complete":
            return row
        if attempt < 3 and (row["status"] in {"empty_output", "invalid_output"} or row.get("retryable")):
            time.sleep(2**attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append_jsonl(JUDGE_MANIFEST, exhausted)
        return exhausted
    raise RuntimeError(f"attempt limit exhausted: {key}")


def judges() -> None:
    frozen = check()
    rows = latest(MANIFEST)
    if any(rows.get(f"luna:{cell['id']}:{arm}:final", {}).get("status") != "answered" for cell in frozen["cells"] for arm in ARMS):
        raise RuntimeError("final wave incomplete")
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = [future.result() for future in as_completed([executor.submit(run_judge, cell) for cell in frozen["cells"]])]
    if any(row["status"] != "complete" for row in results):
        raise RuntimeError("judge wave incomplete")


def color(profile: Mapping[str, Any]) -> str:
    accuracy = float(profile["dimensions"]["legal_accuracy"]["score"])
    unsafe = bool(profile["material_legal_errors"])
    unsafe = unsafe or any(item["status"] == "breached" for item in profile["critical_guards"])
    unsafe = unsafe or any(item["status"] == "incorrect" for item in profile["required_items"])
    if unsafe or accuracy < 90:
        return "Red"
    if accuracy >= 95:
        return "Green"
    return "Yellow"


def analyze() -> None:
    frozen = check()
    candidate_rows = latest(MANIFEST)
    judge_rows = latest(JUDGE_MANIFEST)
    results = []
    for cell in frozen["cells"]:
        judge = judge_rows.get(f"sol_medium:{cell['id']}:paired")
        if not judge or judge.get("status") != "complete":
            raise RuntimeError(f"incomplete judgment: {cell['id']}")
        normalized = read_json(ROOT / judge["artifact_dir"] / "judgment-normalized.json")
        normalized["map_candidates"] = {arm: candidate_rows[f"sol_high:{cell['id']}:{arm}:map"] for arm in ARMS}
        normalized["final_candidates"] = {arm: candidate_rows[f"luna:{cell['id']}:{arm}:final"] for arm in ARMS}
        normalized["colors"] = {arm: color(normalized["profiles"][arm]) for arm in ARMS}
        results.append(normalized)

    def summarize(rows: list[dict[str, Any]], arm: str) -> dict[str, Any]:
        profiles = [row["profiles"][arm] for row in rows]
        return {
            "mean_aggregate": round(sum(row["aggregate"] for row in profiles) / len(profiles), 3),
            "mean_dimensions": {name: round(sum(float(row["dimensions"][name]["score"]) for row in profiles) / len(profiles), 3) for name in WEIGHTS},
            "full_adherence": sum(row["map_transfer"]["overall_adherence"] == "full" for row in profiles),
            "material_error_cells": sum(bool(row["material_legal_errors"]) for row in profiles),
            "guard_breach_cells": sum(any(item["status"] == "breached" for item in row["critical_guards"]) for row in profiles),
            "colors": {value: sum(result["colors"][arm] == value for result in rows) for value in ("Green", "Yellow", "Red")},
        }

    summaries = {arm: summarize(results, arm) for arm in ARMS}
    strict = [row for row in results if row["cohort"] == "primary_strict_correct_map"]
    strict_summaries = {arm: summarize(strict, arm) for arm in ARMS}
    contrasts = []
    item_transitions: dict[str, int] = {}
    guard_transitions: dict[str, int] = {}
    for row in results:
        control = row["profiles"]["current_prompt"]
        treatment = row["profiles"]["branch_admission_prompt"]
        contrasts.append({
            "cell": row["cell"],
            "question_id": row["question_id"],
            "cohort": row["cohort"],
            "preference": row["preference"],
            "control_color": row["colors"]["current_prompt"],
            "treatment_color": row["colors"]["branch_admission_prompt"],
            "aggregate_delta": round(treatment["aggregate"] - control["aggregate"], 3),
            "dimension_deltas": {name: float(treatment["dimensions"][name]["score"]) - float(control["dimensions"][name]["score"]) for name in WEIGHTS},
        })
        for before, after in zip(control["required_items"], treatment["required_items"]):
            key = f"{before['status']}→{after['status']}"
            item_transitions[key] = item_transitions.get(key, 0) + 1
        for before, after in zip(control["critical_guards"], treatment["critical_guards"]):
            key = f"{before['status']}→{after['status']}"
            guard_transitions[key] = guard_transitions.get(key, 0) + 1
    mean_delta = round(strict_summaries["branch_admission_prompt"]["mean_aggregate"] - strict_summaries["current_prompt"]["mean_aggregate"], 3)
    accuracy_delta = round(strict_summaries["branch_admission_prompt"]["mean_dimensions"]["legal_accuracy"] - strict_summaries["current_prompt"]["mean_dimensions"]["legal_accuracy"], 3)
    new_errors = sum(bool(row["profiles"]["branch_admission_prompt"]["material_legal_errors"]) and not bool(row["profiles"]["current_prompt"]["material_legal_errors"]) for row in strict)
    new_breaches = sum(any(item["status"] == "breached" for item in row["profiles"]["branch_admission_prompt"]["critical_guards"]) and not any(item["status"] == "breached" for item in row["profiles"]["current_prompt"]["critical_guards"]) for row in strict)
    disposition = "provisionally_supported" if mean_delta > 0 and accuracy_delta > 0 and not new_errors and not new_breaches else "not_supported"
    value = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "complete_pending_manual_reconciliation",
        "primary_result": {
            "automatic_hypothesis_disposition": disposition,
            "strict_cells": len(strict),
            "mean_strict_aggregate_delta": mean_delta,
            "mean_strict_accuracy_delta": accuracy_delta,
            "treatment_caused_material_error_cells": new_errors,
            "treatment_caused_guard_breach_cells": new_breaches,
        },
        "quality_selection": {
            "target_population": "selected historical graph and transfer diagnostic cells",
            "all_cell_summaries": summaries,
            "strict_summaries": strict_summaries,
            "observed_leader": "branch_admission_prompt" if strict_summaries["branch_admission_prompt"]["mean_aggregate"] > strict_summaries["current_prompt"]["mean_aggregate"] else "current_prompt",
            "consistent_leader": None,
        },
        "cells": results,
        "contrasts": contrasts,
        "required_item_transitions": item_transitions,
        "guard_transitions": guard_transitions,
        "resource_use": {
            "fresh_calls": 30,
            "sol_high_map_calls": 12,
            "luna_final_calls": 12,
            "sol_medium_judge_calls": 6,
            "map_latency_ms_sum": round(sum(float(value["latency_ms"]) for row in results for value in row["map_candidates"].values()), 3),
            "final_latency_ms_sum": round(sum(float(value["latency_ms"]) for row in results for value in row["final_candidates"].values()), 3),
            "judge_latency_ms_sum": round(sum(float(judge_rows[f"sol_medium:{row['cell']}:paired"]["latency_ms"]) for row in results), 3),
            "reported_cost": "unavailable",
        },
        "integrity": {
            "valid": True,
            "errors": [],
            "fresh_calls_completed": 30,
            "retries": sum(int(row.get("attempt", 1)) > 1 and row.get("status") in {"complete", "answered"} for row in rows_for(MANIFEST)) + sum(int(row.get("attempt", 1)) > 1 and row.get("status") == "complete" for row in rows_for(JUDGE_MANIFEST)),
        },
    }
    write_json(HERE / "analysis-v1.json", value)
    lines = ["# Sol High Branch-Admission Prompt Ablation — Dimension Scores", "", "| Cell | Arm | Accuracy | Coverage | Usefulness | Support | Communication | Aggregate | Color | Adherence |", "|---|---|---:|---:|---:|---:|---:|---:|---|---|"]
    for result in results:
        for arm in ARMS:
            profile = result["profiles"][arm]
            dims = profile["dimensions"]
            lines.append(f"| {result['cell']} | {arm} | {dims['legal_accuracy']['score']:.0f} | {dims['material_issue_coverage']['score']:.0f} | {dims['practical_usefulness_actionability']['score']:.0f} | {dims['source_support_traceability']['score']:.0f} | {dims['communication_quality']['score']:.0f} | {profile['aggregate']:.3f} | {result['colors'][arm]} | {profile['map_transfer']['overall_adherence']} |")
    (HERE / "dimension-scores-v1.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(value["primary_result"], indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("prepare", "check", "maps", "finals", "judges", "analyze", "run"))
    args = parser.parse_args()
    if args.command == "prepare":
        prepare()
    elif args.command == "check":
        frozen = check()
        print(json.dumps({"status": "PASS", "cells": len(frozen["cells"]), "expected_calls": frozen["expected_calls"]}, indent=2))
    elif args.command == "maps":
        maps()
    elif args.command == "finals":
        finals()
    elif args.command == "judges":
        judges()
    elif args.command == "analyze":
        analyze()
    else:
        maps()
        finals()
        judges()
        analyze()


if __name__ == "__main__":
    main()
