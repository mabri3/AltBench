#!/usr/bin/env python3
from __future__ import annotations

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/comparative-branch-resolution-terra-luna-v1"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    prior = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    prior_answers = json.loads((PRIOR / "candidate-freeze-v1.json").read_text())
    arms = [
        "shared_start", "old_fork", "direct_revision", "gated_revision",
        "one_shot_comparative", "cross_examination",
    ]
    lanes = {}
    for lane_id, lane in prior["lanes"].items():
        answers = {}
        for qid, stored in prior_answers["answers"][lane_id].items():
            answers[qid] = {
                "shared_start": stored["shared_start"],
                "old_fork": stored["old_fork"],
                "direct_revision": stored["direct_revision"],
                "gated_revision": stored["gated_revision"],
                "one_shot_comparative": stored["comparative_resolution"],
            }
        lanes[lane_id] = {
            "candidate": lane["candidate"],
            "answers": answers,
            "objections": lane["objections"],
        }

    prompts = {
        name: record(HERE / filename)
        for name, filename in {
            "judge_initial": "judge-initial-prompt-v1.md",
            "advocate_round1": "advocate-round1-prompt-v1.md",
            "judge_followup": "judge-followup-prompt-v1.md",
            "advocate_round2": "advocate-round2-prompt-v1.md",
            "judge_final": "judge-final-prompt-v1.md",
            "evidence_repair": "evidence-repair-prompt-v1.md",
        }.items()
    }
    prompts["sol_judge"] = prior["prompts"]["judge"]

    label_maps: dict[str, dict[str, dict[str, str]]] = {}
    label_counts = {arm: Counter() for arm in arms}
    cell_index = 0
    for lane_id in lanes:
        label_maps[lane_id] = {}
        for qid in prior["questions"]:
            rotated = arms[cell_index % len(arms):] + arms[:cell_index % len(arms)]
            mapping = {f"Candidate {chr(65 + i)}": arm for i, arm in enumerate(rotated)}
            label_maps[lane_id][qid] = mapping
            for label, arm in mapping.items():
                label_counts[arm][label] += 1
            cell_index += 1
    assert all(max(counts.values()) - min(counts.values()) <= 1 for counts in label_counts.values())

    artifacts: dict[str, str] = {}
    local_names = [
        "origin-v1.md", "test-protocol-v1.md", "source-coverage-v1.md",
        "judge-initial-prompt-v1.md", "advocate-round1-prompt-v1.md",
        "judge-followup-prompt-v1.md", "advocate-round2-prompt-v1.md",
        "judge-final-prompt-v1.md", "evidence-repair-prompt-v1.md",
        "prepare_freeze_v1.py", "run_candidates_v1.py", "freeze_candidates_v1.py",
        "run_judges_v1.py", "analyze_v1.py",
    ]
    for name in local_names:
        artifacts[str((HERE / name).relative_to(ROOT))] = digest(HERE / name)
    artifacts[prompts["sol_judge"]["path"]] = prompts["sol_judge"]["sha256"]
    for qid, question in prior["questions"].items():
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

    admitted = sum(
        json.loads((ROOT / lane["objections"][qid]["path"]).read_text())["admitted"]
        for lane in lanes.values() for qid in prior["questions"]
    )
    assert admitted == 4
    freeze = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "questions": prior["questions"],
        "lanes": lanes,
        "judge": prior["judge"],
        "prompts": prompts,
        "weights": prior["weights"],
        "blind_label_maps": label_maps,
        "maximum_attempts": 3,
        "maximum_field_repairs": 2,
        "timeout_seconds": 1200,
        "expected_calls": {
            "admitted_cells": admitted,
            "candidate_base": admitted * 7,
            "field_repairs_max": admitted * 2,
            "candidate_max": admitted * 9,
            "judges": len(lanes) * len(prior["questions"]),
        },
        "dispositions": ["current_wins", "alternative_wins", "both_supportable", "neither_passes"],
        "consensus_states": ["authority_supported_consensus", "agreement_without_support", "disagreement_resolved_by_judge", "genuine_unresolved", "both_fail"],
        "frozen_artifacts": artifacts,
        "candidate_exclusions": ["required item IDs", "critical guard IDs", "reference answers", "prior scores", "prior judgments", "prior manual conclusions"],
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(freeze, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"FROZEN 2 lanes; 8 cells; {admitted} admitted; 28 base candidate calls; 8 judges")


if __name__ == "__main__":
    main()
