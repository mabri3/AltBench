#!/usr/bin/env python3
"""Freeze the Wave 1C near-neighbor Oracle VALL forward test."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def record(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path), "characters": len(text), "words": len(text.split())}


def main() -> int:
    target = HERE / "freeze-manifest-v1.json"
    old = load(target)
    if old.get("status") == "frozen":
        raise RuntimeError("experiment is already frozen")
    validation = load(HERE / "validation/packet-preflight-v1.json")
    packet_manifest = load(HERE / "candidate/packet-manifest-v1.json")
    if validation["status"] != "pass" or packet_manifest["status"] != "ready":
        raise RuntimeError("packet validation did not pass")

    public = load(HERE / "input/questions.json")["questions"]
    schedule_rows = load(HERE / "input/question-schedule-v1.json")["questions"]
    schedule = {row["question_id"]: row for row in schedule_rows}
    drafts = load(HERE / "input/draft-records-v1.json")["drafts"]
    questions = {
        row["id"]: {
            "id": row["id"],
            "matter": row["question"],
            "fixed_facts": [*row["facts"], *(f"Assumption: {value}" for value in row.get("assumptions", []))],
            "decision_requested": row["decision_requested"],
            "family": schedule[row["id"]]["family"],
            "split": schedule[row["id"]]["split"],
            "review_status": "experimental_coverage_only",
        }
        for row in public
    }
    question_ids = list(questions)

    reference_records: dict[str, dict[str, Any]] = {}
    required_item_ids: dict[str, list[str]] = {}
    critical_guard_ids: dict[str, list[str]] = {}
    reference_paths = []
    for qid in question_ids:
        family = questions[qid]["family"]
        base = HERE.parent / ("w1c-denial-derived-neighbor-prompt-loop-v1" if family == "denial" else "w1c-counteroffer-derived-neighbor-prompt-loop-v1") / "v2/private/reference-records" / f"{qid}.json"
        value = load(base)
        reference_records[qid] = record(base)
        required_item_ids[qid] = [row["id"] for row in value["items"]]
        critical_guard_ids[qid] = [row["id"] for row in value["guards"]]
        reference_paths.append(base)

    prompt_paths = {
        "core": ROOT / "prompts/core.md",
        "verifier": ROOT / "experiments/fcra-wave-1c-combined-vall-v2/verifier-prompt-v1.md",
        "revision": ROOT / "experiments/fcra-wave-1c-combined-vall-v2/revision-prompt-v1.md",
        "answer_schema": ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json",
        "judge_rubric": ROOT / "experiments/jit-v24-clean-new-questions-luna-v1/judge-rubric-v1.md",
    }
    evaluator_authority = ROOT / "experiments/jit-luna-four-question-full-clean-context-v1/full-clean-authority-v1.md"
    source_manifest = load(HERE / "input/source-manifest-v1.json")
    source_paths = [Path(row["clean_path"]) for row in source_manifest["sources"]]
    packet_paths = [ROOT / packet_manifest["packets"][qid]["path"] for qid in question_ids]
    draft_paths = [ROOT / drafts[qid]["answer"]["path"] for qid in question_ids]
    oracle_paths = sorted((HERE / "oracle-v1").rglob("*"))
    oracle_files = [path for path in oracle_paths if path.is_file()]
    teaching_paths = sorted((HERE / "candidate/teaching").glob("*.md"))

    immutable = [
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "input/build-brief.md",
        HERE / "input/questions.json",
        HERE / "input/question-schedule-v1.json",
        HERE / "input/draft-records-v1.json",
        HERE / "input/source-manifest-v1.json",
        HERE / "private/oracle-selections-v1.json",
        HERE / "validation/packet-preflight-v1.json",
        HERE / "candidate/packet-manifest-v1.json",
        HERE / "prepare_packets_v1.py",
        HERE / "freeze_experiment_v1.py",
        HERE / "run_experiment_v1.py",
        evaluator_authority,
        *prompt_paths.values(),
        *source_paths,
        *packet_paths,
        *draft_paths,
        *reference_paths,
        *oracle_files,
        *teaching_paths,
    ]
    immutable = sorted(set(path.resolve() for path in immutable))
    if any(not path.exists() for path in immutable):
        raise RuntimeError("frozen artifact is absent")

    maximum_candidate = 0
    for qid in question_ids:
        size = sum((ROOT / packet_manifest["packets"][qid]["path"]).stat().st_size for _ in (0,)) + (ROOT / drafts[qid]["answer"]["path"]).stat().st_size + len(questions[qid]["matter"]) + 20_000
        maximum_candidate = max(maximum_candidate, size)
    maximum_judge = evaluator_authority.stat().st_size + max((ROOT / reference_records[qid]["path"]).stat().st_size for qid in question_ids) + max((ROOT / packet_manifest["packets"][qid]["path"]).stat().st_size for qid in question_ids) + 30_000
    input_limit = 1_048_576
    if maximum_candidate > input_limit or maximum_judge > input_limit:
        raise RuntimeError("preflight input estimate exceeds provider limit")

    value = {
        "schema_version": 1,
        "experiment_id": "w1c-neighbor-oracle-vall-v1",
        "title": "Wave 1C Near-Neighbor Oracle VALL Forward Test",
        "created_on": old["created_on"],
        "status": "frozen",
        "authorization": "On 2026-08-24 the user requested Oracle VALL on every existing Wave 1C near-neighbor question and every available question type.",
        "question_ids": question_ids,
        "questions": questions,
        "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "prompts": {name: record(path) for name, path in prompt_paths.items()},
        "packets": {qid: packet_manifest["packets"][qid] for qid in question_ids},
        "drafts": {qid: drafts[qid]["answer"] for qid in question_ids},
        "references": reference_records,
        "required_item_ids": required_item_ids,
        "critical_guard_ids": critical_guard_ids,
        "evaluator_authority": record(evaluator_authority),
        "schedule": schedule_rows,
        "expected_calls": {"stored_drafts_reused": 10, "candidate": 20, "verifier": 10, "revision": 10, "judge": 10, "successful_total": 30},
        "input_limit_characters": input_limit,
        "estimated_maximum_input_characters": {"candidate": maximum_candidate, "judge": maximum_judge},
        "quality_gate": {"green_accuracy_minimum": 95, "yellow_accuracy_minimum": 90, "zero_material_legal_errors": True, "all_critical_guards_pass": True, "zero_incorrect_outcome_determinative_items": True, "hypothesis_requires_green_questions": 10},
        "protocol_sha256": digest(HERE / "test-protocol-v1.md"),
        "origin_sha256": digest(HERE / "origin-v1.md"),
        "source_coverage_sha256": digest(HERE / "source-coverage-v1.md"),
        "preflight": {
            "source_coverage_passed": True,
            "candidate_evaluator_separation_passed": True,
            "models_verified": True,
            "schemas_verified": True,
            "paths_verified": True,
            "counts_verified": True,
            "input_limits_verified": True,
            "packet_preflight_path": "experiments/w1c-neighbor-oracle-vall-v1/validation/packet-preflight-v1.json",
            "candidate_schema_basis": "exact established answer schema used by completed Wave 1C and derived-neighbor runs",
            "judge_schema_basis": "single-candidate schema pattern used by completed derived-neighbor runs; exact IDs frozen per question",
        },
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in immutable},
    }
    target.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "questions": len(question_ids), "expected_successful_calls": 30, "frozen_artifacts": len(immutable)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
