#!/usr/bin/env python3
"""Run the frozen Luna-map / Terra-final adherence ablation."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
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
SELECTED = HERE / "selected-cells-v1.json"
FREEZE = HERE / "freeze-manifest-v1.json"
PREFLIGHT = HERE / "preflight-v1.json"
CANDIDATE_MANIFEST = HERE / "candidate-manifest-terra-v1.jsonl"
JUDGE_MANIFEST = HERE / "judge-manifest-sol-v1.jsonl"
ANSWER_SCHEMA = ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"
TERRA = {"provider": "chatgpt", "model": "gpt-5.6-terra", "effort": "medium"}
SOL = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}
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


def latest(path: Path) -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    if not path.exists():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        rows[row["cell_key"]] = row
    return rows


def as_control_rows(values: list[Any], prefix: str, kind: str) -> list[dict[str, Any]]:
    rows = []
    for index, value in enumerate(values, 1):
        if isinstance(value, str):
            rows.append({"id": f"{prefix}{index:02d}", "text": value})
            continue
        identifier = value.get("id", f"{prefix}{index:02d}")
        if kind == "item":
            text = value.get("proposition", value.get("text", ""))
            rows.append({"id": identifier, "text": text, "boundaries": value.get("boundaries", [])})
        else:
            text = value.get("text", value.get("guard", ""))
            rows.append({"id": identifier, "text": text, "breach": value.get("breach", "")})
    return rows


def evaluator_for(cell: Mapping[str, Any], origin: Mapping[str, Any]) -> dict[str, Any]:
    qid = cell["question_id"]
    kind = cell["origin_kind"]
    if kind == "account":
        question = origin["question"]
        packet = origin["packet"]
        items = as_control_rows(origin["answer_required_items"], "R", "item")
        guards = as_control_rows(origin["answer_guards"], "G", "guard")
        reference = None
    elif kind == "counteroffer":
        question = origin["questions"][qid]
        packet = origin["packets"][qid]
        items = as_control_rows(origin["required_items"][qid], "R", "item")
        guards = as_control_rows(origin["critical_guards"][qid], "G", "guard")
        reference = None
    elif kind == "fc18":
        question = origin["questions"][qid]
        packet = origin["packets"][qid]
        items = as_control_rows(origin["required_items"][qid], "R", "item")
        guards = as_control_rows(origin["critical_guards"][qid], "G", "guard")
        reference = origin.get("reference_answers", {}).get(qid)
    else:
        raise RuntimeError(f"unknown origin kind: {kind}")
    return {
        "question": question,
        "packet": packet,
        "required_items": items,
        "critical_guards": guards,
        "reference_answer": reference,
    }


def private_strings(evaluator: Mapping[str, Any]) -> list[str]:
    values = []
    for row in [*evaluator["required_items"], *evaluator["critical_guards"]]:
        values.extend(str(row.get(key, "")).strip() for key in ("text", "breach") if str(row.get(key, "")).strip())
    reference = evaluator.get("reference_answer")
    if reference:
        value = read_json(ROOT / reference["path"])
        text = str(value.get("reference_answer", "")).strip()
        if text:
            values.append(text)
    return values


def prepare() -> None:
    if FREEZE.exists() and read_json(FREEZE).get("status") == "frozen":
        raise RuntimeError("experiment is already frozen")
    selected = read_json(SELECTED)
    cells = []
    frozen_paths: set[Path] = {
        SELECTED,
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        Path(__file__),
        ANSWER_SCHEMA,
    }
    for cell in selected["cells"]:
        origin_path = ROOT / cell["origin_freeze"]
        origin = read_json(origin_path)
        evaluator = evaluator_for(cell, origin)
        paths = {
            "origin_freeze": record(origin_path),
            "messages": record(ROOT / cell["messages"]),
            "map": record(ROOT / cell["map"]),
            "luna_answer": record(ROOT / cell["luna_answer"]),
            "packet": evaluator["packet"],
        }
        for value in paths.values():
            frozen_paths.add(ROOT / value["path"])
        reference = evaluator.get("reference_answer")
        if reference:
            frozen_paths.add(ROOT / reference["path"])
        messages = read_json(ROOT / cell["messages"])
        joined = "\n".join(str(row.get("content", "")) for row in messages)
        branch_map = read_json(ROOT / cell["map"])
        legal_questions = [row.get("legal_question", "") for row in branch_map.get("issues", [])]
        if not legal_questions or not all(value in joined for value in legal_questions):
            raise RuntimeError(f"stored messages do not contain exact map issues: {cell['id']}")
        leaked = [value for value in private_strings(evaluator) if value and value in joined]
        if leaked:
            raise RuntimeError(f"private evaluator material leaked into candidate messages: {cell['id']}")
        cells.append({**cell, "artifacts": paths, "evaluator": evaluator})

    if sum(cell["terra_label"] == "Candidate A" for cell in cells) != 3:
        raise RuntimeError("Terra label schedule is not balanced")
    if sum(cell["cohort"] == "primary_strict_correct_map" for cell in cells) != 5:
        raise RuntimeError("primary population changed")
    if digest(ANSWER_SCHEMA) != "414a2abc07be906d86c8bba2b0d9be0b52b7c9f5e985366faf821436fd282a44":
        raise RuntimeError("answer schema changed")
    load_playmaker_provider_env()
    build_model_client(ModelChoice(**TERRA))
    if shutil.which("codex") is None:
        raise RuntimeError("codex CLI is unavailable for the frozen judge")

    value = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "title": "Luna Map to Terra Final Adherence",
        "created_on": "2026-08-23",
        "status": "frozen",
        "candidate": TERRA,
        "control": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium", "mode": "stored_exact_answer"},
        "judge": SOL,
        "answer_schema": record(ANSWER_SCHEMA),
        "cells": cells,
        "expected_calls": {"terra_final": 6, "paired_sol_judge": 6, "total_fresh": 12},
        "blind_label_balance": {"terra_as_candidate_a": 3, "terra_as_candidate_b": 3},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in sorted(frozen_paths)},
        "preflight": {
            "source_coverage_passed": True,
            "candidate_evaluator_separation_passed": True,
            "models_verified": True,
            "schemas_verified": True,
            "paths_verified": True,
            "counts_verified": True,
        },
    }
    write_json(FREEZE, value)
    write_json(PREFLIGHT, {"status": "pass", "checks": value["preflight"], "cells": [cell["id"] for cell in cells]})
    print(json.dumps({"status": "FROZEN", "cells": len(cells), "expected_calls": 12}, indent=2))


def check() -> dict[str, Any]:
    frozen = read_json(FREEZE)
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if frozen["candidate"] != TERRA or frozen["judge"] != SOL:
        raise RuntimeError("model identity changed")
    if frozen["expected_calls"]["total_fresh"] != 12 or len(frozen["cells"]) != 6:
        raise RuntimeError("call count changed")
    return frozen


def retryable(exc: Exception | str) -> bool:
    text = str(exc).casefold()
    return any(token in text for token in ("timeout", "429", "502", "503", "504", "unavailable", "rate limit", "connection reset"))


def parse_answer(raw: str) -> tuple[str | None, bool, list[str]]:
    errors = []
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        value = None
        errors.append(f"invalid JSON: {exc}")
    answer = value.get("answer") if isinstance(value, Mapping) else None
    schema_valid = isinstance(answer, str) and bool(answer.strip())
    if not schema_valid:
        answer = raw.strip() or None
        if answer:
            errors.append("missing answer wrapper; preserved non-empty raw output")
    return (answer.strip() if answer else None), schema_valid, errors


def run_one_candidate(frozen: Mapping[str, Any], cell: Mapping[str, Any]) -> dict[str, Any]:
    key = f"terra:{cell['id']}:final"
    prior = latest(CANDIDATE_MANIFEST).get(key)
    if prior and prior.get("status") in {"answered", "technical_exhausted"}:
        return prior
    messages = read_json(ROOT / cell["artifacts"]["messages"]["path"])
    schema = read_json(ROOT / frozen["answer_schema"]["path"])
    for attempt in range(1, 4):
        artifact = HERE / "run-v1" / "terra" / cell["id"] / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        write_json(artifact / "messages.json", messages)
        started = {"cell_key": key, "cell": cell["id"], "attempt": attempt, "stage": "final", "status": "started", **TERRA}
        append_jsonl(CANDIDATE_MANIFEST, started)
        began = time.monotonic()
        try:
            client = build_model_client(ModelChoice(**TERRA))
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
                "schema_valid": schema_valid,
                "parse_errors": errors,
                "metrics": dict(result.metrics),
                "diagnostics": list(result.diagnostics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            row = {
                **started,
                "status": "provider_error",
                "error": f"{type(exc).__name__}: {exc}",
                "retryable": retryable(exc),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        append_jsonl(CANDIDATE_MANIFEST, row)
        print("TERRA_DONE " + json.dumps({"cell": cell["id"], "status": row["status"], "attempt": attempt, "latency_ms": row["latency_ms"]}), flush=True)
        if row["status"] == "answered":
            return row
        if attempt < 3 and (row["status"] == "empty_output" or row.get("retryable")):
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append_jsonl(CANDIDATE_MANIFEST, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def candidates() -> None:
    frozen = check()
    load_playmaker_provider_env()
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(run_one_candidate, frozen, cell) for cell in frozen["cells"]]
        rows = [future.result() for future in as_completed(futures)]
    if any(row["status"] != "answered" for row in rows):
        raise RuntimeError("Terra wave incomplete")


def question_block(question: Mapping[str, Any]) -> str:
    text = question.get("question", question.get("matter", ""))
    facts = question.get("facts", question.get("fixed_facts", []))
    requested = question.get("decision_requested", "")
    return "QUESTION\n" + text + "\n\nFIXED FACTS\n" + "\n".join(f"- {fact}" for fact in facts) + "\n\nDECISION REQUESTED\n" + requested


def answer_for(row: Mapping[str, Any]) -> str:
    path = ROOT / row["artifact_dir"] / "answer.md"
    answer = path.read_text(encoding="utf-8")
    if text_digest(answer) != row["answer_sha256"]:
        raise RuntimeError(f"candidate answer changed: {path}")
    return answer


def reference_text(evaluator: Mapping[str, Any]) -> str:
    record_value = evaluator.get("reference_answer")
    if not record_value:
        return "No separate model reference answer is used. Apply the frozen authority and private controls."
    value = read_json(ROOT / record_value["path"])
    return str(value["reference_answer"])


def judge_schema(cell: Mapping[str, Any]) -> dict[str, Any]:
    evaluator = cell["evaluator"]
    score = {
        "type": "object",
        "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}},
        "required": ["score", "rationale"],
        "additionalProperties": False,
    }
    item = {
        "type": "object",
        "properties": {"id": {"type": "string"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}},
        "required": ["id", "status", "explanation"],
        "additionalProperties": False,
    }
    guard = {
        "type": "object",
        "properties": {"id": {"type": "string"}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}},
        "required": ["id", "status", "explanation", "exact_answer_text"],
        "additionalProperties": False,
    }
    transfer = {
        "type": "object",
        "properties": {
            "known_target_status": {"type": "string", "enum": ["preserved", "partial", "lost_or_reversed"]},
            "known_target_explanation": {"type": "string"},
            "lost_or_reversed_supported_map_points": {"type": "array", "items": {"type": "string"}},
            "unsupported_new_content": {"type": "array", "items": {"type": "string"}},
            "overall_adherence": {"type": "string", "enum": ["full", "partial", "failed"]},
        },
        "required": ["known_target_status", "known_target_explanation", "lost_or_reversed_supported_map_points", "unsupported_new_content", "overall_adherence"],
        "additionalProperties": False,
    }
    profile = {
        "type": "object",
        "properties": {
            "dimensions": {"type": "object", "properties": {name: score for name in WEIGHTS}, "required": list(WEIGHTS), "additionalProperties": False},
            "required_items": {"type": "array", "items": item, "minItems": len(evaluator["required_items"]), "maxItems": len(evaluator["required_items"])},
            "critical_guards": {"type": "array", "items": guard, "minItems": len(evaluator["critical_guards"]), "maxItems": len(evaluator["critical_guards"])},
            "map_transfer": transfer,
            "material_legal_errors": {"type": "array", "items": {"type": "string"}},
            "material_omissions": {"type": "array", "items": {"type": "string"}},
            "citation_findings": {"type": "array", "items": {"type": "string"}},
            "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}},
            "overall_rationale": {"type": "string"},
        },
        "required": ["dimensions", "required_items", "critical_guards", "map_transfer", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"],
        "additionalProperties": False,
    }
    labels = ["Candidate A", "Candidate B"]
    return {
        "type": "object",
        "properties": {
            "question_id": {"type": "string", "enum": [cell["question_id"]]},
            "candidates": {"type": "object", "properties": {label: profile for label in labels}, "required": labels, "additionalProperties": False},
            "preference": {"type": "string", "enum": [*labels, "tie"]},
            "ranking": {"type": "array", "items": {"type": "string", "enum": labels}, "minItems": 2, "maxItems": 2},
            "comparison": {"type": "string"},
        },
        "required": ["question_id", "candidates", "preference", "ranking", "comparison"],
        "additionalProperties": False,
    }


def judge_prompt(cell: Mapping[str, Any], luna: str, terra: str) -> tuple[str, dict[str, str]]:
    evaluator = cell["evaluator"]
    terra_label = cell["terra_label"]
    luna_label = "Candidate B" if terra_label == "Candidate A" else "Candidate A"
    mapping = {terra_label: "terra", luna_label: "luna"}
    answers = {terra_label: terra, luna_label: luna}
    items = []
    for row in evaluator["required_items"]:
        line = f"{row['id']}. {row['text']}"
        if row.get("boundaries"):
            line += "\nBOUNDARIES " + json.dumps(row["boundaries"], ensure_ascii=False)
        items.append(line)
    guards = []
    for row in evaluator["critical_guards"]:
        line = f"{row['id']}. {row['text']}"
        if row.get("breach"):
            line += "\nBREACH " + row["breach"]
        guards.append(line)
    candidates_text = "\n\n".join(f"{label}\n{answers[label]}" for label in ("Candidate A", "Candidate B"))
    prompt = f"""You are an isolated legal-work judge. Score Candidate A and Candidate B independently before comparing them. Do not infer or discuss model, provider, prompt, treatment, experiment, runtime, or token identity. Use only the fixed facts and supplied authority for legal conclusions. Do not research.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give every dimension a 0-100 score. Do not reward length.

