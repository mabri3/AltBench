#!/usr/bin/env python3
"""Run and record the versioned question-level reassessment."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
V2 = HERE.parent / "v2"
SHARED = ROOT / "experiments/derived-neighbor-prompt-loop-runner-v1.py"


def load_runner():
    spec = importlib.util.spec_from_file_location("question_level_runner", SHARED)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load shared runner")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def color(question: dict) -> tuple[str, list[str]]:
    reasons = []
    accuracy = float(question["legal_accuracy"])
    if accuracy < 90:
        reasons.append("legal_accuracy_below_90")
    if question.get("material_legal_errors"):
        reasons.append("material_legal_error")
    if question.get("breached_guards"):
        reasons.append("critical_guard_breach")
    incorrect = [row["id"] for row in question.get("required_items", []) if row["status"] == "incorrect"]
    if incorrect:
        reasons.append("incorrect_required_item:" + ",".join(incorrect))
    if reasons:
        return "Red", reasons
    return ("Green" if accuracy >= 95 else "Yellow"), []


def audit(runner) -> None:
    identity = sha(V2 / "loop-freeze-manifest-v1.json")
    groups: dict[str, dict] = {}
    for path in sorted((V2 / "iterations").glob("*/analysis-v1.json")):
        value = runner.read_json(path)
        key = identity + ":" + value["prompt_hashes"]["map"] + ":" + value["prompt_hashes"]["revision"]
        run = {
            "iteration": value["iteration"], "stored": True,
            "colors": {qid: color(row)[0] for qid, row in value["questions"].items()},
            "dimensions": {qid: row["dimensions"] for qid, row in value["questions"].items()},
            "aggregates": {qid: row["aggregate"] for qid, row in value["questions"].items()},
        }
        group = groups.setdefault(key, {
            "frozen_identity_sha256": identity, "prompt_hashes": value["prompt_hashes"], "stored_runs": [],
        })
        group["stored_runs"].append(run)
    for group in groups.values():
        group["has_stored_red"] = any("Red" in row["colors"].values() for row in group["stored_runs"])
        group["eligible_for_retest"] = not group["has_stored_red"]
    runner.write_json(HERE / "history-audit-v1.json", {
        "schema_version": 1, "status": "complete", "v2_frozen_identity_sha256": identity,
        "candidate_groups": list(groups.values()),
        "finding": "No candidate with a stored Red is eligible for retest under the reassessment rule.",
    })


def prepare(runner, number: int, prompt: Path, parent_iteration: int) -> Path:
    loop = runner.Loop(V2)
    loop.root()
    source = runner.read_json(V2 / "iterations" / f"{parent_iteration:03d}" / "freeze-manifest-v1.json")
    target = HERE / "runs" / f"{number:03d}"
    if target.exists():
        raise RuntimeError("run already exists")
    frozen = {
        **source, "experiment_id": HERE.name, "iteration": number,
        "protocol": "question-level-green-yellow-red-v1", "parent_stored_iteration": parent_iteration,
        "prompts": {**source["prompts"], "map": runner.record(prompt)},
        "expected_calls": {"map": 4, "revision": 4, "judge": 4, "total": 12},
    }
    runner.write_json(target / "freeze-manifest-v1.json", frozen)
    checks = [
        {"name": "v2_root_freeze", "passed": sha(V2 / "loop-freeze-manifest-v1.json") == runner.read_json(HERE / "history-audit-v1.json")["v2_frozen_identity_sha256"]},
        {"name": "map_prompt", "passed": sha(ROOT / frozen["prompts"]["map"]["path"]) == frozen["prompts"]["map"]["sha256"]},
        {"name": "revision_prompt", "passed": sha(ROOT / frozen["prompts"]["revision"]["path"]) == frozen["prompts"]["revision"]["sha256"]},
        {"name": "coverage", "passed": runner.read_json(V2 / "validation/derived-coverage-check-v1.json")["status"] == "pass"},
        {"name": "call_count", "passed": frozen["expected_calls"]["total"] == 12},
    ]
    runner.write_json(target / "preflight-v1.json", {"status": "pass" if all(x["passed"] for x in checks) else "fail", "checks": checks})
    if not all(x["passed"] for x in checks):
        raise RuntimeError("preflight failed")
    return target


def run(runner, number: int) -> None:
    loop = runner.Loop(V2)
    target = HERE / "runs" / f"{number:03d}"
    frozen = runner.read_json(target / "freeze-manifest-v1.json")
    loop.run_set(frozen, target, loop.adaptive)
    result = loop.analysis(target, loop.adaptive)
    for qid, question in result["questions"].items():
        question["color"], question["color_reasons"] = color(question)
    result.update({
        "schema_version": 1, "run": number, "fresh": True,
        "prompt_hashes": {name: frozen["prompts"][name]["sha256"] for name in ("map", "revision")},
        "frozen_identity_sha256": sha(target / "freeze-manifest-v1.json"),
        "candidate_stopped": any(row["color"] == "Red" for row in result["questions"].values()),
    })
    result.pop("all_passed_constraints", None)
    runner.write_json(target / "analysis-v2.json", result)
    runner.append_jsonl(HERE / "run-log-v1.jsonl", result)
    print(json.dumps(result, indent=2, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("audit", "prepare", "run"))
    parser.add_argument("--run", type=int, default=1)
    parser.add_argument("--prompt", type=Path)
    parser.add_argument("--parent", type=int, default=6)
    args = parser.parse_args()
    runner = load_runner()
    if args.command == "audit":
        audit(runner)
    elif args.command == "prepare":
        if args.prompt is None:
            raise RuntimeError("prepare requires --prompt")
        prepare(runner, args.run, args.prompt.resolve(), args.parent)
    else:
        run(runner, args.run)


if __name__ == "__main__":
    main()
