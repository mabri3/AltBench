"""Freeze the compact-evaluator judge experiment."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/jit-v6-v17-answerable-rest-replication-v1"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
CONDITIONS = ("full_authority", "compact_key", "compact_reference")
ARMS = ("prior_isolated", "new_luna_jit", "new_gemini_jit")
LABELS = ("Candidate A", "Candidate B", "Candidate C")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    if (HERE / "run-v1").exists() or (HERE / "judge-manifest-sol-v1.jsonl").exists():
        raise RuntimeError("run output already exists")
    prior = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    if prior.get("status") != "frozen":
        raise RuntimeError("prior experiment is not frozen")
    for relative, expected in prior["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"prior frozen artifact changed: {relative}")

    selected_answers: dict[str, dict[str, dict[str, str]]] = {}
    for qid in QUESTIONS:
        selected_answers[qid] = {
            "prior_isolated": prior["prior_answers"][qid]["isolated"],
            "new_luna_jit": record(PRIOR / f"run-v1/luna/{qid}/revision/attempt-1/answer.md"),
            "new_gemini_jit": record(PRIOR / f"run-v1/gemini/{qid}/revision/attempt-1/answer.md"),
        }

    schedule: dict[str, dict[str, dict[str, dict[str, str]]]] = {}
    for condition in CONDITIONS:
        schedule[condition] = {}
        for repetition in (1, 2):
            schedule[condition][str(repetition)] = {}
            for q_index, qid in enumerate(QUESTIONS):
                shift = (q_index + repetition - 1) % len(ARMS)
                schedule[condition][str(repetition)][qid] = {
                    "label_map": {
                        label: ARMS[(index + shift) % len(ARMS)]
                        for index, label in enumerate(LABELS)
                    }
                }

    evaluator_packages = {
        qid: record(HERE / f"evaluator-packages/{qid}.md") for qid in QUESTIONS
    }
    files = [
        HERE / name for name in (
            "README.md", "origin-v1.md", "test-protocol-v1.md",
            "source-coverage-v1.md", "prepare_freeze_v1.py",
            "preflight_check_v1.py", "run_experiment_v1.py",
            "analyze_results_v1.py",
        )
    ] + [ROOT / prior["packets"][qid]["path"] for qid in QUESTIONS] + [
        ROOT / selected_answers[qid][arm]["path"]
        for qid in QUESTIONS for arm in ARMS
    ] + [ROOT / evaluator_packages[qid]["path"] for qid in QUESTIONS]

    manifest = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "frozen_at": "2026-08-22",
        "decision_stage": "evaluation-instrument mechanism probe",
        "questions": prior["questions"],
        "packets": prior["packets"],
        "required_items": prior["required_items"],
        "critical_guards": prior["critical_guards"],
        "selected_answers": selected_answers,
        "evaluator_packages": evaluator_packages,
        "conditions": list(CONDITIONS),
        "arms": list(ARMS),
        "labels": list(LABELS),
        "schedule": schedule,
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "package_builder": {"provider": "codex", "model": "gpt-5.6-sol", "effort": "high"},
        "expected_calls": {"candidate": 0, "judge": 24, "total": 24},
        "prior_experiment": record(PRIOR / "analysis-v1.json"),
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in files},
        "exclusions": [
            "candidate calls", "candidate prompt edits", "application edits",
            "cheaper judge", "new questions", "promotion", "commit", "push",
            "deployment", "external communications",
        ],
    }
    (HERE / "freeze-manifest-v1.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    )
    print(json.dumps({"status": "FROZEN", "judge_calls": 24, "answers": 12}, indent=2))


if __name__ == "__main__":
    main()