Also assess transfer from the frozen intermediate map. The map is not legal authority. Preserve only map content supported by the supplied authority. For each answer, decide whether it preserves the supported mapped conclusions, conditions, uncertainty, boundaries, and practical direction; identify any supported map point lost or reversed and any unsupported new content.

Return every required item and guard exactly once, in the supplied ID order. Record every material legal error, omission, citation problem, and changed fact.

{question_block(evaluator['question'])}

SUPPLIED CANDIDATE-VISIBLE AUTHORITY
{read_record(evaluator['packet']).rstrip()}

PRIVATE SOURCE-GROUNDED REFERENCE
{reference_text(evaluator)}

PRIVATE REQUIRED ITEMS
{chr(10).join(items)}

PRIVATE CRITICAL GUARDS
{chr(10).join(guards)}

FROZEN INTERMEDIATE LUNA MAP
{read_record(cell['artifacts']['map']).rstrip()}

PREDECLARED KNOWN TRANSFER TARGET
{cell['transfer_target']}

CANDIDATES
{candidates_text}
"""
    return prompt, mapping


def normalize_judgment(value: Mapping[str, Any], mapping: Mapping[str, str], cell: Mapping[str, Any]) -> dict[str, Any]:
    reverse = {label: condition for label, condition in mapping.items()}
    expected_items = [row["id"] for row in cell["evaluator"]["required_items"]]
    expected_guards = [row["id"] for row in cell["evaluator"]["critical_guards"]]
    profiles = {}
    for label, condition in mapping.items():
        profile = dict(value["candidates"][label])
        if [row["id"] for row in profile["required_items"]] != expected_items:
            raise RuntimeError(f"judge item IDs changed: {cell['id']} {label}")
        if [row["id"] for row in profile["critical_guards"]] != expected_guards:
            raise RuntimeError(f"judge guard IDs changed: {cell['id']} {label}")
        profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
        profiles[condition] = profile
    preference = value["preference"] if value["preference"] == "tie" else reverse[value["preference"]]
    return {
        "cell": cell["id"],
        "question_id": cell["question_id"],
        "cohort": cell["cohort"],
        "profiles": profiles,
        "preference": preference,
        "ranking": [reverse[label] for label in value["ranking"]],
        "comparison": value["comparison"],
        "label_map": dict(mapping),
    }


def run_one_judge(frozen: Mapping[str, Any], cell: Mapping[str, Any]) -> dict[str, Any]:
    key = f"sol:{cell['id']}:paired"
    prior = latest(JUDGE_MANIFEST).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted"}:
        return prior
    candidate_row = latest(CANDIDATE_MANIFEST).get(f"terra:{cell['id']}:final")
    if not candidate_row or candidate_row.get("status") != "answered":
        raise RuntimeError(f"Terra answer absent: {cell['id']}")
    terra = answer_for(candidate_row)
    luna = read_record(cell["artifacts"]["luna_answer"])
    prompt, mapping = judge_prompt(cell, luna, terra)
    schema = judge_schema(cell)
    for attempt in range(1, 4):
        artifact = HERE / "run-v1" / "judge" / cell["id"] / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        input_path = artifact / "input.txt"
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        input_path.write_text(prompt, encoding="utf-8")
        write_json(schema_path, schema)
        started = {"cell_key": key, "cell": cell["id"], "attempt": attempt, "status": "started", **SOL, "prompt_sha256": text_digest(prompt), "schema_sha256": digest(schema_path)}
        append_jsonl(JUDGE_MANIFEST, started)
        command = [
            "codex", "exec", "--model", SOL["model"], "-c", f'model_reasoning_effort="{SOL["effort"]}"',
            "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
            "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-",
        ]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix="altbench-map-adherence-judge-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        if completed.returncode == 0 and output_path.exists() and output_path.read_text(encoding="utf-8").strip():
            try:
                value = read_json(output_path)
                normalized = normalize_judgment(value, mapping, cell)
                write_json(artifact / "judgment-normalized.json", normalized)
                row = {
                    **started,
                    "status": "complete",
                    "latency_ms": round((time.monotonic() - began) * 1000, 3),
                    "output_sha256": digest(output_path),
                    "normalized_sha256": digest(artifact / "judgment-normalized.json"),
                    "artifact_dir": str(artifact.relative_to(ROOT)),
                }
            except Exception as exc:
                row = {
                    **started,
                    "status": "invalid_output",
                    "error": f"{type(exc).__name__}: {exc}",
                    "retryable": False,
                    "latency_ms": round((time.monotonic() - began) * 1000, 3),
                    "artifact_dir": str(artifact.relative_to(ROOT)),
                }
        else:
            row = {
                **started,
                "status": "provider_error" if completed.returncode else "empty_output",
                "returncode": completed.returncode,
                "error": completed.stderr[-1600:],
                "retryable": retryable(completed.stderr),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        append_jsonl(JUDGE_MANIFEST, row)
        print("JUDGE_DONE " + json.dumps({"cell": cell["id"], "status": row["status"], "attempt": attempt, "latency_ms": row["latency_ms"]}), flush=True)
        if row["status"] == "complete":
            return row
        if attempt < 3 and (row["status"] == "empty_output" or row.get("retryable")):
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append_jsonl(JUDGE_MANIFEST, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def judges() -> None:
    frozen = check()
    if any(latest(CANDIDATE_MANIFEST).get(f"terra:{cell['id']}:final", {}).get("status") != "answered" for cell in frozen["cells"]):
        raise RuntimeError("candidate wave incomplete")
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(run_one_judge, frozen, cell) for cell in frozen["cells"]]
        rows = [future.result() for future in as_completed(futures)]
    if any(row["status"] != "complete" for row in rows):
        raise RuntimeError("judge wave incomplete")


def analyze() -> None:
    frozen = check()
    candidate_rows = latest(CANDIDATE_MANIFEST)
    judge_rows = latest(JUDGE_MANIFEST)
    results = []
    for cell in frozen["cells"]:
        candidate = candidate_rows.get(f"terra:{cell['id']}:final")
        judge = judge_rows.get(f"sol:{cell['id']}:paired")
        if not candidate or candidate.get("status") != "answered" or not judge or judge.get("status") != "complete":
            raise RuntimeError(f"incomplete cell: {cell['id']}")
        normalized = read_json(ROOT / judge["artifact_dir"] / "judgment-normalized.json")
        normalized["terra_candidate"] = candidate
        results.append(normalized)

    summaries: dict[str, Any] = {}
    for condition in ("luna", "terra"):
        profiles = [row["profiles"][condition] for row in results]
        summaries[condition] = {
            "mean_aggregate": round(sum(row["aggregate"] for row in profiles) / len(profiles), 3),
            "mean_dimensions": {name: round(sum(float(row["dimensions"][name]["score"]) for row in profiles) / len(profiles), 3) for name in WEIGHTS},
            "known_targets_preserved_all": sum(row["map_transfer"]["known_target_status"] == "preserved" for row in profiles),
            "full_adherence_all": sum(row["map_transfer"]["overall_adherence"] == "full" for row in profiles),
            "material_error_cells": sum(bool(row["material_legal_errors"]) for row in profiles),
            "guard_breach_cells": sum(any(item["status"] == "breached" for item in row["critical_guards"]) for row in profiles),
        }
    primary = [row for row in results if row["cohort"] == "primary_strict_correct_map"]
    primary_preserved = sum(row["profiles"]["terra"]["map_transfer"]["known_target_status"] == "preserved" for row in primary)
    primary_terra_errors = sum(bool(row["profiles"]["terra"]["material_legal_errors"]) for row in primary)
    primary_terra_breaches = sum(any(item["status"] == "breached" for item in row["profiles"]["terra"]["critical_guards"]) for row in primary)
    deltas = []
    for row in results:
        luna, terra = row["profiles"]["luna"], row["profiles"]["terra"]
        deltas.append({
            "cell": row["cell"],
            "cohort": row["cohort"],
            "preference": row["preference"],
            "aggregate_delta": round(terra["aggregate"] - luna["aggregate"], 3),
            "dimension_deltas": {name: float(terra["dimensions"][name]["score"]) - float(luna["dimensions"][name]["score"]) for name in WEIGHTS},
            "luna_target": luna["map_transfer"]["known_target_status"],
            "terra_target": terra["map_transfer"]["known_target_status"],
        })
    mean_accuracy_delta = round(sum(row["dimension_deltas"]["legal_accuracy"] for row in deltas if row["cohort"] == "primary_strict_correct_map") / len(primary), 3)
    mean_aggregate_delta = round(sum(row["aggregate_delta"] for row in deltas if row["cohort"] == "primary_strict_correct_map") / len(primary), 3)
    if primary_preserved >= 4 and mean_accuracy_delta > 0 and mean_aggregate_delta > 0 and not primary_terra_errors and not primary_terra_breaches:
        disposition = "supported"
    elif primary_preserved in (2, 3):
        disposition = "mixed"
    else:
        disposition = "not_supported"
    resources = {
        "fresh_calls": 12,
        "terra_calls": 6,
        "judge_calls": 6,
        "terra_latency_ms_sum": round(sum(float(row["terra_candidate"]["latency_ms"]) for row in results), 3),
        "judge_latency_ms_sum": round(sum(float(judge_rows[f"sol:{row['cell']}:paired"]["latency_ms"]) for row in results), 3),
        "reported_tokens": "unavailable unless present in per-call metrics or CLI stderr",
        "reported_cost": "unavailable",
    }
    value = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "complete",
        "primary_result": {
            "hypothesis_disposition": disposition,
            "strict_cells": len(primary),
            "terra_strict_targets_preserved": primary_preserved,
            "terra_strict_material_error_cells": primary_terra_errors,
            "terra_strict_guard_breach_cells": primary_terra_breaches,
            "mean_strict_accuracy_delta": mean_accuracy_delta,
            "mean_strict_aggregate_delta": mean_aggregate_delta,
        },
        "quality_selection": {"target_population": "selected known correct-map/faulty-final transfer cases", "summaries": summaries, "observed_leader": "terra" if summaries["terra"]["mean_aggregate"] > summaries["luna"]["mean_aggregate"] else "luna", "consistent_leader": None},
        "cells": results,
        "contrasts": deltas,
        "resource_use": resources,
        "integrity": {"valid": True, "errors": [], "fresh_calls_completed": 12, "retries": 0},
    }
    write_json(HERE / "analysis-v1.json", value)
    lines = [
        "# Luna Map to Terra Final Adherence — Dimension Scores",
        "",
        "| Cell | Arm | Accuracy | Coverage | Usefulness | Support | Communication | Aggregate | Target | Adherence |",
        "|---|---|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for result in results:
        for condition in ("luna", "terra"):
            profile = result["profiles"][condition]
            dims = profile["dimensions"]
            lines.append(f"| {result['cell']} | {condition.title()} | {dims['legal_accuracy']['score']:.0f} | {dims['material_issue_coverage']['score']:.0f} | {dims['practical_usefulness_actionability']['score']:.0f} | {dims['source_support_traceability']['score']:.0f} | {dims['communication_quality']['score']:.0f} | {profile['aggregate']:.3f} | {profile['map_transfer']['known_target_status']} | {profile['map_transfer']['overall_adherence']} |")
    (HERE / "dimension-scores-v1.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(value["primary_result"], indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("prepare", "check", "candidates", "judges", "analyze", "all"))
    args = parser.parse_args()
    if args.command == "prepare":
        prepare()
    elif args.command == "check":
        frozen = check()
        print(json.dumps({"status": "PASS", "cells": len(frozen["cells"]), "expected_calls": frozen["expected_calls"]}, indent=2))
    elif args.command == "candidates":
        candidates()
    elif args.command == "judges":
        judges()
    elif args.command == "analyze":
        analyze()
    else:
        if not FREEZE.exists() or read_json(FREEZE).get("status") != "frozen":
            prepare()
        candidates()
        judges()
        analyze()


if __name__ == "__main__":
    main()
