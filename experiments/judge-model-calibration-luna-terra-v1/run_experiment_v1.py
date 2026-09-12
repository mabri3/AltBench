from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_PATH = ROOT / "experiments/w1c-compact-evaluator-package-v1/run_experiment_v1.py"
spec = importlib.util.spec_from_file_location("judge_calibration_base", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load prior runner")
base = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = base
spec.loader.exec_module(base)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def append(path: Path, value: Mapping[str, Any]) -> None:
    with path.open("a") as handle:
        handle.write(json.dumps(value, ensure_ascii=False, sort_keys=True) + "\n")


def latest(path: Path) -> dict[str, dict[str, Any]]:
    values: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                value = json.loads(line)
                values[value["cell_key"]] = value
    return values


def load_frozen(version: int = 1) -> dict[str, Any]:
    frozen = json.loads((HERE / f"freeze-manifest-v{version}.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for record in frozen["inputs"].values():
        if digest(ROOT / record["path"]) != record["sha256"]:
            raise RuntimeError(f"frozen input changed: {record['path']}")
    for record in frozen["evaluator_packages"].values():
        if digest(ROOT / record["path"]) != record["sha256"]:
            raise RuntimeError(f"frozen package changed: {record['path']}")
    return frozen


def read_answer(record: Mapping[str, Any]) -> str:
    path = ROOT / str(record["path"])
    if digest(path) != record["sha256"]:
        raise RuntimeError(f"stored answer changed: {path}")
    return path.read_text()


def without_reference(package: str) -> str:
    before, marker, rest = package.partition("\n## Reference Answer\n")
    if not marker:
        raise RuntimeError("reference heading missing")
    _, marker, boundary = rest.partition("\n## Source Boundary\n")
    if not marker:
        raise RuntimeError("source boundary missing")
    return before.rstrip() + "\n\n## Source Boundary\n" + boundary


def reference_only(package: str) -> str:
    _, marker, rest = package.partition("\n## Reference Answer\n")
    if not marker:
        raise RuntimeError("reference heading missing")
    answer, marker, _ = rest.partition("\n## Source Boundary\n")
    if not marker or not answer.strip():
        raise RuntimeError("reference answer boundary missing")
    return "# Reviewed Sample Answer\n\n" + answer.strip() + "\n"


def make_prompt(frozen: Mapping[str, Any], qid: str, context: str, repetition: int) -> tuple[str, dict[str, str]]:
    prompt_key = "similarity_prompt_v5" if context == "package_similarity" else ("benchmark_prompt_v4" if context == "package_model_benchmark" else ("evaluator_prompt" if context == "package_only" else "sample_only_prompt"))
    instruction = (ROOT / frozen["inputs"][prompt_key]["path"]).read_text()
    package = (ROOT / frozen["evaluator_packages"][qid]["path"]).read_text()
    if context == "package_only":
        package = without_reference(package)
    elif context == "sample_only":
        package = reference_only(package)
    item = frozen["questions"][qid]
    facts = "\n".join(f"- {fact}" for fact in item["facts"])
    mapping = frozen["schedule"][context][str(repetition)][qid]
    answers = {
        arm: read_answer(frozen["selected_answers"][qid][arm])
        for arm in frozen["arms"]
    }
    candidates = "\n\n".join(
        f"{label}:\n{answers[arm].rstrip()}" for label, arm in mapping.items()
    )
    prompt = f"""{instruction.rstrip()}

QUESTION
{item['question']}

FIXED FACTS
{facts}

PRIVATE EVALUATION CONTEXT
{package.rstrip()}

CANDIDATES
{candidates}
"""
    return prompt, answers


def score_schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}},
        "required": ["score", "rationale"], "additionalProperties": False,
    }


def sample_only_schema(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    profile = {
        "type": "object",
        "properties": {
            "dimensions": {"type": "object", "properties": {name: score_schema() for name in base.WEIGHTS}, "required": list(base.WEIGHTS), "additionalProperties": False},
            "material_legal_errors": {"type": "array", "items": {"type": "string"}},
            "material_omissions": {"type": "array", "items": {"type": "string"}},
            "citation_findings": {"type": "array", "items": {"type": "string"}},
            "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}},
            "overall_rationale": {"type": "string"},
        },
        "required": ["dimensions", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"],
        "additionalProperties": False,
    }
    labels = frozen["labels"]
    return {
        "type": "object",
        "properties": {
            "question_id": {"type": "string", "enum": [qid]},
            "candidates": {"type": "object", "properties": {label: profile for label in labels}, "required": labels, "additionalProperties": False},
            "preference": {"type": "string", "enum": [*labels, "tie"]},
            "ranking": {"type": "array", "items": {"type": "string", "enum": labels}, "minItems": 3, "maxItems": 3},
            "comparison": {"type": "string"},
        },
        "required": ["question_id", "candidates", "preference", "ranking", "comparison"],
        "additionalProperties": False,
    }


def normalize_sample(value: Mapping[str, Any], frozen: Mapping[str, Any], qid: str, context: str, repetition: int) -> dict[str, Any]:
    mapping = frozen["schedule"][context][str(repetition)][qid]
    reverse = {label: arm for label, arm in mapping.items()}
    labels = set(frozen["labels"])
    if set(value["candidates"]) != labels or set(value["ranking"]) != labels:
        raise RuntimeError("invalid judge labels")
    profiles: dict[str, Any] = {}
    for label, arm in mapping.items():
        profile = value["candidates"][label]
        profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in base.WEIGHTS.items()), 3)
        profiles[arm] = profile
    preference = value["preference"] if value["preference"] == "tie" else reverse[value["preference"]]
    return {"profiles": profiles, "preference": preference, "ranking": [reverse[label] for label in value["ranking"]], "comparison": value["comparison"]}


