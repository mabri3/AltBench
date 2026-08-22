"""Run one fresh counteroffer JIT map, revision, and absolute score."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any, Mapping

from altbench.jit_branch_map import branch_map_schema, render_branch_map_input
from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_DIR = ROOT / "experiments/jit-revision-v16-answerable-rest-v1"
QID = "W1C-COUNTEROFFER"
LANE = "luna"
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_module("jit_counteroffer_loop_base", BASE_DIR / "run_experiment_v1.py")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def record(path: Path) -> dict[str, str]:
    path = path.resolve()
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def read_record(value: Mapping[str, Any]) -> str:
    path = ROOT / str(value["path"])
    if digest(path) != value["sha256"]:
        raise RuntimeError(f"stored artifact changed: {path}")
    return path.read_text()


def iteration_dir(number: int) -> Path:
    return HERE / "iterations" / f"{number:03d}"


def append_jsonl(path: Path, value: Mapping[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(value), sort_keys=True, ensure_ascii=False) + "\n")


def prepare(number: int, prompt_path: Path) -> None:
    target = iteration_dir(number)
    if target.exists() or not 1 <= number <= 100:
        raise RuntimeError("invalid or existing iteration")
    source = json.loads((BASE_DIR / "freeze-manifest-v1.json").read_text())
    prompt_path = prompt_path.resolve()
    frozen = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "iteration": number,
        "status": "frozen",
        "frozen_at": "2026-08-22",
        "candidates": {LANE: source["candidates"][LANE]},
        "judge": source["judge"],
        "questions": {QID: source["questions"][QID]},
        "packets": {QID: source["packets"][QID]},
        "drafts": {QID: source["drafts"][QID]},
        "prompts": {
            "map": record(prompt_path),
            "revision": source["prompts"]["revision"],
            "core": source["prompts"]["core"],
            "answer_schema": source["prompts"]["answer_schema"],
        },
        "resolved_inputs": {QID: source["resolved_inputs"][QID]},
        "required_items": {QID: source["required_items"][QID]},
        "critical_guards": {QID: source["critical_guards"][QID]},
        "expected_calls": {"map_successes": 1, "revision_successes": 1, "judge_successes": 1},
        "stop_rule": {"legal_accuracy_at_least": 95, "maximum_completed_iterations": 100},
    }
    stable_paths = [
        prompt_path,
        ROOT / frozen["prompts"]["revision"]["path"],
        ROOT / frozen["prompts"]["core"]["path"],
        ROOT / frozen["prompts"]["answer_schema"]["path"],
        ROOT / frozen["packets"][QID]["path"],
        ROOT / frozen["drafts"][QID]["path"],
        ROOT / "src/altbench/jit_branch_map.py",
        BASE_DIR / "run_experiment_v1.py",
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "run_iteration_v1.py",
    ]
    frozen["frozen_artifacts"] = {
        str(path.resolve().relative_to(ROOT)): digest(path.resolve()) for path in stable_paths
    }
    target.mkdir(parents=True)
    (target / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2) + "\n")
    print(json.dumps({"status": "FROZEN", "iteration": number, "prompt": frozen["prompts"]["map"]}, indent=2))


def load_frozen(number: int) -> dict[str, Any]:
    return json.loads((iteration_dir(number) / "freeze-manifest-v1.json").read_text())


def check(number: int) -> None:
    target = iteration_dir(number)
    frozen = load_frozen(number)
    if frozen["status"] != "frozen" or frozen["iteration"] != number:
        raise RuntimeError("invalid iteration freeze")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if any((target / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "score-v1")):
        raise RuntimeError("output already exists")
    if frozen["candidates"][LANE] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}:
        raise RuntimeError("candidate model changed")
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge model changed")
    if set(frozen["questions"]) != {QID} or set(frozen["resolved_inputs"]) != {QID}:
        raise RuntimeError("unauthorized question scheduled")
    prompt = read_record(frozen["prompts"]["map"])
    original = (ROOT / "prompts/jit-branch-map.md").read_text()
    added = "\n".join(line for line in prompt.splitlines() if line not in original.splitlines())
    forbidden = ("W1C", "counteroffer", "FCRA", "Regulation B", "Regulation V", "1681", "1022", "$15,000", "14.99")
    if not added.strip() or any(value.casefold() in added.casefold() for value in forbidden):
        raise RuntimeError("map-prompt change is absent or question-specific")
    request = base.request_for(frozen, QID)
    source_ids = {item.id for item in request.sources}
    fact_ids = {item.id for item in request.facts}
    if not {"A1", "A2", "A3", "A11", "A14", "A18", "A19"} <= source_ids or not {"F2", "F3", "F4", "F5", "F6"} <= fact_ids:
        raise RuntimeError("source or fact coverage failed")
    json.dumps(branch_map_schema())
    json.loads(read_record(frozen["prompts"]["answer_schema"]))
    candidate_text = "\n".join((
        prompt,
        render_branch_map_input(request),
        read_record(frozen["prompts"]["revision"]),
        read_record(frozen["prompts"]["core"]),
        read_record(frozen["packets"][QID]),
        read_record(frozen["drafts"][QID]),
    ))
    private = frozen["required_items"][QID] + frozen["critical_guards"][QID]
    if any(value in candidate_text for value in private):
        raise RuntimeError("private evaluator control leaked")
    print(json.dumps({
        "status": "PASS", "iteration": number, "planned_calls": 3,
        "generic_prompt": True, "source_coverage": True,
        "private_controls_hidden": True, "fresh_context_per_call": True,
    }, indent=2))


def candidates(number: int) -> None:
    target = iteration_dir(number)
    frozen = load_frozen(number)
    base.HERE = target
    load_playmaker_provider_env()
    map_result = base.run_map(frozen, LANE, QID)
    if map_result["status"] not in {"compiled", "invalid_map"}:
        raise RuntimeError(f"map failed: {map_result}")
    revision_result = base.run_revision(frozen, LANE, QID, map_result)
    if revision_result["status"] != "answered":
        raise RuntimeError(f"revision failed: {revision_result}")


def score_schema(frozen: Mapping[str, Any]) -> dict[str, Any]:
    score = {
        "type": "object",
        "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}},
        "required": ["score", "rationale"], "additionalProperties": False,
    }
    item = {
        "type": "object",
        "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}},
        "required": ["index", "status", "explanation"], "additionalProperties": False,
    }
    guard = {
        "type": "object",
        "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}},
        "required": ["index", "status", "explanation", "exact_answer_text"], "additionalProperties": False,
    }
    profile = {
        "type": "object",
        "properties": {
            "dimensions": {"type": "object", "properties": {name: score for name in WEIGHTS}, "required": list(WEIGHTS), "additionalProperties": False},
            "required_items": {"type": "array", "items": item, "minItems": 6, "maxItems": 6},
            "critical_guards": {"type": "array", "items": guard, "minItems": 4, "maxItems": 4},
            "material_legal_errors": {"type": "array", "items": {"type": "string"}},
            "material_omissions": {"type": "array", "items": {"type": "string"}},
            "citation_findings": {"type": "array", "items": {"type": "string"}},
            "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}},
            "overall_rationale": {"type": "string"},
        },
        "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"],
        "additionalProperties": False,
    }
    return {"type": "object", "properties": {"candidate": profile}, "required": ["candidate"], "additionalProperties": False}


def judge_prompt(frozen: Mapping[str, Any], answer: str) -> str:
    required = "\n".join(f"{i}. {value}" for i, value in enumerate(frozen["required_items"][QID], 1))
    guards = "\n".join(f"{i}. {value}" for i, value in enumerate(frozen["critical_guards"][QID], 1))
    return f"""You are an isolated legal-work judge. Score neutral Candidate A independently. Do not infer model, provider, prompt, treatment, experiment, runtime, or token identity. Use only the fixed facts and supplied official authority. Do not research or apply law outside this packet.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.

