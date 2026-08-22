"""Run isolated parallel JIT v16 candidate waves and blind four-way judgments."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import threading
import time
from typing import Any, Mapping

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

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
LANES = ("luna", "gemini")
ARMS = ("luna_jit", "gemini_jit", "prior_control", "prior_isolated")
LABELS = tuple(f"Candidate {letter}" for letter in "ABCD")
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}
_WRITE_LOCK = threading.Lock()


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def append(path: Path, record: Mapping[str, Any]) -> None:
    with _WRITE_LOCK:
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


def request_for(frozen: Mapping[str, Any], qid: str) -> BranchMapInput:
    raw = frozen["resolved_inputs"][qid]["value"]
    return BranchMapInput(
        question=raw["question"],
        facts=tuple(BranchMapFact(**item) for item in raw["facts"]),
        sources=tuple(BranchMapSource(**item) for item in raw["sources"]),
        source_boundary=raw["source_boundary"],
    )


def question_block(frozen: Mapping[str, Any], qid: str) -> str:
    item = frozen["questions"][qid]
    facts = "\n".join(f"- {fact}" for fact in item["facts"])
    return f"QUESTION\n{item['question']}\n\nFIXED FACTS\n{facts}"


def retryable_error(exc: Exception) -> bool:
    value = f"{type(exc).__name__}: {exc}".casefold()
    return any(token in value for token in (
        "connect", "timeout", "429", "502", "503", "504", "temporar",
        "unavailable", "rate limit", "quota",
    ))


def candidate_manifest(lane: str) -> Path:
    return HERE / f"candidate-manifest-{lane}-v1.jsonl"


def run_map(frozen: Mapping[str, Any], lane: str, qid: str) -> dict[str, Any]:
    manifest = candidate_manifest(lane)
    key = f"{lane}:{qid}:map"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"compiled", "invalid_map", "technical_exhausted"}:
        return prior
    request = request_for(frozen, qid)
    prompt = read_record(frozen["prompts"]["map"])
    messages = [
        {"role": "system", "content": prompt.strip()},
        {"role": "user", "content": render_branch_map_input(request)},
    ]
    for attempt in range(1, 4):
        artifact = HERE / "run-v1" / lane / qid / "map" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n")
        (artifact / "schema.json").write_text(json.dumps(branch_map_schema(), indent=2) + "\n")
        started = {
            "cell_key": key, "status": "started", "lane": lane,
            "question": qid, "attempt": attempt, "stage": "map",
            **frozen["candidates"][lane],
        }
        append(manifest, started)
        began = time.monotonic()
        try:
            client = build_model_client(ModelChoice(**frozen["candidates"][lane]))
            result = JitBranchMapCompiler(client, prompt).compile(request)
            (artifact / "raw-output.txt").write_text(result.raw_output)
            if result.map is not None:
                (artifact / "branch-map.json").write_text(
                    json.dumps(result.map, indent=2, ensure_ascii=False) + "\n"
                )
            status = "compiled" if result.valid else (
                "invalid_map" if result.raw_output.strip() else "empty_output"
            )
            record = {
                **started, "status": status, "map_valid": result.valid,
                "validation_errors": list(result.validation_errors),
                "reference_warnings": list(result.reference_warnings),
                "diagnostics": list(result.model_diagnostics),
                "metrics": dict(result.metrics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            record = {
                **started, "status": "provider_error",
                "error": f"{type(exc).__name__}: {exc}",
                "retryable": retryable_error(exc),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        append(manifest, record)
        print("MAP_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] in {"compiled", "invalid_map"}:
            return record
        if (record["status"] == "empty_output" or record.get("retryable")) and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**record, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def handoff_from(record: Mapping[str, Any]) -> str:
    artifact = ROOT / str(record["artifact_dir"])
    map_path = artifact / "branch-map.json"
    raw_path = artifact / "raw-output.txt"
    value = json.loads(map_path.read_text()) if map_path.exists() else None
    raw = raw_path.read_text() if raw_path.exists() else ""
    diagnostics = tuple(record.get("validation_errors", ())) + tuple(record.get("reference_warnings", ()))
    return render_branch_map_handoff(value, raw, diagnostics)


def revision_messages(
    frozen: Mapping[str, Any], qid: str, draft: str, branch_map: str
) -> list[dict[str, str]]:
    user = f"""{read_record(frozen['prompts']['revision']).rstrip()}

