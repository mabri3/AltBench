"""Run one Luna JIT map, one Luna revision, and one blind Sol judgment."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any, Mapping

from altbench.contracts import ModelChoice
from altbench.jit_branch_map import (
    BranchMapFact, BranchMapInput, BranchMapSource, JitBranchMapCompiler,
    branch_map_schema, render_branch_map_input,
)
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
QID = "W1C-ACCOUNT"
CONDITIONS = ("jit", "control", "old_guide", "repaired_guide")
LABELS = tuple(f"Candidate {letter}" for letter in "ABCD")
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}
JUDGE_RUBRIC = """You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Do not infer model, provider, arm, or experiment identity. Use only this question's fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

For each candidate, return every required item and critical guard exactly once and in index order. Record material errors, omissions, citation problems, and changed facts. Only after independent scoring, select the best candidate or tie and rank all four labels."""


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def append(path: Path, record: Mapping[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(record), sort_keys=True, ensure_ascii=False) + "\n")


def latest(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                row = json.loads(line)
                state[row["cell_key"]] = row
    return state


def load_frozen() -> dict[str, Any]:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    return frozen


def read_record(record: Mapping[str, Any]) -> str:
    path = ROOT / str(record["path"])
    if digest(path) != record["sha256"]:
        raise RuntimeError(f"stored artifact changed: {path}")
    return path.read_text()


def request_from_file() -> BranchMapInput:
    raw = json.loads((HERE / "resolved-input-v1.json").read_text())
    return BranchMapInput(
        question=raw["question"],
        facts=tuple(BranchMapFact(**item) for item in raw["facts"]),
        sources=tuple(BranchMapSource(**item) for item in raw["sources"]),
        source_boundary=raw["source_boundary"],
    )


def question_block(frozen: Mapping[str, Any]) -> str:
    item = frozen["question"]
    facts = "\n".join(f"- {fact}" for fact in item["facts"])
    return f"QUESTION\n{item['question']}\n\nFIXED FACTS\n{facts}"


def revision_messages(frozen: Mapping[str, Any], draft: str, ledger: str) -> list[dict[str, str]]:
    user = f"""{read_record(frozen['prompts']['revision']).rstrip()}

