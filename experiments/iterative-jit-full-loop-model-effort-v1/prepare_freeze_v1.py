#!/usr/bin/env python3
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OLD = ROOT / "experiments/jit-v24-clean-new-questions-luna-v1/freeze-manifest-v1.json"
W1 = ROOT / "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-v1/freeze-manifest-v1.json"
N2 = ROOT / "experiments/fc18-n2-required-controls-react-loop-terra-v1/freeze-manifest-v1.json"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: str) -> dict[str, str]:
    return {"path": path, "sha256": digest(ROOT / path)}


def main() -> None:
    old = json.loads(OLD.read_text())
    w1 = json.loads(W1.read_text())
    n2 = json.loads(N2.read_text())
    questions = {
        "W1CCOUNTEROFFER-N4": {
            **w1["question"], "packet": w1["candidate_packet"],
            "evaluator_authority": w1["evaluator_authority"], "reference": w1["reference"],
            "required_item_ids": w1["required_item_ids"], "critical_guard_ids": w1["critical_guard_ids"],
            "map_sources": [{"id": "W1C-PACKET", "law_family": "Regulation B / FCRA / Regulation V", "authority_type": "official authority packet", "citation": "Frozen question-specific authority packet", "locator": "complete packet", **w1["candidate_packet"]}],
        },
        "FC18-N2": {
            **n2["question"], "packet": n2["candidate_packet"],
            "evaluator_authority": n2["evaluator_authority"], "reference": n2["reference"],
            "required_item_ids": n2["required_item_ids"], "critical_guard_ids": n2["critical_guard_ids"],
            "map_sources": old["map_sources"]["FC-18"],
        },
    }
    for qid in ("CX-17", "FC-18"):
        q = old["questions"][qid]
        questions[qid] = {
            "question": q["matter"], "facts": q["fixed_facts"], "assumptions": [],
            "decision_requested": q["decision_requested"], "packet": old["packets"][qid],
            "evaluator_authority": old["packets"][qid],
            "required_items": old["required_items"][qid], "critical_guards": old["critical_guards"][qid],
            "required_item_ids": old["required_item_ids"][qid], "critical_guard_ids": old["critical_guard_ids"][qid],
            "map_sources": old["map_sources"][qid],
        }
    prompts = {
        "core": record("prompts/core.md"),
        "draft": record("experiments/fcra-wave-1c-combined-vall-v2/draft-prompt-v1.md"),
        "map": record("prompts/jit-branch-map-v24.md"),
        "revision": record("prompts/jit-branch-map-revision-v19.md"),
        "judge": record("experiments/jit-v24-clean-new-questions-luna-v1/judge-rubric-v1.md"),
        "answer_schema": record("experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"),
        "loop": record(str((HERE / "full-loop-prompt-v1.md").relative_to(ROOT))),
        "verifier": record(str((HERE / "verifier-prompt-v1.md").relative_to(ROOT))),
        "fork": record(str((HERE / "fork-prompt-v1.md").relative_to(ROOT))),
    }
    configs = [
        {"id": "luna-medium", "provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        {"id": "terra-medium", "provider": "chatgpt", "model": "gpt-5.6-terra", "effort": "medium"},
        {"id": "terra-high", "provider": "chatgpt", "model": "gpt-5.6-terra", "effort": "high"},
    ]
    labels = {}
    for q_index, qid in enumerate(questions):
        cells = [f"{cfg['id']}:{arm}" for cfg in configs for arm in ("one-pass", "full-loop")]
        shuffled = cells[:]
        Random(20260825 + q_index).shuffle(shuffled)
        labels[qid] = {f"Candidate {chr(65+i)}": cell for i, cell in enumerate(shuffled)}
    artifacts = {}
    for value in prompts.values(): artifacts[value["path"]] = value["sha256"]
    for q in questions.values():
        for key in ("packet", "evaluator_authority", "reference"):
            if key in q: artifacts[q[key]["path"]] = q[key]["sha256"]
        for source in q["map_sources"]: artifacts[source["path"]] = source["sha256"]
    artifacts[str((HERE / "protocol-v1.md").relative_to(ROOT))] = digest(HERE / "protocol-v1.md")
    frozen = {
        "schema_version": 1, "status": "frozen", "experiment_id": HERE.name,
        "questions": questions, "configs": configs, "prompts": prompts,
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "weights": {"legal_accuracy": .30, "material_issue_coverage": .25, "practical_usefulness_actionability": .20, "source_support_traceability": .15, "communication_quality": .10},
        "minimum_iterations": 1, "maximum_iterations": 10, "maximum_verifiers": 2,
        "maximum_forks": 1, "candidate_timeout_seconds": 1200, "input_limit_characters": 900000,
        "blind_label_maps": labels, "frozen_artifacts": artifacts,
        "candidate_exclusions": ["private required items", "critical guards", "reference answers", "prior scores", "judge output"],
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__": main()
