#!/usr/bin/env python3
"""Audit and freshly retest exact FCRA prompt identities under the color gate."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
V3 = HERE.parent / "v3"
SHARED = ROOT / "experiments/derived-neighbor-prompt-loop-runner-v1.py"
BASE_FREEZE = V3 / "iterations/001/freeze-manifest-v1.json"
TARGET_PROMPTS = {
    "map": "45e3cac983c566fe05db6b741e1e6806613050b0822475702ac39b9a5d436f1f",
    "revision": "42971c18a3539e2193e743fd5ef50ab23ed1d63115a936547de77b61668566ff",
}
ADAPTIVE = ("FCRA-AN-01", "FCRAAN01-N1", "FCRAAN01-N2", "FCRAAN01-N3")


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


runner = load_module("fcra_question_level_shared", SHARED)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def value_digest(value: Any) -> str:
    encoded = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def identity(frozen: dict[str, Any]) -> dict[str, Any]:
    return {
        "question_ids": frozen["question_ids"],
        "questions": frozen["questions"],
        "map_sources": frozen["map_sources"],
        "packets": frozen["packets"],
        "drafts": frozen["drafts"],
        "required_items": frozen["required_items"],
        "critical_guards": frozen["critical_guards"],
        "reference_answers": frozen["reference_answers"],
        "candidate": frozen["candidate"],
        "judge": frozen["judge"],
        "component": frozen["component"],
        "prompts": frozen["prompts"],
        "input_limit_characters": frozen["input_limit_characters"],
    }


def color(question: dict[str, Any]) -> tuple[str, list[str]]:
    reasons: list[str] = []
    if question["legal_accuracy"] < 90:
        reasons.append("accuracy_below_90")
    if question["material_legal_errors"]:
        reasons.append("material_legal_error")
    if question["breached_guards"]:
        reasons.append("critical_guard_breach")
    incorrect = [row["id"] for row in question["required_items"] if row["status"] == "incorrect"]
    if incorrect:
        reasons.append("incorrect_required_item:" + ",".join(incorrect))
    if reasons:
        return "Red", reasons
    return ("Green" if question["legal_accuracy"] >= 95 else "Yellow"), []


def classified(analysis: dict[str, Any]) -> dict[str, Any]:
    result = json.loads(json.dumps(analysis))
    for question in result["questions"].values():
        question["color"], question["color_reasons"] = color(question)
    result["has_red"] = any(row["color"] == "Red" for row in result["questions"].values())
    return result


def resources(target: Path, wall_latency_ms: float) -> dict[str, Any]:
    candidate = runner.base.latest(target / "candidate-manifest-luna-v1.jsonl")
    judge = runner.base.latest(target / "judge-manifest-sol-v1.jsonl")
    candidate_rows = [row for row in candidate.values() if row["status"] in {"compiled", "invalid_map", "answered"}]
    judge_rows = [row for row in judge.values() if row["status"] == "complete"]
    return {
        "candidate_calls": len(candidate_rows),
        "judge_calls": len(judge_rows),
        "total_calls": len(candidate_rows) + len(judge_rows),
        "sum_reported_call_latency_ms": round(sum(float(row.get("latency_ms", 0)) for row in [*candidate_rows, *judge_rows]), 3),
        "wall_latency_ms": round(wall_latency_ms, 3),
        "reported_tokens": "missing",
        "reported_cost": "missing",
    }


def audit() -> None:
    base = read_json(BASE_FREEZE)
    base_identity = identity(base)
    groups: dict[str, dict[str, Any]] = {}
    summary = V3 / "iteration-summary-v1.jsonl"
    for line in summary.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = read_json(V3 / "iterations" / f"{json.loads(line)['iteration']:03d}" / "analysis-v1.json")
        iteration = row["iteration"]
        freeze = read_json(V3 / "iterations" / f"{iteration:03d}" / "freeze-manifest-v1.json")
        identity_hash = value_digest(identity(freeze))
        prompt_key = f"{row['prompt_hashes']['map']}:{row['prompt_hashes']['revision']}:{identity_hash}"
        entry = groups.setdefault(prompt_key, {
            "map_sha256": row["prompt_hashes"]["map"],
            "revision_sha256": row["prompt_hashes"]["revision"],
            "identity_sha256": identity_hash,
            "runs": [],
        })
        result = classified(row)
        entry["runs"].append({
            "source": "stored_old_protocol",
            "iteration": iteration,
            "analysis_path": str((V3 / "iterations" / f"{iteration:03d}" / "analysis-v1.json").relative_to(ROOT)),
            "colors": {qid: value["color"] for qid, value in result["questions"].items()},
            "has_red": result["has_red"],
        })
    for entry in groups.values():
        entry["eligible_for_retest"] = entry["identity_sha256"] == value_digest(base_identity) and not any(run["has_red"] for run in entry["runs"])
    ordered = sorted(groups.values(), key=lambda row: (not row["eligible_for_retest"], row["map_sha256"], row["revision_sha256"]))
    audit_record = {
        "schema_version": 1,
        "status": "complete",
        "stored_runs_are_not_fresh": True,
        "comparison_identity_sha256": value_digest(base_identity),
        "target_prompt_hashes": TARGET_PROMPTS,
        "groups": ordered,
        "selected_candidate": "map v36 plus revision v24; only exact-identity group without Red",
    }
    write_json(HERE / "history-audit-v1.json", audit_record)
    frozen_paths = [
        BASE_FREEZE,
        V3 / "validation/derived-coverage-check-v1.json",
        V3 / "input/questions.json",
        V3 / "private/derivation-manifest.json",
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "history-audit-v1.json",
        Path(__file__),
    ]
    write_json(HERE / "freeze-manifest-v1.json", {
        "schema_version": 1,
        "status": "frozen",
        "authorization": "Question-level reassessment authorized on 2026-08-23.",
        "comparison_identity_sha256": value_digest(base_identity),
        "target_prompt_hashes": TARGET_PROMPTS,
        "adaptive_questions": list(ADAPTIVE),
        "candidate": base["candidate"],
        "judge": base["judge"],
        "stop_rule": {
            "Green": "accuracy >=95 and no safety failure",
            "Yellow": "accuracy 90-94 and no safety failure",
            "Red": "accuracy <90 or material error, guard breach, or incorrect required item",
            "candidate_pass": "three exact comparable runs, no Red, each question Green at least once",
            "stored_run_maximum": 2,
            "fresh_run_minimum": 1,
            "fresh_iteration_maximum": 100,
            "fresh_red": "stop candidate immediately",
        },
        "expected_calls_per_fresh_run": {"map": 4, "revision": 4, "judge": 4, "total": 12},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in frozen_paths},
    })


def run_fresh(number: int) -> None:
    reassessment = read_json(HERE / "freeze-manifest-v1.json")
    for relative, expected in reassessment["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"reassessment freeze changed: {relative}")
    base = read_json(BASE_FREEZE)
    if value_digest(identity(base)) != reassessment["comparison_identity_sha256"]:
        raise RuntimeError("comparison identity changed")
    if {name: base["prompts"][name]["sha256"] for name in ("map", "revision")} != TARGET_PROMPTS:
        raise RuntimeError("target prompt hashes changed")
    target = HERE / "fresh-runs" / f"{number:03d}"
    if target.exists():
        raise RuntimeError("fresh run path already exists")
    target.mkdir(parents=True)
    run_frozen = json.loads(json.dumps(base))
    run_frozen.update({
        "experiment_id": "fcra-an-01-question-level-reassessment-v4",
        "iteration": f"fresh-{number:03d}",
        "parent_iteration": None,
        "stop_rule": reassessment["stop_rule"],
        "reassessment_identity_sha256": reassessment["comparison_identity_sha256"],
    })
    write_json(target / "freeze-manifest-v1.json", run_frozen)
    loop = runner.Loop(V3)
    began = time.monotonic()
    loop.run_set(run_frozen, target, ADAPTIVE)
    wall_latency_ms = (time.monotonic() - began) * 1000
    result = classified(loop.analysis(target, ADAPTIVE))
    result.update({
        "schema_version": 1,
        "run": number,
        "source": "fresh_after_question_level_authorization",
        "prompt_hashes": TARGET_PROMPTS,
        "comparison_identity_sha256": reassessment["comparison_identity_sha256"],
        "resources": resources(target, wall_latency_ms),
    })
    write_json(target / "analysis-v1.json", result)
    print(json.dumps(result, indent=2, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("audit", "run"))
    parser.add_argument("--run", type=int)
    args = parser.parse_args()
    if args.command == "audit":
        audit()
    else:
        if args.run is None or not 1 <= args.run <= 100:
            raise RuntimeError("run command requires --run from 1 through 100")
        run_fresh(args.run)


if __name__ == "__main__":
    main()
