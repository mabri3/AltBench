#!/usr/bin/env python3
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/iterative-jit-full-loop-model-effort-v1"
PROMPT_HOME = ROOT / "experiments/terra-evidence-first-disputed-branch-gate-v1"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def rec(path: str) -> dict[str, str]:
    return {"path": path, "sha256": digest(ROOT / path)}


def main() -> None:
    old = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    state_paths = {
        "W1CCOUNTEROFFER-N4": "experiments/iterative-jit-full-loop-model-effort-v1/run-w1-source-id-repair-v2/candidate/W1CCOUNTEROFFER-N4/luna-medium/full-loop/iteration-1/attempt-1/state.json",
        "FC18-N2": "experiments/iterative-jit-full-loop-model-effort-v1/run-v1/candidate/FC18-N2/luna-medium/full-loop/iteration-1/attempt-1/state.json",
        "CX-17": "experiments/iterative-jit-full-loop-model-effort-v1/run-v1/candidate/CX-17/luna-medium/full-loop/iteration-1/attempt-1/state.json",
        "FC-18": "experiments/iterative-jit-full-loop-model-effort-v1/run-v1/candidate/FC-18/luna-medium/full-loop/iteration-1/attempt-1/state.json",
    }
    questions = {}
    for qid, old_question in old["questions"].items():
        question = dict(old_question)
        question["shared_state"] = rec(state_paths[qid])
        if qid == "W1CCOUNTEROFFER-N4":
            question["map_sources"] = [{
                "id": "W1CCOUNTEROFFER-N4",
                "law_family": "Regulation B / FCRA / Regulation V",
                "authority_type": "frozen official authority packet",
                "citation": "Frozen W1 counteroffer packet",
                "locator": "complete packet",
                **question["packet"],
            }]
        questions[qid] = question

    prompts = {}
    for name in (
        "critic-prompt-v1.md",
        "advocate-prompt-v1.md",
        "adjudicator-prompt-v1.md",
        "revision-prompt-v1.md",
    ):
        prompts[name] = rec(str((PROMPT_HOME / name).relative_to(ROOT)))
    prompts["judge"] = old["prompts"]["judge"]

    labels = {}
    arms = ["shared_start", "fork_display", "direct_revision", "gated_revision"]
    for index, qid in enumerate(questions):
        cells = list(arms)
        Random(92000 + index).shuffle(cells)
        labels[qid] = {
            f"Candidate {chr(65 + offset)}": cell
            for offset, cell in enumerate(cells)
        }

    artifacts = {}
    for name in ("origin-v1.md", "test-protocol-v1.md", "source-coverage-v1.md"):
        path = HERE / name
        artifacts[str(path.relative_to(ROOT))] = digest(path)
    for item in prompts.values():
        artifacts[item["path"]] = item["sha256"]
    for question in questions.values():
        for key in ("packet", "evaluator_authority", "reference", "shared_state"):
            if key in question:
                artifacts[question[key]["path"]] = question[key]["sha256"]
        for source in question["map_sources"]:
            artifacts[source["path"]] = source["sha256"]

    freeze = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "questions": questions,
        "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "prompts": prompts,
        "weights": old["weights"],
        "blind_label_maps": labels,
        "maximum_attempts": 3,
        "timeout_seconds": 1200,
        "input_limit_characters": 900000,
        "expected_calls": {
            "critics": 4,
            "direct_revisions_max": 4,
            "advocates_max": 8,
            "adjudicators_max": 4,
            "gated_revisions_max": 4,
            "candidate_max": 24,
            "judges": 4,
        },
        "fork_rule": {
            "preserve_shared_answer_exactly": True,
            "append_only_if_objection_admitted": True,
            "include_exact_critic_fields": ["disputed_claim", "exact_quote", "locator", "claimed_contradiction", "proposed_correction"],
            "resolution": "unresolved_same_model_review",
            "interim_action": "keep the shared recommendation controlling and do not implement the proposed correction without express counsel resolution",
        },
        "frozen_artifacts": artifacts,
        "candidate_exclusions": [
            "required item IDs",
            "critical guard IDs",
            "reference answers",
            "prior scores",
            "prior judgments",
        ],
    }
    (HERE / "freeze-manifest-v1.json").write_text(
        json.dumps(freeze, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )


if __name__ == "__main__":
    main()
