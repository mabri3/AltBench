"""Run 24 blind judgments over three evaluator-context conditions."""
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
BASE_PATH = ROOT / "experiments/jit-revision-v16-answerable-rest-v1/run_experiment_v1.py"
spec = importlib.util.spec_from_file_location("compact_eval_base", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load prior runner")
base = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = base
spec.loader.exec_module(base)

WEIGHTS = base.WEIGHTS
CONDITIONS = ("full_authority", "compact_key", "compact_reference")
REPETITIONS = (1, 2)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def append(path: Path, record: Mapping[str, Any]) -> None:
    with path.open("a") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")


def latest(path: Path) -> dict[str, dict[str, Any]]:
    values: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                value = json.loads(line)
                values[value["cell_key"]] = value
    return values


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


def question_block(frozen: Mapping[str, Any], qid: str) -> str:
    item = frozen["questions"][qid]
    facts = "\n".join(f"- {fact}" for fact in item["facts"])
    return f"QUESTION\n{item['question']}\n\nFIXED FACTS\n{facts}"


def without_reference(package: str) -> str:
    before, marker, rest = package.partition("\n## Reference Answer\n")
    if not marker:
        raise RuntimeError("reference heading missing")
    _, marker, boundary = rest.partition("\n## Source Boundary\n")
    if not marker:
        raise RuntimeError("source-boundary heading missing")
    return before.rstrip() + "\n\n## Source Boundary\n" + boundary


def answer_texts(frozen: Mapping[str, Any], qid: str) -> dict[str, str]:
    return {
        arm: read_record(frozen["selected_answers"][qid][arm])
        for arm in frozen["arms"]
    }


def context_block(frozen: Mapping[str, Any], qid: str, condition: str) -> str:
    if condition == "full_authority":
        required = "\n".join(
            f"{index}. {value}"
            for index, value in enumerate(frozen["required_items"][qid], 1)
        )
        guards = "\n".join(
            f"{index}. {value}"
            for index, value in enumerate(frozen["critical_guards"][qid], 1)
        )
        return (
            "SUPPLIED CURRENT OFFICIAL AUTHORITY\n"
            + read_record(frozen["packets"][qid]).rstrip()
            + "\n\nPRIVATE REQUIRED ITEMS\n" + required
            + "\n\nPRIVATE CRITICAL GUARDS\n" + guards
        )
    package = read_record(frozen["evaluator_packages"][qid]).rstrip()
    if condition == "compact_key":
        package = without_reference(package).rstrip()
    return "PRIVATE EVALUATOR PACKAGE\n" + package


def judge_prompt(
    frozen: Mapping[str, Any], qid: str, condition: str, repetition: int,
    answers: Mapping[str, str],
) -> str:
    mapping = frozen["schedule"][condition][str(repetition)][qid]["label_map"]
    candidates = "\n\n".join(
        f"{label}:\n{answers[arm].rstrip()}" for label, arm in mapping.items()
    )
    return f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Do not infer model, provider, prompt, treatment, experiment, runtime, or token identity. Use only this question's fixed facts and supplied evaluator context. Do not research or apply law outside this packet. Do not grade wording similarity to an exemplar; accept legally equivalent wording and organization.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

For each candidate, return every required item and critical guard exactly once and in index order. Record material errors, omissions, citation problems, and changed facts. Only after independent scoring, select the best candidate or tie and rank all three labels.

{question_block(frozen, qid)}

{context_block(frozen, qid, condition)}

CANDIDATES
{candidates}"""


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
            "required_items": {"type": "array", "items": item,
                "minItems": len(frozen["required_items"][qid]),
                "maxItems": len(frozen["required_items"][qid])},
            "critical_guards": {"type": "array", "items": guard,
                "minItems": len(frozen["critical_guards"][qid]),
                "maxItems": len(frozen["critical_guards"][qid])},
            "material_legal_errors": {"type": "array", "items": {"type": "string"}},
            "material_omissions": {"type": "array", "items": {"type": "string"}},
            "citation_findings": {"type": "array", "items": {"type": "string"}},
            "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}},
            "overall_rationale": {"type": "string"},
        },
        "required": ["dimensions", "required_items", "critical_guards",
            "material_legal_errors", "material_omissions", "citation_findings",
            "invented_or_changed_facts", "overall_rationale"],
        "additionalProperties": False,
    }
    labels = frozen["labels"]
    return {
        "type": "object",
        "properties": {
            "question_id": {"type": "string", "enum": [qid]},
            "candidates": {"type": "object",
                "properties": {label: profile for label in labels},
                "required": labels, "additionalProperties": False},
            "preference": {"type": "string", "enum": [*labels, "tie"]},
            "ranking": {"type": "array", "items": {"type": "string", "enum": labels},
                "minItems": 3, "maxItems": 3},
            "comparison": {"type": "string"},
        },
        "required": ["question_id", "candidates", "preference", "ranking", "comparison"],
        "additionalProperties": False,
    }


def normalize(value: Mapping[str, Any], frozen: Mapping[str, Any], qid: str,
              condition: str, repetition: int) -> dict[str, Any]:
    mapping = frozen["schedule"][condition][str(repetition)][qid]["label_map"]
    reverse = {label: arm for label, arm in mapping.items()}
    labels = set(frozen["labels"])
    if set(value["candidates"]) != labels or set(value["ranking"]) != labels:
        raise RuntimeError("invalid judge labels")
    profiles: dict[str, Any] = {}
    for label, arm in mapping.items():
        profile = value["candidates"][label]
        if [x["index"] for x in profile["required_items"]] != list(range(1, len(frozen["required_items"][qid]) + 1)):
            raise RuntimeError("invalid required-item indexes")
        if [x["index"] for x in profile["critical_guards"]] != list(range(1, len(frozen["critical_guards"][qid]) + 1)):
            raise RuntimeError("invalid guard indexes")
        profile["aggregate"] = round(sum(
            float(profile["dimensions"][name]["score"]) * weight
            for name, weight in WEIGHTS.items()
        ), 3)
        profiles[arm] = profile
    preference = value["preference"] if value["preference"] == "tie" else reverse[value["preference"]]
    return {
        "profiles": profiles,
        "preference": preference,
        "ranking": [reverse[label] for label in value["ranking"]],
        "comparison": value["comparison"],
    }


def retryable(returncode: int, stderr: str) -> bool:
    value = stderr.casefold()
    return returncode != 0 and any(token in value for token in (
        "connect", "timeout", "429", "502", "503", "504", "temporar",
        "unavailable", "rate limit", "quota",
    ))


def token_usage(stderr: str) -> int | None:
    matches = re.findall(r"(?im)^tokens used\s*[:\n]\s*([0-9,]+)", stderr)
    return int(matches[-1].replace(",", "")) if matches else None


def run_cell(frozen: Mapping[str, Any], condition: str, repetition: int, qid: str) -> dict[str, Any]:
    manifest = HERE / "judge-manifest-sol-v1.jsonl"
    key = f"{condition}:r{repetition}:{qid}"
    prior = latest(manifest).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted"}:
        return prior
    answers = answer_texts(frozen, qid)
    prompt = judge_prompt(frozen, qid, condition, repetition, answers)
    schema = judge_schema(frozen, qid)
    for attempt in range(1, 4):
        artifact = HERE / "run-v1" / condition / f"repeat-{repetition}" / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(schema, indent=2) + "\n")
        (artifact / "input.txt").write_text(prompt)
        started = {
            "cell_key": key, "status": "started", "condition": condition,
            "repetition": repetition, "question": qid, "attempt": attempt,
            **frozen["judge"],
            "mapping": frozen["schedule"][condition][str(repetition)][qid]["label_map"],
            "answer_sha256": {arm: text_digest(answer) for arm, answer in answers.items()},
            "prompt_sha256": text_digest(prompt), "prompt_characters": len(prompt),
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
        with tempfile.TemporaryDirectory(prefix=f"altbench-compact-eval-{qid.lower()}-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True,
                capture_output=True, cwd=temporary)
        latency = round((time.monotonic() - began) * 1000, 3)
        (artifact / "stdout.txt").write_text(completed.stdout)
        (artifact / "stderr.txt").write_text(completed.stderr)
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"Sol returned {completed.returncode}")
            normalized = normalize(json.loads(output_path.read_text()), frozen, qid, condition, repetition)
            record = {
                **started, "status": "complete", **normalized,
                "returncode": completed.returncode, "latency_ms": latency,
                "output_characters": len(output_path.read_text()),
                "reported_total_tokens": token_usage(completed.stderr),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            record = {
                **started, "status": "judge_error",
                "error": f"{type(exc).__name__}: {exc}",
                "returncode": completed.returncode,
                "retryable": retryable(completed.returncode, completed.stderr),
                "latency_ms": latency, "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        append(manifest, record)
        print("JUDGE_DONE " + json.dumps({
            "cell_key": key, "status": record["status"],
            "attempt": attempt, "latency_ms": latency,
        }, sort_keys=True), flush=True)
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
    parser.add_argument("--phase", choices=("check", "judge"), default="judge")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True)
        return
    frozen = load_frozen()
    calls = [
        (frozen, condition, repetition, qid)
        for condition in CONDITIONS for repetition in REPETITIONS
        for qid in frozen["questions"]
    ]
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {executor.submit(run_cell, *call): call for call in calls}
        for future in as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