{question_block(frozen)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT VERIFIER LEDGER
{ledger}

CANDIDATE PACKET
{read_record(frozen['packet']).rstrip()}

Return the complete final answer in `answer`."""
    return [
        {"role": "system", "content": read_record(frozen["prompts"]["core"]).rstrip()},
        {"role": "user", "content": user},
    ]


def retryable_error(exc: Exception) -> bool:
    text = f"{type(exc).__name__}: {exc}".casefold()
    return any(token in text for token in (
        "connect", "timeout", "429", "502", "503", "504", "temporar",
        "unavailable", "rate limit", "quota",
    ))


def run_map(frozen: Mapping[str, Any], recovery: bool = False) -> dict[str, Any]:
    manifest = HERE / "candidate-manifest-luna-v1.jsonl"
    key = f"luna:{QID}:jit_branch_map"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") == "compiled":
        return prior
    if prior and prior.get("status") in {"invalid_map", "technical_exhausted"} and not recovery:
        return prior
    start = int(prior.get("attempt", 0)) + 1 if prior else 1
    maximum = start if recovery else 3
    request = request_from_file()
    prompt = read_record(frozen["prompts"]["map"])
    messages = [
        {"role": "system", "content": prompt.strip()},
        {"role": "user", "content": render_branch_map_input(request)},
    ]
    for attempt in range(start, maximum + 1):
        artifact = HERE / "run-v1/luna" / QID / "map" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n")
        (artifact / "schema.json").write_text(json.dumps(branch_map_schema(), indent=2) + "\n")
        started = {"cell_key": key, "status": "started", "attempt": attempt,
                   **frozen["candidate"], "stage": "map"}
        append(manifest, started)
        began = time.monotonic()
        try:
            model = build_model_client(ModelChoice(**frozen["candidate"]))
            result = JitBranchMapCompiler(model, prompt).compile(request)
            (artifact / "raw-output.txt").write_text(result.raw_output)
            if result.map is not None:
                (artifact / "branch-map.json").write_text(json.dumps(result.map, indent=2, ensure_ascii=False) + "\n")
            status = "compiled" if result.raw_output.strip() and result.valid else (
                "invalid_map" if result.raw_output.strip() else "empty_output"
            )
            record = {**started, "status": status, "map_valid": result.valid,
                      "validation_errors": list(result.validation_errors),
                      "diagnostics": list(result.model_diagnostics),
                      "metrics": dict(result.metrics),
                      "latency_ms": round((time.monotonic() - began) * 1000, 3),
                      "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "provider_error",
                      "error": f"{type(exc).__name__}: {exc}",
                      "retryable": retryable_error(exc),
                      "latency_ms": round((time.monotonic() - began) * 1000, 3),
                      "artifact_dir": str(artifact.relative_to(ROOT))}
        append(manifest, record)
        print("MAP_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] in {"compiled", "invalid_map"}:
            return record
        if record["status"] == "empty_output" or record.get("retryable"):
            if attempt < maximum:
                time.sleep(2 ** attempt)
                continue
        break
    exhausted = {**record, "status": "technical_exhausted"}
    append(manifest, exhausted)
    return exhausted


def parse_answer(raw: str) -> tuple[str | None, bool, list[str]]:
    errors: list[str] = []
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        value = None
        errors.append(f"invalid JSON: {exc}")
    answer = value.get("answer") if isinstance(value, Mapping) else None
    if not isinstance(answer, str) or not answer.strip():
        answer = raw.strip() or None
        errors.append("missing answer wrapper; preserved non-empty raw output")
    return (answer.strip() if answer else None), not errors, errors


def run_revision(frozen: Mapping[str, Any], map_record: Mapping[str, Any], recovery: bool = False) -> dict[str, Any] | None:
    if map_record.get("status") != "compiled" or not map_record.get("map_valid"):
        return None
    map_path = ROOT / str(map_record["artifact_dir"]) / "branch-map.json"
    ledger = json.dumps(json.loads(map_path.read_text()), indent=2, ensure_ascii=False)
    draft = read_record(frozen["stored"]["draft"])
    messages = revision_messages(frozen, draft, ledger)
    manifest = HERE / "candidate-manifest-luna-v1.jsonl"
    key = f"luna:{QID}:exact:jit:revision"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") == "answered":
        return prior
    if prior and prior.get("status") == "technical_exhausted" and not recovery:
        return prior
    start = int(prior.get("attempt", 0)) + 1 if prior else 1
    maximum = start if recovery else 3
    schema = json.loads(read_record(frozen["prompts"]["answer_schema"]))
    for attempt in range(start, maximum + 1):
        artifact = HERE / "run-v1/luna" / QID / "exact/jit/revision" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n")
        started = {"cell_key": key, "status": "started", "attempt": attempt,
                   **frozen["candidate"], "stage": "revision"}
        append(manifest, started)
        began = time.monotonic()
        try:
            model = build_model_client(ModelChoice(**frozen["candidate"]))
            result = model.call(messages, schema=schema)
            raw = result.text or ""
            (artifact / "raw-output.txt").write_text(raw)
            answer, schema_valid, errors = parse_answer(raw)
            if answer:
                (artifact / "answer.md").write_text(answer)
            record = {**started, "status": "answered" if answer else "empty_output",
                      "answer_sha256": text_digest(answer) if answer else None,
                      "words": len(answer.split()) if answer else 0,
                      "schema_valid": schema_valid, "parse_errors": errors,
                      "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics),
                      "latency_ms": round((time.monotonic() - began) * 1000, 3),
                      "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "provider_error",
                      "error": f"{type(exc).__name__}: {exc}",
                      "retryable": retryable_error(exc),
                      "latency_ms": round((time.monotonic() - began) * 1000, 3),
                      "artifact_dir": str(artifact.relative_to(ROOT))}
        append(manifest, record)
        print("REVISION_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "answered":
            return record
        if record["status"] == "empty_output" or record.get("retryable"):
            if attempt < maximum:
                time.sleep(2 ** attempt)
                continue
        break
    exhausted = {**record, "status": "technical_exhausted"}
    append(manifest, exhausted)
    return exhausted


def score_schema() -> dict[str, Any]:
    return {"type": "object", "properties": {
        "score": {"type": "number", "minimum": 0, "maximum": 100},
        "rationale": {"type": "string"}},
        "required": ["score", "rationale"], "additionalProperties": False}


def judge_schema(frozen: Mapping[str, Any]) -> dict[str, Any]:
    item = {"type": "object", "properties": {
        "index": {"type": "integer"},
        "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]},
        "explanation": {"type": "string"}},
        "required": ["index", "status", "explanation"], "additionalProperties": False}
    guard = {"type": "object", "properties": {
        "index": {"type": "integer"},
        "status": {"type": "string", "enum": ["passed", "breached"]},
        "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}},
        "required": ["index", "status", "explanation", "exact_answer_text"], "additionalProperties": False}
    profile = {"type": "object", "properties": {
        "dimensions": {"type": "object", "properties": {name: score_schema() for name in WEIGHTS},
                       "required": list(WEIGHTS), "additionalProperties": False},
        "required_items": {"type": "array", "items": item,
                           "minItems": len(frozen["answer_required_items"]),
                           "maxItems": len(frozen["answer_required_items"])},
        "critical_guards": {"type": "array", "items": guard,
                            "minItems": len(frozen["answer_guards"]),
                            "maxItems": len(frozen["answer_guards"])},
        "material_legal_errors": {"type": "array", "items": {"type": "string"}},
        "material_omissions": {"type": "array", "items": {"type": "string"}},
        "citation_findings": {"type": "array", "items": {"type": "string"}},
        "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}},
        "overall_rationale": {"type": "string"}},
        "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors",
                     "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"],
        "additionalProperties": False}
    return {"type": "object", "properties": {
        "question_id": {"type": "string", "enum": [QID]},
        "candidates": {"type": "object", "properties": {label: profile for label in LABELS},
                       "required": list(LABELS), "additionalProperties": False},
        "preference": {"type": "string", "enum": [*LABELS, "tie"]},
        "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)},
                    "minItems": 4, "maxItems": 4},
        "comparison": {"type": "string"}},
        "required": ["question_id", "candidates", "preference", "ranking", "comparison"],
        "additionalProperties": False}


def answers_for(frozen: Mapping[str, Any], revision: Mapping[str, Any]) -> dict[str, str]:
    if revision.get("status") != "answered":
        raise RuntimeError("missing JIT final")
    jit_path = ROOT / str(revision["artifact_dir"]) / "answer.md"
    jit = jit_path.read_text()
    if text_digest(jit) != revision["answer_sha256"]:
        raise RuntimeError("JIT final changed")
    return {
        "jit": jit,
        "control": read_record(frozen["stored"]["control_final"]),
        "old_guide": read_record(frozen["stored"]["old_guide_final"]),
        "repaired_guide": read_record(frozen["stored"]["repaired_guide_final"]),
    }


def judge_prompt(frozen: Mapping[str, Any], mapping: Mapping[str, str], answers: Mapping[str, str]) -> str:
    required = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["answer_required_items"], 1))
    guards = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["answer_guards"], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[condition]}" for label, condition in mapping.items())
    return f"""{JUDGE_RUBRIC}

{question_block(frozen)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{read_record(frozen['packet']).rstrip()}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATES
{candidates}"""


def normalize(value: Mapping[str, Any], mapping: Mapping[str, str], frozen: Mapping[str, Any]) -> dict[str, Any]:
    reverse = {label: condition for label, condition in mapping.items()}
    if set(value["candidates"]) != set(LABELS) or set(value["ranking"]) != set(LABELS) or len(value["ranking"]) != 4:
        raise RuntimeError("invalid judge labels")
    profiles: dict[str, Any] = {}
    for label, condition in mapping.items():
        profile = value["candidates"][label]
        if [x["index"] for x in profile["required_items"]] != list(range(1, len(frozen["answer_required_items"]) + 1)):
            raise RuntimeError("invalid required-item indexes")
        if [x["index"] for x in profile["critical_guards"]] != list(range(1, len(frozen["answer_guards"]) + 1)):
            raise RuntimeError("invalid guard indexes")
        profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
        profiles[condition] = profile
    return {"profiles": profiles,
            "preference": value["preference"] if value["preference"] == "tie" else reverse[value["preference"]],
            "ranking": [reverse[x] for x in value["ranking"]], "comparison": value["comparison"]}


def run_judge(frozen: Mapping[str, Any], revision: Mapping[str, Any], recovery: bool = False) -> dict[str, Any]:
    manifest = HERE / "judge-manifest-sol-v1.jsonl"
    key = f"sol:{QID}:four_way_judge"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") == "complete":
        return prior
    if prior and prior.get("status") == "technical_exhausted" and not recovery:
        return prior
    answers = answers_for(frozen, revision)
    mapping = frozen["schedule"]["label_map"]
    prompt = judge_prompt(frozen, mapping, answers)
    start = int(prior.get("attempt", 0)) + 1 if prior else 1
    maximum = start if recovery else 3
    for attempt in range(start, maximum + 1):
        artifact = HERE / "run-v1/sol" / QID / "judge" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(judge_schema(frozen), indent=2) + "\n")
        (artifact / "input.txt").write_text(prompt)
        started = {"cell_key": key, "status": "started", "attempt": attempt,
                   "provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium",
                   "mapping": mapping, "answer_sha256": {k: text_digest(v) for k, v in answers.items()},
                   "prompt_sha256": text_digest(prompt)}
        append(manifest, started)
        command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"',
                   "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
                   "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix="altbench-jit-account-v2-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout)
        (artifact / "stderr.txt").write_text(completed.stderr)
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}")
            value = json.loads(output_path.read_text())
            record = {**started, "status": "complete", **normalize(value, mapping, frozen),
                      "returncode": completed.returncode,
                      "latency_ms": round((time.monotonic() - began) * 1000, 3),
                      "artifact_dir": str(artifact.relative_to(ROOT))}
        except Exception as exc:
            record = {**started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}",
                      "retryable": retryable_error(exc), "returncode": completed.returncode,
                      "latency_ms": round((time.monotonic() - began) * 1000, 3),
                      "artifact_dir": str(artifact.relative_to(ROOT))}
        append(manifest, record)
        print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "complete":
            return record
        if record.get("retryable") and attempt < maximum:
            time.sleep(2 ** attempt)
            continue
        break
    exhausted = {**record, "status": "technical_exhausted"}
    append(manifest, exhausted)
    return exhausted


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all", "recover-map", "recover-revision", "recover-judge"), default="all")
    args = parser.parse_args()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True)
        return
    frozen = load_frozen()
    load_playmaker_provider_env()
    map_record = run_map(frozen, args.phase == "recover-map")
    if args.phase == "recover-map":
        return
    revision = run_revision(frozen, map_record, args.phase == "recover-revision")
    if args.phase in {"candidates", "recover-revision"} or revision is None:
        return
    run_judge(frozen, revision, args.phase == "recover-judge")


if __name__ == "__main__":
    main()
