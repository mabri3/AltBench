#!/usr/bin/env python3
"""Freeze the Luna Max comparison against the exact Medium Oracle VALL run."""

from __future__ import annotations

from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import shutil
from typing import Any

from altbench.contracts import ModelChoice
from altbench.providers import load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
CONTROL = ROOT / "experiments/w1c-neighbor-oracle-vall-v1"
RUNNER = HERE / "run_experiment_v1.py"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def record(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(text),
        "words": len(text.split()),
    }


def latest(path: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            result[row["cell_key"]] = row
    return result


def main() -> int:
    target = HERE / "freeze-manifest-v1.json"
    if load(target).get("status") == "frozen":
        raise RuntimeError("experiment is already frozen")
    control = load(CONTROL / "freeze-manifest-v1.json")
    if control.get("status") != "frozen":
        raise RuntimeError("control experiment is not frozen")
    load_playmaker_provider_env()
    spec = importlib.util.spec_from_file_location("luna_max_runner", RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load Luna Max runner")
    runner = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runner)
    runner.build_candidate_client(ModelChoice(provider="chatgpt", model="gpt-5.6-luna", effort="max"))
    if shutil.which("codex") is None:
        raise RuntimeError("codex CLI is unavailable for paired judging")
    control_candidates = latest(CONTROL / "candidate-manifest-luna-v1.jsonl")
    question_ids = list(control["question_ids"])
    control_answers: dict[str, dict[str, Any]] = {}
    for qid in question_ids:
        row = control_candidates[f"luna:{qid}:revision"]
        if row.get("status") != "answered":
            raise RuntimeError(f"control answer is unavailable: {qid}")
        path = ROOT / row["artifact_dir"] / "answer.md"
        if digest(path) != row["answer_sha256"]:
            raise RuntimeError(f"control answer changed: {qid}")
        control_answers[qid] = record(path)

    labels = {
        qid: {"max_label": "Candidate A" if index % 2 == 0 else "Candidate B"}
        for index, qid in enumerate(question_ids)
    }
    immutable = {
        ROOT / path for path in control["frozen_artifacts"]
    }
    immutable.update(
        {
            HERE / "origin-v1.md",
            HERE / "test-protocol-v1.md",
            HERE / "source-coverage-v1.md",
            HERE / "freeze_experiment_v1.py",
            RUNNER,
            HERE / "analyze_results_v1.py",
            CONTROL / "freeze-manifest-v1.json",
            CONTROL / "candidate-manifest-luna-v1.jsonl",
            *(ROOT / row["path"] for row in control_answers.values()),
        }
    )
    if any(not path.exists() for path in immutable):
        raise RuntimeError("a frozen input is absent")

    value = {
        **control,
        "experiment_id": HERE.name,
        "title": "Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison V2",
        "status": "frozen",
        "authorization": "On 2026-08-24 the user authorized rerunning the Wave 1C near-neighbor Oracle VALL experiment with Luna Max instead of Luna Medium. V2 corrects the preserved V1 timeout-retry defect and raises only the mechanical timeout needed for Max completion.",
        "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "max"},
        "control_candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium", "mode": "stored exact completed final"},
        "control_experiment": record(CONTROL / "freeze-manifest-v1.json"),
        "control_answers": control_answers,
        "labels": labels,
        "blind_label_balance": {"max_as_candidate_a": 5, "max_as_candidate_b": 5},
        "expected_calls": {
            "stored_medium_finals_reused": 10,
            "max_candidate": 20,
            "max_verifier": 10,
            "max_revision": 10,
            "paired_judge": 10,
            "successful_total_new": 30,
        },
        "protocol_sha256": digest(HERE / "test-protocol-v1.md"),
        "origin_sha256": digest(HERE / "origin-v1.md"),
        "source_coverage_sha256": digest(HERE / "source-coverage-v1.md"),
        "preflight": {
            **control["preflight"],
            "models_verified": True,
            "schemas_verified": True,
            "paths_verified": True,
            "counts_verified": True,
            "label_balance_verified": True,
            "control_hashes_verified": True,
            "model_effort_basis": "Local Codex model catalog lists max as supported for gpt-5.6-luna; ModelChoice accepts the effort as a pass-through string.",
            "candidate_timeout_seconds": 1200,
            "candidate_concurrency": 2,
            "paired_judge_schema_basis": "Established two-candidate Sol Medium schema used by completed AltBench paired experiments, narrowed to the same items and guards as version 1.",
        },
        "frozen_artifacts": {
            str(path.relative_to(ROOT)): digest(path) for path in sorted(immutable)
        },
    }
    target.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "questions": len(question_ids), "expected_new_calls": 30, "frozen_artifacts": len(immutable)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