Return every required item and critical guard exactly once and in index order. Record material errors, omissions, citation problems, and changed facts.

{base.question_block(frozen, QID)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{read_record(frozen['packets'][QID]).rstrip()}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATE A
{answer}"""


def prepare_score(number: int) -> None:
    target = iteration_dir(number)
    frozen = load_frozen(number)
    manifest = target / "candidate-manifest-luna-v1.jsonl"
    revision = base.latest(manifest).get(f"{LANE}:{QID}:revision")
    if not revision or revision.get("status") != "answered":
        raise RuntimeError("usable frozen answer absent")
    answer_path = ROOT / revision["artifact_dir"] / "answer.md"
    score_dir = target / "score-v1"
    if score_dir.exists():
        raise RuntimeError("score output exists")
    answer = answer_path.read_text()
    prompt = judge_prompt(frozen, answer)
    score_dir.mkdir()
    (score_dir / "prompt-v1.txt").write_text(prompt)
    (score_dir / "judge-schema-v1.json").write_text(json.dumps(score_schema(frozen), indent=2) + "\n")
    score_freeze = {
        "status": "frozen", "iteration": number, "judge": frozen["judge"],
        "answer": record(answer_path), "iteration_freeze_sha256": digest(target / "freeze-manifest-v1.json"),
        "prompt_sha256": text_digest(prompt), "schema_sha256": digest(score_dir / "judge-schema-v1.json"),
    }
    (score_dir / "freeze-manifest-v1.json").write_text(json.dumps(score_freeze, indent=2) + "\n")
    print(json.dumps({"status": "SCORE_FROZEN", "iteration": number, "answer": score_freeze["answer"]}, indent=2))


def check_score(number: int) -> None:
    target = iteration_dir(number)
    score_dir = target / "score-v1"
    frozen = json.loads((score_dir / "freeze-manifest-v1.json").read_text())
    if digest(ROOT / frozen["answer"]["path"]) != frozen["answer"]["sha256"]:
        raise RuntimeError("answer changed")
    if digest(target / "freeze-manifest-v1.json") != frozen["iteration_freeze_sha256"]:
        raise RuntimeError("iteration freeze changed")
    if text_digest((score_dir / "prompt-v1.txt").read_text()) != frozen["prompt_sha256"] or digest(score_dir / "judge-schema-v1.json") != frozen["schema_sha256"]:
        raise RuntimeError("judge input changed")
    if (score_dir / "judge-manifest-sol-v1.jsonl").exists() or (score_dir / "run-v1").exists():
        raise RuntimeError("judge output exists")
    print(json.dumps({"status": "SCORE_PASS", "iteration": number, "fresh_ephemeral_context": True}, indent=2))


def score(number: int) -> None:
    target = iteration_dir(number)
    score_dir = target / "score-v1"
    manifest = score_dir / "judge-manifest-sol-v1.jsonl"
    command_base = [
        "codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"',
        "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
        "--output-schema", str((score_dir / "judge-schema-v1.json").resolve()),
    ]
    for attempt in range(1, 4):
        artifact = score_dir / "run-v1" / f"attempt-{attempt}"
        artifact.mkdir(parents=True)
        output = artifact / "output.json"
        started = {"cell_key": f"sol:{QID}:map-prompt-loop:{number:03d}", "status": "started", "attempt": attempt}
        append_jsonl(manifest, started)
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix=f"altbench-counteroffer-loop-{number:03d}-") as temporary:
            completed = subprocess.run(command_base + ["--output-last-message", str(output.resolve()), "-"], input=(score_dir / "prompt-v1.txt").read_text(), text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout)
        (artifact / "stderr.txt").write_text(completed.stderr)
        if completed.returncode == 0 and output.exists():
            profile = json.loads(output.read_text())["candidate"]
            if [item["index"] for item in profile["required_items"]] != list(range(1, 7)) or [item["index"] for item in profile["critical_guards"]] != list(range(1, 5)):
                raise RuntimeError("judge indexes invalid")
            aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
            result = {**started, "status": "complete", "aggregate": aggregate, "profile": profile, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
            append_jsonl(manifest, result)
            (score_dir / "analysis-v1.json").write_text(json.dumps(result, indent=2) + "\n")
            print("SCORE_DONE " + json.dumps(result, sort_keys=True), flush=True)
            return
        failure = {**started, "status": "judge_error", "returncode": completed.returncode, "error": completed.stderr[-1000:], "latency_ms": round((time.monotonic() - began) * 1000, 3)}
        append_jsonl(manifest, failure)
        if attempt < 3:
            time.sleep(2 ** attempt)
            continue
        raise RuntimeError(f"judge failed after three attempts: {failure['error']}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "check", "candidates", "prepare-score", "check-score", "score"))
    parser.add_argument("--iteration", type=int, required=True)
    parser.add_argument("--prompt", type=Path)
    args = parser.parse_args()
    if args.phase == "prepare":
        if args.prompt is None:
            raise RuntimeError("--prompt is required")
        prepare(args.iteration, args.prompt)
    else:
        {"check": check, "candidates": candidates, "prepare-score": prepare_score, "check-score": check_score, "score": score}[args.phase](args.iteration)


if __name__ == "__main__":
    main()
