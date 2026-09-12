#!/usr/bin/env python3
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
TERRA = ROOT / "experiments/terra-evidence-first-disputed-branch-gate-v1"
TERRA_FORK = ROOT / "experiments/fork-ambiguity-grader-response-v1"
LUNA = ROOT / "experiments/luna-fork-ambiguity-grader-response-v1"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def rec(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    terra_freeze = json.loads((TERRA / "freeze-manifest-v1.json").read_text())
    terra_fork = json.loads((TERRA_FORK / "freeze-manifest-v1.json").read_text())
    luna_freeze = json.loads((LUNA / "freeze-manifest-v1.json").read_text())
    luna_answers = json.loads((LUNA / "candidate-freeze-v1.json").read_text())

    questions = terra_fork["questions"]
    for qid in questions:
        assert questions[qid]["packet"]["sha256"] == luna_freeze["questions"][qid]["packet"]["sha256"]
        assert questions[qid]["evaluator_authority"]["sha256"] == luna_freeze["questions"][qid]["evaluator_authority"]["sha256"]

    lanes = {
        "terra_medium": {
            "candidate": {"provider": "chatgpt", "model": "gpt-5.6-terra", "effort": "medium"},
            "answers": {qid: questions[qid]["answers"] for qid in questions},
            "objections": {qid: rec(TERRA / "run-v1" / qid / "objection.json") for qid in questions},
        },
        "luna_medium": {
            "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
            "answers": luna_answers["answers"],
            "objections": {qid: rec(LUNA / "run-v1" / qid / "objection.json") for qid in questions},
        },
    }

    prompts = {
        "comparison": rec(HERE / "comparative-resolution-prompt-v1.md"),
        "synthesis": rec(HERE / "conditional-synthesis-prompt-v1.md"),
        "judge": terra_freeze["prompts"]["judge"],
    }
    arms = ["shared_start", "old_fork", "direct_revision", "gated_revision", "comparative_resolution"]
    label_maps = {}
    index = 0
    for lane in lanes:
        label_maps[lane] = {}
        for qid in questions:
            offset = index % len(arms)
            cells = arms[offset:] + arms[:offset]
            label_maps[lane][qid] = {
                f"Candidate {chr(65 + offset)}": arm
                for offset, arm in enumerate(cells)
            }
            index += 1

    artifacts = {}
    for name in (
        "origin-v1.md",
        "test-protocol-v1.md",
        "source-coverage-v1.md",
        "comparative-resolution-prompt-v1.md",
        "conditional-synthesis-prompt-v1.md",
        "prepare_freeze_v1.py",
        "run_candidates_v1.py",
        "freeze_candidates_v1.py",
        "run_judges_v1.py",
        "initial-label-schedule-invalid-v1.json",
    ):
        path = HERE / name
        artifacts[str(path.relative_to(ROOT))] = digest(path)
    artifacts[prompts["judge"]["path"]] = prompts["judge"]["sha256"]
    for qid, question in questions.items():
        for key in ("packet", "evaluator_authority"):
            artifacts[question[key]["path"]] = question[key]["sha256"]
        if "reference" in question:
            artifacts[question["reference"]["path"]] = question["reference"]["sha256"]
        for source in question["map_sources"]:
            artifacts[source["path"]] = source["sha256"]
        for lane in lanes.values():
            artifacts[lane["objections"][qid]["path"]] = lane["objections"][qid]["sha256"]
            for answer in lane["answers"][qid].values():
                artifacts[answer["path"]] = answer["sha256"]

    admitted = 0
    for lane in lanes.values():
        for record in lane["objections"].values():
            if json.loads((ROOT / record["path"]).read_text())["admitted"]:
                admitted += 1

    freeze = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "questions": questions,
        "lanes": lanes,
        "judge": terra_freeze["judge"],
        "prompts": prompts,
        "weights": terra_freeze["weights"],
        "blind_label_maps": label_maps,
        "maximum_attempts": 3,
        "timeout_seconds": 1200,
        "expected_calls": {
            "comparisons": admitted,
            "syntheses_max": admitted,
            "candidate_max": admitted * 2,
            "judges": len(lanes) * len(questions),
        },
        "dispositions": ["current_wins", "alternative_wins", "both_supportable", "neither_passes"],
        "frozen_artifacts": artifacts,
        "candidate_exclusions": [
            "required item IDs",
            "critical guard IDs",
            "reference answers",
            "prior scores",
            "prior judgments",
            "prior manual conclusions",
        ],
    }
    (HERE / "freeze-manifest-v1.json").write_text(
        json.dumps(freeze, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    print(f"FROZEN {len(lanes)} lanes; {len(questions)} matters; {admitted} admitted objections")


if __name__ == "__main__":
    main()
