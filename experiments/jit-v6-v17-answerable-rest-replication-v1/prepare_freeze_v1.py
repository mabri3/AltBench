"""Freeze the exact v16 experiment inputs with JIT map v6 and revision v17."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/jit-revision-v16-answerable-rest-v1"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    outputs = (
        HERE / "run-v1", HERE / "candidate-manifest-luna-v1.jsonl",
        HERE / "candidate-manifest-gemini-v1.jsonl", HERE / "judge-manifest-sol-v1.jsonl",
    )
    if any(path.exists() for path in outputs):
        raise RuntimeError("run output already exists")
    prior = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    if prior.get("status") != "frozen":
        raise RuntimeError("prior experiment is not frozen")
    for relative, expected in prior["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"prior frozen artifact changed: {relative}")

    inputs_path = HERE / "resolved-inputs-v1.json"
    schema_path = HERE / "branch-map-schema-v1.json"
    inputs_path.write_bytes((ROOT / prior["resolved_inputs_artifact"]["path"]).read_bytes())
    schema_path.write_bytes((ROOT / prior["map_schema"]["path"]).read_bytes())

    old_answers = {
        qid: {
            lane: record(PRIOR / f"run-v1/{lane}/{qid}/revision/attempt-1/answer.md")
            for lane in ("luna", "gemini")
        }
        for qid in QUESTIONS
    }
    shifts = dict(zip(QUESTIONS, (0, 2, 4, 1), strict=True))
    arms = (
        "new_luna_jit", "new_gemini_jit", "old_luna_jit",
        "old_gemini_jit", "prior_control", "prior_isolated",
    )
    labels = tuple(f"Candidate {letter}" for letter in "ABCDEF")
    schedule = {
        qid: {"label_map": {
            label: arms[(index + shifts[qid]) % len(arms)]
            for index, label in enumerate(labels)
        }}
        for qid in QUESTIONS
    }
    prompts = {
        "map": record(ROOT / "prompts/jit-branch-map-v6.md"),
        "revision": record(ROOT / "prompts/jit-branch-map-revision-v17.md"),
        "core": prior["prompts"]["core"],
        "answer_schema": prior["prompts"]["answer_schema"],
    }
    files = [
        HERE / name for name in (
            "README.md", "origin-v1.md", "test-protocol-v1.md", "source-coverage-v1.md",
            "prepare_freeze_v1.py", "preflight_check_v1.py", "run_experiment_v1.py",
            "analyze_results_v1.py", "resolved-inputs-v1.json", "branch-map-schema-v1.json",
        )
    ] + [
        ROOT / prompts[key]["path"] for key in prompts
    ] + [
        ROOT / prior["component"]["path"], PRIOR / "freeze-manifest-v1.json",
        PRIOR / "analysis-v1.json",
    ] + [
        ROOT / prior[group][qid]["path"]
        for group in ("packets", "drafts") for qid in QUESTIONS
    ] + [
        ROOT / prior["prior_answers"][qid][kind]["path"]
        for qid in QUESTIONS for kind in ("control", "isolated")
    ] + [
        ROOT / old_answers[qid][lane]["path"]
        for qid in QUESTIONS for lane in ("luna", "gemini")
    ]
    manifest = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "frozen_at": "2026-08-22",
        "decision_stage": "prompt replication and same-judge historical comparison",
        "candidates": prior["candidates"],
        "judge": prior["judge"],
        "questions": prior["questions"],
        "packets": prior["packets"],
        "drafts": prior["drafts"],
        "prior_answers": prior["prior_answers"],
        "old_jit_answers": old_answers,
        "prompts": prompts,
        "old_prompts": {"map": prior["prompts"]["map"], "revision": prior["prompts"]["revision"]},
        "component": prior["component"],
        "resolved_inputs": prior["resolved_inputs"],
        "resolved_inputs_artifact": record(inputs_path),
        "map_schema": record(schema_path),
        "required_items": prior["required_items"],
        "critical_guards": prior["critical_guards"],
        "schedule": schedule,
        "expected_calls": {
            "luna_map_successes": 4, "luna_revision_successes": 4,
            "gemini_map_successes": 4, "gemini_revision_successes": 4,
            "sol_judge_successes": 4, "total_successes": 20,
        },
        "execution": {
            "context_scope": "fresh independent client and messages per logical call",
            "parallel_waves": ["8 maps", "8 revisions", "4 judges"],
        },
        "prior_experiment": record(PRIOR / "analysis-v1.json"),
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in files},
        "exclusions": [
            "account calls", "draft calls", "research", "repetitions", "other models",
            "other questions", "further prompt edits", "component edits", "application edits",
            "promotion", "default change", "commit", "push", "deployment", "external communications",
        ],
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "status": "FROZEN", "questions": list(QUESTIONS), "planned_successes": 20,
        "map_prompt": prompts["map"]["sha256"], "revision_prompt": prompts["revision"]["sha256"],
    }, indent=2))


if __name__ == "__main__":
    main()
