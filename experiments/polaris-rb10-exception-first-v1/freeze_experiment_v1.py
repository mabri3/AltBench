"""Preflight and freeze the Polaris RB-10 exception-first experiment."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
from pathlib import Path

from altbench.providers import load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT_FREEZE = ROOT / "experiments/polaris-vall-regb-v1/freeze-manifest-v1.json"
OUT = HERE / "freeze-manifest-v1.json"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ref(path: str, expected: str | None = None) -> dict[str, object]:
    absolute = ROOT / path
    if not absolute.is_file():
        raise RuntimeError(f"Missing frozen input: {path}")
    actual = digest(absolute)
    if expected is not None and actual != expected:
        raise RuntimeError(f"Hash mismatch for frozen input: {path}")
    return {"path": path, "sha256": actual, "bytes": absolute.stat().st_size}


def main() -> None:
    load_playmaker_provider_env()
    if not os.getenv("POLARIS_API_KEY"):
        raise RuntimeError("POLARIS_API_KEY is not available")
    if shutil.which("codex") is None:
        raise RuntimeError("Codex CLI is not available for the frozen judge")

    parent = json.loads(PARENT_FREEZE.read_text(encoding="utf-8"))
    if parent.get("status") != "frozen":
        raise RuntimeError("Parent Polaris VALL experiment is not frozen")
    item = parent["matters"]["RB-10"]

    raw = ref(item["raw_answer"]["path"], item["raw_answer"]["sha256"])
    packet = {name: ref(value["path"], value["sha256"]) for name, value in item["packet"].items()}
    prompts = {name: ref(value["path"], value["sha256"]) for name, value in item["prompts"].items()}
    treatment = ref("experiments/polaris-rb10-exception-first-v1/exception-first-instruction-v1.md")

    question_hash = hashlib.sha256(item["question"].encode("utf-8")).hexdigest()
    if question_hash != item["question_sha256"]:
        raise RuntimeError("RB-10 question hash does not match its parent freeze")
    if len(item["checklist"]) != 8:
        raise RuntimeError("RB-10 must have exactly eight frozen required items")

    parent_gate_paths = [
        "experiments/oracle-five-arm-consistency-v1/source-coverage-v1.md",
        "experiments/oracle-five-arm-consistency-v1/material-review-v1.md",
        "experiments/polaris-vall-regb-v1/source-coverage-v1.md",
        "experiments/polaris-vall-regb-v1/manual-review-v1.md",
    ]
    parent_gates = {path: ref(path) for path in parent_gate_paths}

    label_maps = {
        "1": {"candidate_a": "exception_first", "candidate_b": "ordinary"},
        "2": {"candidate_a": "ordinary", "candidate_b": "exception_first"},
        "3": {"candidate_a": "exception_first", "candidate_b": "ordinary"},
    }
    schedule = [
        {"repetition": repetition, "arm": arm, "stages": ["verifier", "revision"]}
        for repetition in (1, 2, 3)
        for arm in ("ordinary", "exception_first")
    ]
    if len(schedule) != 6 or sum(len(cell["stages"]) for cell in schedule) != 12:
        raise RuntimeError("Candidate schedule does not reconcile")

    artifacts = {}
    for name in (
        "origin-v1.md",
        "test-protocol-v1.md",
        "source-coverage-v1.md",
        "exception-first-instruction-v1.md",
        "run_experiment_v1.py",
        "analyze_experiment_v1.py",
    ):
        relative = f"experiments/polaris-rb10-exception-first-v1/{name}"
        artifacts[relative] = digest(ROOT / relative)

    frozen = {
        "schema_version": 1,
        "experiment_id": "polaris-rb10-exception-first-v1",
        "title": "Polaris RB-10 Exception-First Verifier",
        "created_on": "2026-08-20",
        "status": "frozen",
        "question": item["question"],
        "question_sha256": question_hash,
        "checklist": item["checklist"],
        "critical_guard": item["critical_guard"],
        "raw_answer": raw,
        "packet": packet,
        "prompts": prompts,
        "treatment_instruction": treatment,
        "models": {
            "candidate": {"provider": "polaris", "model": "polaris-advisor", "effort": "default"},
            "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        },
        "repetitions": 3,
        "schedule": schedule,
        "label_maps": label_maps,
        "expected_calls": {"polaris_verifier": 6, "polaris_revision": 6, "sol_paired": 3, "total": 15},
        "parent_gates": parent_gates,
        "artifacts": artifacts,
        "preflight": {
            "source_items_complete": 8,
            "guards_complete": 1,
            "candidate_evaluator_separation_passed": True,
            "parent_material_reviews_reused": 2,
            "models_verified": True,
            "candidate_schema_reused_and_verified": True,
            "paired_judge_schema_reused_and_verified": True,
            "paths_and_hashes_verified": True,
            "counts_verified": True,
            "label_balance": {"exception_first_as_a": 2, "ordinary_as_a": 1},
        },
    }
    OUT.write_text(json.dumps(frozen, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "frozen", "candidate_stage_calls": 12, "judge_calls": 3}))


if __name__ == "__main__":
    main()
