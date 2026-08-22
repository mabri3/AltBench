"""Prepare and freeze the exact four-matter JIT v16 comparison."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from altbench.jit_branch_map import branch_map_schema
from experiment_input_v1 import QUESTIONS, resolved_inputs

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR_DIR = ROOT / "experiments/fcra-wave-1c-isolated-question-guide-v2"
PRIOR_FREEZE = PRIOR_DIR / "freeze-manifest-v1.json"

EXPECTED = {
    "src/altbench/jit_branch_map.py": "5df6087d65cb0670e385eaa034a7f3cd55fa3c34def2b686d314e203ba1a9734",
    "prompts/jit-branch-map.md": "b9ff6460c2274f94503169a3e2bd007fc8aa1609892b9932ebeedccc250a031c",
    "prompts/jit-branch-map-revision-v16.md": "1d73650c289dbbb892562d9a72364e975d44c7944e8a2b529b05dcd580fc959f",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/packets/W1C-DENIAL.md": "e36385179ed081bfd308ead3b98ccd7c5180f5be4f96a78eb87218853e8f79be",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/packets/W1C-COUNTEROFFER.md": "cecbfd53ff0e8bcbaaec0524db63e1bbcd5ddf2906c570d8009b35a650e7e1ac",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/packets/RB-02.md": "176f466cf2146853320d58e1a2c146cd677e44d37acfbc255a25a157a5edd2d7",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/packets/FCRA-AN-01.md": "be2b03c197f4c04a217150e545769de22def6044ca6b39aa61ff8a8f56048939",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-DENIAL/draft/attempt-1/answer.md": "c8ac07b13967d5d89aab2dce4679dbb2dce6990d54a74d46d8b21cec80bf4ebe",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-COUNTEROFFER/draft/attempt-1/answer.md": "bf87e4966fcc15c55beee21363fdee46fb0647e76f164c99e7b6c2a373cba16d",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/RB-02/draft/attempt-1/answer.md": "07b584098e431c12c4d92d09fbb89e1826c391e02f8ae53bb6f5b7f9e938c484",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/FCRA-AN-01/draft/attempt-1/answer.md": "c7074a5c728ab805b895cd663812dacefad445b6ec672c02bf85e6ff6013490c",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/RB-02/exact/control/revision/attempt-1/answer.md": "c0a8d67c7fa7bae8772142fe556d7f96dc3be0afb4f6fa287a57828efec3375b",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/RB-02/exact/isolated/revision/attempt-1/answer.md": "ddb80c5dcc8805f820ffc6e135363a24034159612c88f0ac3afe9e5578d74dcf",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/FCRA-AN-01/exact/control/revision/attempt-1/answer.md": "57bb5fa5a6215343c0e620dbc16710899d5e5f22b7a8675fa8702c76d168bc9e",
    "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/FCRA-AN-01/exact/isolated/revision/attempt-1/answer.md": "a3f87bcc156dbddc0be5f6a7dee72d9deb3db805306d6953bbd4feb5f3971f20",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    old = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    outputs = (
        HERE / "run-v1", HERE / "candidate-manifest-luna-v1.jsonl",
        HERE / "candidate-manifest-gemini-v1.jsonl", HERE / "judge-manifest-sol-v1.jsonl",
    )
    repair_record = HERE / "setup-attempt-v0.json"
    if (old.get("status") == "frozen" and not repair_record.exists()) or any(path.exists() for path in outputs):
        raise RuntimeError("freeze or run output already exists")
    for relative, expected in EXPECTED.items():
        path = ROOT / relative
        if not path.exists() or digest(path) != expected:
            raise RuntimeError(f"required input hash differs: {relative}")

    inputs_path = HERE / "resolved-inputs-v1.json"
    schema_path = HERE / "branch-map-schema-v1.json"
    if (inputs_path.exists() or schema_path.exists()) and not repair_record.exists():
        raise RuntimeError("prepared input already exists")
    inputs = resolved_inputs()
    inputs_path.write_text(json.dumps(inputs, indent=2, ensure_ascii=False) + "\n")
    schema_path.write_text(json.dumps(branch_map_schema(), indent=2) + "\n")

    prior = json.loads(PRIOR_FREEZE.read_text())
    packets = {qid: record(ROOT / prior["packets"][qid]["path"]) for qid in QUESTIONS}
    drafts = {
        qid: record(PRIOR_DIR / f"run-v1/luna/{qid}/draft/attempt-1/answer.md")
        for qid in QUESTIONS
    }
    prior_answers = {
        qid: {
            "control": record(PRIOR_DIR / f"run-v1/luna/{qid}/exact/control/revision/attempt-1/answer.md"),
            "isolated": record(PRIOR_DIR / f"run-v1/luna/{qid}/exact/isolated/revision/attempt-1/answer.md"),
        }
        for qid in QUESTIONS
    }
    schedule = {
        "W1C-DENIAL": {"label_map": {"Candidate A": "luna_jit", "Candidate B": "gemini_jit", "Candidate C": "prior_control", "Candidate D": "prior_isolated"}},
        "W1C-COUNTEROFFER": {"label_map": {"Candidate A": "gemini_jit", "Candidate B": "prior_control", "Candidate C": "prior_isolated", "Candidate D": "luna_jit"}},
        "RB-02": {"label_map": {"Candidate A": "prior_control", "Candidate B": "prior_isolated", "Candidate C": "luna_jit", "Candidate D": "gemini_jit"}},
        "FCRA-AN-01": {"label_map": {"Candidate A": "prior_isolated", "Candidate B": "luna_jit", "Candidate C": "gemini_jit", "Candidate D": "prior_control"}},
    }
    prompts = {
        "map": record(ROOT / "prompts/jit-branch-map.md"),
        "revision": record(ROOT / "prompts/jit-branch-map-revision-v16.md"),
        "core": record(ROOT / "prompts/core.md"),
        "answer_schema": record(ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"),
    }
    freeze_files = [
        ROOT / "src/altbench/jit_branch_map.py", ROOT / "prompts/jit-branch-map.md",
        ROOT / "prompts/jit-branch-map-revision-v16.md", ROOT / "prompts/core.md",
        ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json",
        PRIOR_FREEZE, inputs_path, schema_path, HERE / "README.md", HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        HERE / "experiment_input_v1.py", HERE / "prepare_freeze_v1.py",
        HERE / "preflight_check_v1.py", HERE / "run_experiment_v1.py",
        HERE / "analyze_results_v1.py",
        *[ROOT / value["path"] for value in packets.values()],
        *[ROOT / value["path"] for value in drafts.values()],
        *[ROOT / value[which]["path"] for value in prior_answers.values() for which in ("control", "isolated")],
    ]
    manifest = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "frozen_at": "2026-08-22",
        "decision_stage": "four-matter transfer and shared-input model comparison",
        "candidates": {
            "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
            "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
        },
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "questions": {qid: prior["questions"][qid] for qid in QUESTIONS},
        "packets": packets,
        "drafts": drafts,
        "prior_answers": prior_answers,
        "prompts": prompts,
        "component": record(ROOT / "src/altbench/jit_branch_map.py"),
        "resolved_inputs": {qid: {"value": value} for qid, value in inputs.items()},
        "resolved_inputs_artifact": record(inputs_path),
        "map_schema": record(schema_path),
        "required_items": {qid: prior["required_items"][qid] for qid in QUESTIONS},
        "critical_guards": {qid: prior["critical_guards"][qid] for qid in QUESTIONS},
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
        "historical_account": {
            "model": "chatgpt / gpt-5.6-luna / medium",
            "aggregate": 92.550, "legal_accuracy": 96, "material_issue_coverage": 92,
            "practical_usefulness_actionability": 84, "source_support_traceability": 97,
            "communication_quality": 94,
            "source": "experiments/jit-revision-prompt-accuracy-loop-v1/results-v1.md",
            "excluded_from_model_comparison": True,
        },
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in freeze_files},
        "exclusions": [
            "W1C-ACCOUNT calls", "draft calls", "research", "repetitions",
            "other models", "other questions", "prompt edits", "component edits",
            "application edits", "promotion", "default change", "commit", "push",
            "deployment", "external communications",
        ],
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "status": "FROZEN", "questions": list(QUESTIONS),
        "resolved_sources": {qid: len(inputs[qid]["sources"]) for qid in QUESTIONS},
        "planned_successes": 20,
        "combined_prior_answer_hashes": {
            qid: {kind: value[kind]["sha256"] for kind in ("control", "isolated")}
            for qid, value in prior_answers.items() if qid.startswith("W1C-")
        },
    }, indent=2))


if __name__ == "__main__":
    main()