def normalize_package(value: Mapping[str, Any], frozen: Mapping[str, Any], qid: str, context: str, repetition: int) -> dict[str, Any]:
    mapping = frozen["schedule"][context][str(repetition)][qid]
    reverse = {label: arm for label, arm in mapping.items()}
    labels = set(frozen["labels"])
    if set(value["candidates"]) != labels or set(value["ranking"]) != labels:
        raise RuntimeError("invalid judge labels")
    profiles: dict[str, Any] = {}
    for label, arm in mapping.items():
        profile = value["candidates"][label]
        if [item["index"] for item in profile["required_items"]] != list(range(1, len(frozen["required_items"][qid]) + 1)):
            raise RuntimeError("invalid required-item indexes")
        if [item["index"] for item in profile["critical_guards"]] != list(range(1, len(frozen["critical_guards"][qid]) + 1)):
            raise RuntimeError("invalid guard indexes")
        profile["aggregate"] = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in base.WEIGHTS.items()), 3)
        profiles[arm] = profile
    preference = value["preference"] if value["preference"] == "tie" else reverse[value["preference"]]
    return {"profiles": profiles, "preference": preference, "ranking": [reverse[label] for label in value["ranking"]], "comparison": value["comparison"]}


def token_usage(stderr: str) -> int | None:
    matches = re.findall(r"(?im)^tokens used\s*[:\n]\s*([0-9,]+)", stderr)
    return int(matches[-1].replace(",", "")) if matches else None


def retryable(returncode: int, stderr: str) -> bool:
    lowered = stderr.casefold()
    return returncode != 0 and any(value in lowered for value in (
        "connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit",
    ))


def run_cell(frozen: Mapping[str, Any], model_key: str, context: str, repetition: int, qid: str, version: int = 1) -> dict[str, Any]:
    manifest = HERE / f"judge-manifest-{model_key}-v{version}.jsonl"
    key = f"{model_key}:{context}:r{repetition}:{qid}"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") == "complete":
        return prior
    if prior and prior.get("status") == "technical_exhausted" and prior.get("returncode") == 0 and "KeyError: 'label_map'" in prior.get("error", ""):
        output_path = ROOT / prior["artifact_dir"] / "output.json"
        normalized = normalize_package(json.loads(output_path.read_text()), frozen, qid, context, repetition)
        recovered = {**prior, **normalized, "status": "complete", "local_recovery": "normalize direct frozen label map; no model retry"}
        append(manifest, recovered)
        print("LOCAL_RECOVERY " + json.dumps({"cell_key": key, "status": "complete"}), flush=True)
        return recovered
    if prior and prior.get("status") == "technical_exhausted":
        return prior
    prompt, answers = make_prompt(frozen, qid, context, repetition)
    schema = base.judge_schema(frozen, qid) if context in ("package_only", "package_model_benchmark", "package_similarity") else sample_only_schema(frozen, qid)
    model = frozen["models"][model_key]
    for attempt in range(1, 4):
        artifact = HERE / f"run-v{version}" / model_key / context / f"repeat-{repetition}" / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(schema, indent=2) + "\n")
        (artifact / "input.txt").write_text(prompt)
        started = {
            "cell_key": key, "status": "started", "model_key": model_key,
            "context": context, "repetition": repetition, "question": qid,
            "attempt": attempt, **model,
            "mapping": frozen["schedule"][context][str(repetition)][qid],
            "answer_sha256": {arm: text_digest(answer) for arm, answer in answers.items()},
            "prompt_sha256": text_digest(prompt), "prompt_characters": len(prompt),
        }
        append(manifest, started)
        command = [
            "codex", "exec", "--model", model["model"],
            "-c", f'model_reasoning_effort="{model["effort"]}"', "--ephemeral",
            "--skip-git-repo-check", "--sandbox", "read-only",
            "--output-schema", str(schema_path.resolve()),
            "--output-last-message", str(output_path.resolve()), "-",
        ]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix=f"altbench-judge-{model_key}-{qid.lower()}-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        latency_ms = round((time.monotonic() - began) * 1000, 3)
        (artifact / "stdout.txt").write_text(completed.stdout)
        (artifact / "stderr.txt").write_text(completed.stderr)
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"judge returned {completed.returncode}")
            value = json.loads(output_path.read_text())
            normalized = normalize_package(value, frozen, qid, context, repetition) if context in ("package_only", "package_model_benchmark", "package_similarity") else normalize_sample(value, frozen, qid, context, repetition)
            record = {
                **started, "status": "complete", **normalized,
                "returncode": completed.returncode, "latency_ms": latency_ms,
                "output_characters": len(output_path.read_text()),
                "reported_total_tokens": token_usage(completed.stderr),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            record = {
                **started, "status": "judge_error", "error": f"{type(exc).__name__}: {exc}",
                "returncode": completed.returncode, "retryable": retryable(completed.returncode, completed.stderr),
                "latency_ms": latency_ms, "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        append(manifest, record)
        print("JUDGE_DONE " + json.dumps({"cell_key": key, "status": record["status"], "attempt": attempt}), flush=True)
        if record["status"] == "complete":
            return record
        if record.get("retryable") and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**record, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=("sol", "sol_light", "luna", "terra"), required=True)
    parser.add_argument("--context", choices=("package_only", "sample_only", "package_model_benchmark", "package_similarity"), required=True)
    parser.add_argument("--repetition", type=int, choices=(1, 2), required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--version", type=int, choices=(1, 2, 4, 5, 6), default=1)
    args = parser.parse_args()
    frozen = load_frozen(args.version)
    calls = [(frozen, args.model, args.context, args.repetition, qid, args.version) for qid in frozen["questions"]]
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = [executor.submit(run_cell, *call) for call in calls]
        for future in as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
