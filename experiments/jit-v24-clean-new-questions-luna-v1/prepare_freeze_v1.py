#!/usr/bin/env python3
"""Create the immutable experiment manifest after the legal-material gate passes."""

from __future__ import annotations

from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
from typing import Any

from altbench.jit_branch_map import branch_map_schema


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
QUESTIONS = ("FC-18", "FC-13", "FC-17", "CX-17")


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, Any]:
    path = path.resolve()
    text = path.read_text(encoding="utf-8")
    return {"path": str(path.relative_to(REPO)), "sha256": digest(path), "characters": len(text), "words": len(text.split())}


def load_runner():
    path = HERE / "run_experiment_v1.py"
    spec = importlib.util.spec_from_file_location("jit_new_transfer_runner", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load runner")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def main() -> None:
    placeholder = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if placeholder.get("status") != "not_frozen":
        raise SystemExit("refusing to overwrite a non-placeholder freeze")
    validation = json.loads((HERE / "validation/preprocessing-validation-v3.json").read_text(encoding="utf-8"))
    review = (HERE / "validation/independent-source-rereview-v3.md").read_text(encoding="utf-8")
    if validation.get("status") != "pass" or "Status: **PASS" not in review:
        raise SystemExit("version-3 legal-material gate has not passed")

    question_rows = json.loads((HERE / "input/questions.json").read_text(encoding="utf-8"))["questions"]
    questions = {row["id"]: row for row in question_rows}
    if tuple(questions) != QUESTIONS:
        raise RuntimeError("question order changed")
    clean_manifest = json.loads((HERE / "source-build-v1/source-manifest.json").read_text(encoding="utf-8"))
    clean = {row["id"]: row for row in clean_manifest["sources"]}
    question_packets = json.loads((HERE / "candidate/question-packet-manifest-v1.json").read_text(encoding="utf-8"))["questions"]
    controls = json.loads((HERE / "private/required-items-v3.json").read_text(encoding="utf-8"))["matters"]

    source_ids = {qid: tuple(question_packets[qid]["source_ids"]) for qid in QUESTIONS}
    family = {
        "cfr-12-1002-9": "Regulation B", "cfr-12-1002-9-interpretations": "Regulation B",
        "cfr-12-1022-43": "Regulation V", "usc-15-1681c-1": "FCRA",
        "usc-15-1681c-2": "FCRA", "usc-15-1681g": "FCRA", "usc-15-1681i": "FCRA",
        "usc-15-1681m": "FCRA", "usc-15-1681s-2": "FCRA",
    }
    map_sources = {}
    for qid in QUESTIONS:
        rows = []
        for source_id in source_ids[qid]:
            row = clean[source_id]
            rows.append({
                "id": source_id, "law_family": family[source_id],
                "authority_type": "official_interpretation" if source_id.endswith("interpretations") else ("regulation" if source_id.startswith("cfr-") else "statute"),
                "citation": row["citation"], "locator": row["citation"], **record(Path(row["clean_path"])),
            })
        map_sources[qid] = rows

    prompts = {
        "core": record(REPO / "prompts/core.md"),
        "draft": record(REPO / "experiments/fcra-wave-1c-combined-vall-v2/draft-prompt-v1.md"),
        "map": record(REPO / "prompts/jit-branch-map.md"),
        "map_v24_reference": record(REPO / "prompts/jit-branch-map-v24.md"),
        "revision": record(REPO / "prompts/jit-branch-map-revision-v19.md"),
        "judge_rubric": record(HERE / "judge-rubric-v1.md"),
        "answer_schema": record(REPO / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"),
    }
    packets = {qid: record(HERE / question_packets[qid]["path"]) for qid in QUESTIONS}
    for qid in QUESTIONS:
        packets[qid]["source_ids"] = list(source_ids[qid])

    frozen: dict[str, Any] = {
        "schema_version": 1, "experiment_id": HERE.name, "status": "frozen", "frozen_at": "2026-08-22",
        "authorization": "User authorized the experiment and later approved the narrow CX-17 higher-report fact clarification.",
        "decision_stage": "single-sample unseen-question transfer probe",
        "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "questions": questions, "packets": packets, "map_sources": map_sources, "prompts": prompts,
        "component": record(REPO / "src/altbench/jit_branch_map.py"),
        "required_items": {qid: controls[qid]["items"] for qid in QUESTIONS},
        "critical_guards": {qid: controls[qid]["guards"] for qid in QUESTIONS},
        "required_item_ids": {qid: [row["id"] for row in controls[qid]["items"]] for qid in QUESTIONS},
        "critical_guard_ids": {qid: [row["id"] for row in controls[qid]["guards"]] for qid in QUESTIONS},
        "word_limits": {"draft": 500, "revision": 650},
        "input_limit_characters": 1_048_576,
        "source_vintage": {"FCRA": "September 2018", "Regulation B": "supplied repository snapshot", "Regulation V": "supplied repository snapshot"},
        "expected_calls": {"draft_successes": 4, "map_successes": 4, "revision_successes": 4, "judge_successes": 4, "total_successes": 16, "maximum_total_attempts": 48},
        "execution": {"fresh_client_or_ephemeral_context_per_logical_call": True, "history_shared_across_calls": False, "parallel_waves": [["draft", 4], ["map", 4], ["revision", 4], ["judge", 4]], "retry_only_empty_or_retryable_technical_failure": True, "maximum_attempts_per_logical_call": 3},
        "schedule": {qid: {"neutral_label": "Candidate A", "stages": ["draft", "map", "revision", "judge"], "output_paths": {"draft": f"run-v1/luna/{qid}/draft/attempt-{{attempt}}", "map": f"run-v1/luna/{qid}/map/attempt-{{attempt}}", "revision": f"run-v1/luna/{qid}/revision/attempt-{{attempt}}", "judge": f"run-v1/judge/{qid}/attempt-{{attempt}}"}} for qid in QUESTIONS},
        "candidate_context_exclusions": ["oracle excerpts", "required items", "critical guards", "authored rules", "casebooks", "playbooks", "prior answers", "web research", "complete raw source-pool files"],
        "packet_budget_overrides": {"PK3-FC17-ALERT": "complete selected section required", "PK3-CX17-FCRA": "complete selected sections required"},
    }

    schema_dir = HERE / "input/judge-schemas-v1"
    if schema_dir.exists() or (HERE / "input/branch-map-schema-v1.json").exists():
        raise SystemExit("refusing to overwrite frozen schema files")
    schema_dir.mkdir()
    (HERE / "input/branch-map-schema-v1.json").write_text(json.dumps(branch_map_schema(), indent=2) + "\n", encoding="utf-8")
    runner = load_runner()
    judge_schemas = {}
    for qid in QUESTIONS:
        path = schema_dir / f"{qid}.json"
        path.write_text(json.dumps(runner.score_schema(frozen, qid), indent=2) + "\n", encoding="utf-8")
        judge_schemas[qid] = record(path)
    frozen["schemas"] = {"branch_map": record(HERE / "input/branch-map-schema-v1.json"), "answer": prompts["answer_schema"], "judge": judge_schemas}

    stable = [
        HERE / "input/questions.json", HERE / "input/build-brief.md", HERE / "input/question-readiness-v1.md",
        HERE / "input/source-pool-manifest-v1.json", HERE / "input/selected-source-manifest-v1.json",
        HERE / "source-build-v1/source-manifest.json", *[Path(row["clean_path"]) for row in clean.values()],
        HERE / "candidate/authority-map-v3.json", HERE / "candidate/packet-index-v3.json", HERE / "candidate/question-packet-manifest-v1.json",
        *[HERE / question_packets[qid]["path"] for qid in QUESTIONS],
        HERE / "private/required-items-v3.json", HERE / "private/source-coverage-v3.json", HERE / "private/oracle-selections-v3.json",
        HERE / "oracle-v3/oracle-manifest.json", *sorted((HERE / "oracle-v3").rglob("*.json")), *sorted((HERE / "oracle-v3").rglob("*.txt")), *sorted((HERE / "oracle-v3").rglob("packet.md")),
        HERE / "source-coverage-v1.md", HERE / "validation/preprocessing-validation-v3.json", HERE / "validation/independent-source-rereview-v3.md",
        HERE / "origin-v1.md", HERE / "test-protocol-v1.md", HERE / "judge-rubric-v1.md",
        HERE / "run_experiment_v1.py", HERE / "preflight_check_v1.py", HERE / "analyze_results_v1.py",
        *[REPO / row["path"] for row in prompts.values()], REPO / frozen["component"]["path"],
        HERE / "input/branch-map-schema-v1.json", *schema_dir.glob("*.json"),
    ]
    frozen["frozen_artifacts"] = {str(path.resolve().relative_to(REPO)): digest(path.resolve()) for path in stable}
    frozen["preflight"] = {"source_coverage_passed": True, "candidate_evaluator_separation_passed": True, "models_verified": False, "schemas_verified": False, "paths_verified": False, "counts_verified": False, "no_call_check_pending": True}
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "artifacts": len(frozen["frozen_artifacts"]), "planned_calls": 16}, indent=2))


if __name__ == "__main__":
    main()