{question_block(frozen, qid)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT JIT BRANCH MAP
{branch_map}

CANDIDATE PACKET
{read_record(frozen['packets'][qid]).rstrip()}

Return the complete final answer in `answer`."""
    return [
        {"role": "system", "content": read_record(frozen["prompts"]["core"]).rstrip()},
        {"role": "user", "content": user},
    ]


def _answer_from_value(value: Any, depth: int = 0) -> str | None:
    if depth > 4:
        return None
    if isinstance(value, Mapping):
        answer = value.get("answer")
        if isinstance(answer, str) and answer.strip():
            return answer.strip()
        for child in value.values():
            found = _answer_from_value(child, depth + 1)
            if found:
                return found
    elif isinstance(value, list):
        for child in value:
            found = _answer_from_value(child, depth + 1)
            if found:
                return found
    elif isinstance(value, str) and value.strip():
        try:
            nested = json.loads(value)
        except json.JSONDecodeError:
            return value.strip() if depth > 0 else None
        return _answer_from_value(nested, depth + 1)
    return None


def parse_answer(raw: str) -> tuple[str | None, bool, list[str]]:
    errors: list[str] = []
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        value = None
        errors.append(f"invalid JSON: {exc}")
    answer = _answer_from_value(value)
    schema_valid = isinstance(value, Mapping) and isinstance(value.get("answer"), str)
    if answer and not schema_valid:
        errors.append("usable answer recovered from extra wrapper")
    if not answer and raw.strip():
        answer = raw.strip()
        errors.append("missing answer wrapper; preserved non-empty raw output")
    return answer, schema_valid and not errors, errors


def run_revision(
    frozen: Mapping[str, Any], lane: str, qid: str, map_record: Mapping[str, Any]
) -> dict[str, Any]:
    manifest = candidate_manifest(lane)
    key = f"{lane}:{qid}:revision"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"answered", "technical_exhausted"}:
        return prior
    draft = read_record(frozen["drafts"][qid])
    messages = revision_messages(frozen, qid, draft, handoff_from(map_record))
    schema = json.loads(read_record(frozen["prompts"]["answer_schema"]))
    for attempt in range(1, 4):
        artifact = HERE / "run-v1" / lane / qid / "revision" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n")
        started = {
            "cell_key": key, "status": "started", "lane": lane,
            "question": qid, "attempt": attempt, "stage": "revision",
            "map_cell_key": map_record["cell_key"], **frozen["candidates"][lane],
        }
        append(manifest, started)
        began = time.monotonic()
        try:
            client = build_model_client(ModelChoice(**frozen["candidates"][lane]))
            result = client.call(messages, schema=schema)
            raw = result.text or ""
            (artifact / "raw-output.txt").write_text(raw)
            answer, schema_valid, errors = parse_answer(raw)
            if answer:
                (artifact / "answer.md").write_text(answer)
            record = {
                **started, "status": "answered" if answer else "empty_output",
                "answer_sha256": text_digest(answer) if answer else None,
                "words": len(answer.split()) if answer else 0,
                "schema_valid": schema_valid, "parse_errors": errors,
                "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            record = {
                **started, "status": "provider_error",
                "error": f"{type(exc).__name__}: {exc}",
                "retryable": retryable_error(exc),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        append(manifest, record)
        print("REVISION_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "answered":
            return record
        if (record["status"] == "empty_output" or record.get("retryable")) and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**record, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def score_schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "score": {"type": "number", "minimum": 0, "maximum": 100},
            "rationale": {"type": "string"},
        },
        "required": ["score", "rationale"],
        "additionalProperties": False,
    }


def judge_schema(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    item = {
        "type": "object",
        "properties": {
            "index": {"type": "integer"},
            "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]},
            "explanation": {"type": "string"},
        },
        "required": ["index", "status", "explanation"],
        "additionalProperties": False,
    }
    guard = {
        "type": "object",
        "properties": {
            "index": {"type": "integer"},
            "status": {"type": "string", "enum": ["passed", "breached"]},
            "explanation": {"type": "string"},
            "exact_answer_text": {"type": "string"},
        },
        "required": ["index", "status", "explanation", "exact_answer_text"],
        "additionalProperties": False,
    }
    profile = {
        "type": "object",
        "properties": {
            "dimensions": {
                "type": "object",
                "properties": {name: score_schema() for name in WEIGHTS},
                "required": list(WEIGHTS), "additionalProperties": False,
            },
            "required_items": {"type": "array", "items": item, "minItems": len(frozen["required_items"][qid]), "maxItems": len(frozen["required_items"][qid])},
            "critical_guards": {"type": "array", "items": guard, "minItems": len(frozen["critical_guards"][qid]), "maxItems": len(frozen["critical_guards"][qid])},
            "material_legal_errors": {"type": "array", "items": {"type": "string"}},
            "material_omissions": {"type": "array", "items": {"type": "string"}},
            "citation_findings": {"type": "array", "items": {"type": "string"}},
            "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}},
            "overall_rationale": {"type": "string"},
        },
        "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"],
        "additionalProperties": False,
    }
    return {
        "type": "object",
        "properties": {
            "question_id": {"type": "string", "enum": [qid]},
            "candidates": {"type": "object", "properties": {label: profile for label in LABELS}, "required": list(LABELS), "additionalProperties": False},
            "preference": {"type": "string", "enum": [*LABELS, "tie"]},
            "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)}, "minItems": 4, "maxItems": 4},
            "comparison": {"type": "string"},
        },
        "required": ["question_id", "candidates", "preference", "ranking", "comparison"],
        "additionalProperties": False,
    }


def answer_texts(frozen: Mapping[str, Any], qid: str) -> dict[str, str] | None:
    values: dict[str, str] = {}
    for lane, arm in (("luna", "luna_jit"), ("gemini", "gemini_jit")):
        record = latest(candidate_manifest(lane)).get(f"{lane}:{qid}:revision")
        if not record or record.get("status") != "answered":
            return None
        values[arm] = (ROOT / record["artifact_dir"] / "answer.md").read_text()
    values["prior_control"] = read_record(frozen["prior_answers"][qid]["control"])
    values["prior_isolated"] = read_record(frozen["prior_answers"][qid]["isolated"])
    return values


def judge_prompt(frozen: Mapping[str, Any], qid: str, answers: Mapping[str, str]) -> str:
    mapping = frozen["schedule"][qid]["label_map"]
    required = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["required_items"][qid], 1))
    guards = "\n".join(f"{i}. {v}" for i, v in enumerate(frozen["critical_guards"][qid], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[arm]}" for label, arm in mapping.items())
    return f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Do not infer model, provider, prompt, treatment, experiment, runtime, or token identity. Use only this question's fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

For each candidate, return every required item and critical guard exactly once and in index order. Record material errors, omissions, citation problems, and changed facts. Only after independent scoring, select the best candidate or tie and rank all four labels.

{question_block(frozen, qid)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{read_record(frozen['packets'][qid]).rstrip()}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATES
{candidates}"""


def normalize_judgment(value: Mapping[str, Any], frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    mapping = frozen["schedule"][qid]["label_map"]
    reverse = {label: arm for label, arm in mapping.items()}
    if set(value["candidates"]) != set(LABELS) or set(value["ranking"]) != set(LABELS):
        raise RuntimeError("invalid judge labels")
    profiles: dict[str, Any] = {}
    for label, arm in mapping.items():
        profile = value["candidates"][label]
        if [x["index"] for x in profile["required_items"]] != list(range(1, len(frozen["required_items"][qid]) + 1)):
            raise RuntimeError("invalid required-item indexes")
        if [x["index"] for x in profile["critical_guards"]] != list(range(1, len(frozen["critical_guards"][qid]) + 1)):
            raise RuntimeError("invalid guard indexes")
        profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
        profiles[arm] = profile
    preference = value["preference"] if value["preference"] == "tie" else reverse[value["preference"]]
    return {"profiles": profiles, "preference": preference, "ranking": [reverse[x] for x in value["ranking"]], "comparison": value["comparison"]}


def run_judge(frozen: Mapping[str, Any], qid: str) -> dict[str, Any] | None:
    answers = answer_texts(frozen, qid)
    if answers is None:
        return None
    manifest = HERE / "judge-manifest-sol-v1.jsonl"
    key = f"sol:{qid}:judge"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted"}:
        return prior
    prompt = judge_prompt(frozen, qid, answers)
    for attempt in range(1, 4):
        artifact = HERE / "run-v1" / "judge" / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(judge_schema(frozen, qid), indent=2) + "\n")
        (artifact / "input.txt").write_text(prompt)
        started = {
            "cell_key": key, "status": "started", "question": qid,
            "attempt": attempt, **frozen["judge"],
            "mapping": frozen["schedule"][qid]["label_map"],
            "answer_sha256": {arm: text_digest(answer) for arm, answer in answers.items()},
            "prompt_sha256": text_digest(prompt),
        }
        append(manifest, started)
        command = [
            "codex", "exec", "--model", frozen["judge"]["model"],
            "-c", 'model_reasoning_effort="medium"', "--ephemeral",
            "--skip-git-repo-check", "--sandbox", "read-only",
            "--output-schema", str(schema_path.resolve()),
            "--output-last-message", str(output_path.resolve()), "-",
        ]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix=f"altbench-jit-v16-{qid.lower()}-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout)
        (artifact / "stderr.txt").write_text(completed.stderr)
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}")
            normalized = normalize_judgment(json.loads(output_path.read_text()), frozen, qid)
            record = {
                **started, "status": "complete", **normalized,
                "returncode": completed.returncode,
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            record = {
                **started, "status": "judge_error",
                "error": f"{type(exc).__name__}: {exc}",
                "returncode": completed.returncode,
                "retryable": completed.returncode != 0,
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        append(manifest, record)
        print("JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "complete":
            return record
        if record.get("retryable") and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**record, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def parallel(calls: list[tuple[Any, ...]], fn: Any, workers: int) -> list[Any]:
    results = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(fn, *args): args for args in calls}
        for future in as_completed(futures):
            results.append(future.result())
    return results


def run_candidates(frozen: Mapping[str, Any]) -> None:
    map_calls = [(frozen, lane, qid) for lane in LANES for qid in QUESTIONS]
    map_results = parallel(map_calls, run_map, 8)
    by_cell = {(row["lane"], row["question"]): row for row in map_results}
    revision_calls = [
        (frozen, lane, qid, by_cell[(lane, qid)])
        for lane in LANES for qid in QUESTIONS
    ]
    parallel(revision_calls, run_revision, 8)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge", "all"), default="all")
    args = parser.parse_args()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True)
        return
    frozen = load_frozen()
    load_playmaker_provider_env()
    if args.phase in {"candidates", "all"}:
        run_candidates(frozen)
    if args.phase in {"judge", "all"}:
        parallel([(frozen, qid) for qid in QUESTIONS], run_judge, 4)


if __name__ == "__main__":
    main()
