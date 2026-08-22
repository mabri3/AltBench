"""Run one frozen-map JIT revision prompt iteration and score it once."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import time

from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V6 = ROOT / "experiments/jit-branch-map-account-smoke-v6"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


runner = load_module("jit_accuracy_loop_runner", V6 / "run_jit_v1.py")
scorer = load_module("jit_accuracy_loop_scorer", ROOT / "experiments/jit-branch-map-account-smoke-v5/score_final_v1.py")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def iteration_dir(number: int) -> Path:
    return HERE / "iterations" / f"{number:03d}"


def prepare(number: int, prompt_path: Path) -> None:
    target = iteration_dir(number)
    if target.exists():
        raise RuntimeError("iteration already exists")
    prior = json.loads((V6 / "freeze-manifest-v1.json").read_text())
    map_path = V6 / "run-v1/luna/W1C-ACCOUNT/map/attempt-1/branch-map.json"
    prompt_path = prompt_path.resolve()
    frozen = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "iteration": number,
        "status": "frozen",
        "frozen_at": "2026-08-22",
        "candidate": prior["candidate"],
        "judge": prior["judge"],
        "question": prior["question"],
        "packet": prior["packet"],
        "prompts": {"revision": record(prompt_path), "core": prior["prompts"]["core"], "answer_schema": prior["prompts"]["answer_schema"]},
        "stored": {"draft": prior["stored"]["draft"], "map": record(map_path), "map_artifact_dir": str(map_path.parent.relative_to(ROOT))},
        "answer_required_items": prior["answer_required_items"],
        "answer_guards": prior["answer_guards"],
        "expected_calls": {"luna_map_successes": 0, "luna_revision_successes": 1, "sol_score_successes": 1},
        "stop_rule": {"legal_accuracy_at_least": 95, "maximum_iterations": 100},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in (
            prompt_path, map_path, ROOT / prior["prompts"]["core"]["path"],
            ROOT / prior["prompts"]["answer_schema"]["path"], ROOT / prior["packet"]["path"],
            ROOT / prior["stored"]["draft"]["path"], HERE / "origin-v1.md",
            HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md", HERE / "run_iteration_v1.py",
        )},
    }
    target.mkdir(parents=True)
    (target / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2) + "\n")
    print(json.dumps({"status": "FROZEN", "iteration": number, "prompt": frozen["prompts"]["revision"], "map": frozen["stored"]["map"]}, indent=2))


def load_frozen(number: int) -> dict:
    return json.loads((iteration_dir(number) / "freeze-manifest-v1.json").read_text())


def check(number: int) -> None:
    target = iteration_dir(number)
    frozen = load_frozen(number)
    if frozen["status"] != "frozen" or number > frozen["stop_rule"]["maximum_iterations"]:
        raise RuntimeError("invalid freeze or iteration")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if any((target / name).exists() for name in ("run-v1", "candidate-manifest-luna-v1.jsonl", "score-v1")):
        raise RuntimeError("output already exists")
    map_text = json.dumps(json.loads((ROOT / frozen["stored"]["map"]["path"]).read_text()))
    if not all(value in map_text for value in ("A24", "A25", "That fits the supplied account-review purpose branch.")):
        raise RuntimeError("frozen map lacks affirmative account-review branch")
    prompt = (ROOT / frozen["prompts"]["revision"]["path"]).read_text()
    old_prompt = (ROOT / "prompts/jit-branch-map-revision-v3.md").read_text()
    added_text = "\n".join(line for line in prompt.splitlines() if line not in old_prompt.splitlines())
    if any(value.casefold() in added_text.casefold() for value in ("1681", "Regulation B", "FCRA", "account review", "adverse action")):
        raise RuntimeError("new revision-prompt text contains question-specific law or facts")
    runner.HERE = target
    runner.base.HERE = target
    messages = runner.revision_messages(frozen, runner.base.read_record(frozen["stored"]["draft"]), map_text)
    joined = "\n".join(message["content"] for message in messages)
    if any(item in joined for item in frozen["answer_required_items"] + frozen["answer_guards"]):
        raise RuntimeError("private evaluation controls leaked")
    print(json.dumps({"status": "PASS", "iteration": number, "exact_v6_map": True, "generic_prompt": True, "private_checks_hidden": True, "planned_calls": 2}, indent=2))


def revise(number: int) -> None:
    target = iteration_dir(number)
    frozen = load_frozen(number)
    runner.HERE = target
    runner.base.HERE = target
    map_record = {"artifact_dir": frozen["stored"]["map_artifact_dir"], "status": "compiled", "map_valid": True, "validation_errors": [], "reference_warnings": []}
    load_playmaker_provider_env()
    result = runner.run_revision(frozen, map_record)
    if result["status"] != "answered":
        raise RuntimeError(f"revision failed: {result}")


def prepare_score(number: int) -> None:
    target = iteration_dir(number)
    frozen = load_frozen(number)
    answer = target / "run-v1/luna/W1C-ACCOUNT/exact/jit/revision/attempt-1/answer.md"
    score_dir = target / "score-v1"
    if score_dir.exists() or not answer.exists() or not answer.read_text().strip():
        raise RuntimeError("score output exists or usable answer absent")
    prompt_text = scorer.prompt(frozen, answer.read_text())
    score_dir.mkdir()
    (score_dir / "prompt-v1.txt").write_text(prompt_text)
    (score_dir / "judge-schema-v1.json").write_text(json.dumps(scorer.schema(frozen), indent=2) + "\n")
    manifest = {"status": "frozen", "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}, "answer": record(answer), "iteration_freeze_sha256": digest(target / "freeze-manifest-v1.json"), "prompt_sha256": hashlib.sha256(prompt_text.encode()).hexdigest(), "schema_sha256": digest(score_dir / "judge-schema-v1.json")}
    (score_dir / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({"status": "SCORE_FROZEN", "iteration": number, "answer": manifest["answer"]}, indent=2))


def check_score(number: int) -> None:
    target = iteration_dir(number)
    score_dir = target / "score-v1"
    frozen = json.loads((score_dir / "freeze-manifest-v1.json").read_text())
    if digest(ROOT / frozen["answer"]["path"]) != frozen["answer"]["sha256"] or digest(target / "freeze-manifest-v1.json") != frozen["iteration_freeze_sha256"]:
        raise RuntimeError("answer or iteration freeze changed")
    if hashlib.sha256((score_dir / "prompt-v1.txt").read_text().encode()).hexdigest() != frozen["prompt_sha256"]:
        raise RuntimeError("score prompt changed")
    if (score_dir / "judge-manifest-sol-v1.jsonl").exists() or (score_dir / "run-v1").exists():
        raise RuntimeError("score output exists")
    print(json.dumps({"status": "SCORE_PASS", "iteration": number, "answer_exact": True, "judge_exact": True}, indent=2))


def append(path: Path, value: dict) -> None:
    with path.open("a") as handle:
        handle.write(json.dumps(value, sort_keys=True) + "\n")


def score(number: int) -> None:
    target = iteration_dir(number)
    score_dir = target / "score-v1"
    artifact = score_dir / "run-v1/attempt-1"
    artifact.mkdir(parents=True)
    output = artifact / "output.json"
    started = {"cell_key": f"sol:W1C-ACCOUNT:jit-prompt-loop:{number:03d}", "status": "started", "attempt": 1}
    manifest = score_dir / "judge-manifest-sol-v1.jsonl"
    append(manifest, started)
    began = time.monotonic()
    command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str((score_dir / "judge-schema-v1.json").resolve()), "--output-last-message", str(output.resolve()), "-"]
    with tempfile.TemporaryDirectory(prefix=f"altbench-jit-loop-{number:03d}-") as temporary:
        completed = subprocess.run(command, input=(score_dir / "prompt-v1.txt").read_text(), text=True, capture_output=True, cwd=temporary)
    (artifact / "stdout.txt").write_text(completed.stdout)
    (artifact / "stderr.txt").write_text(completed.stderr)
    if completed.returncode != 0 or not output.exists():
        failure = {**started, "status": "judge_error", "error": f"Sol returned {completed.returncode}: {completed.stderr[-500:]}", "latency_ms": round((time.monotonic() - began) * 1000, 3)}
        append(manifest, failure)
        raise RuntimeError(failure["error"])
    profile = json.loads(output.read_text())["candidate"]
    aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in scorer.WEIGHTS.items()), 3)
    result = {**started, "status": "complete", "aggregate": aggregate, "profile": profile, "latency_ms": round((time.monotonic() - began) * 1000, 3), "artifact_dir": str(artifact.relative_to(ROOT))}
    append(manifest, result)
    (score_dir / "analysis-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    print("SCORE_DONE " + json.dumps(result, sort_keys=True), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "check", "revise", "prepare-score", "check-score", "score"))
    parser.add_argument("--iteration", type=int, required=True)
    parser.add_argument("--prompt", type=Path)
    args = parser.parse_args()
    if args.phase == "prepare":
        if args.prompt is None:
            raise RuntimeError("--prompt is required for prepare")
        prepare(args.iteration, args.prompt)
    else:
        {"check": check, "revise": revise, "prepare-score": prepare_score, "check-score": check_score, "score": score}[args.phase](args.iteration)


if __name__ == "__main__":
    main()
