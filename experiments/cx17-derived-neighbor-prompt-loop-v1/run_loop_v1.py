#!/usr/bin/env python3
"""Prepare, run, score, and freeze the CX-17 derived-neighbor prompt loop."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
from typing import Any, Mapping

from altbench.providers import load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SEED_ROOT = ROOT / "experiments/jit-v24-clean-new-questions-luna-v1"
BASE_PATH = SEED_ROOT / "run_experiment_v1.py"
ROOT_FREEZE = HERE / "freeze-manifest-v1.json"
SUMMARY = HERE / "iteration-summary-v1.jsonl"
ADAPTIVE = ("CX-17", "CX17-N1", "CX17-N2", "CX17-N3")
HOLDOUT = ("CX17-N4", "CX17-N5")
ALL_QUESTIONS = ADAPTIVE + HOLDOUT
CANDIDATE = {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


base = load_module("cx17_neighbor_base", BASE_PATH)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def record(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(text),
        "words": len(text.split()),
    }


def append_jsonl(path: Path, row: Mapping[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(row), sort_keys=True, ensure_ascii=False) + "\n")


def parallel(calls: list[tuple[Any, ...]], function: Any, workers: int = 6) -> list[Any]:
    results = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(function, *args): args for args in calls}
        for future in as_completed(futures):
            results.append(future.result())
    return results


def question_map() -> dict[str, dict[str, Any]]:
    seed = read_json(SEED_ROOT / "freeze-manifest-v1.json")["questions"]["CX-17"]
    questions = {"CX-17": seed}
    for row in read_json(HERE / "input/questions.json")["questions"]:
        questions[row["id"]] = {
            "id": row["id"],
            "title": row["id"],
            "matter": row["question"],
            "fixed_facts": row["facts"] + [f"Assumption: {value}" for value in row.get("assumptions", [])],
            "decision_requested": row["decision_requested"],
            "readiness": "Answerable now",
            "exposure": "Generated process probe",
        }
    return questions


def question_block(question: Mapping[str, Any]) -> str:
    facts = "\n".join(f"- {fact}" for fact in question["fixed_facts"])
    return f"QUESTION\n{question['matter']}\n\nFIXED FACTS\n{facts}\n\nDECISION REQUESTED\n{question['decision_requested']}"


def draft_build_freeze() -> dict[str, Any]:
    target = HERE / "draft-build-freeze-v1.json"
    seed_freeze = read_json(SEED_ROOT / "freeze-manifest-v1.json")
    if not target.exists():
        paths = [
            HERE / "input/questions.json",
            HERE / "private/derivation-manifest-v2.json",
            HERE / "validation/derived-coverage-check-v2.json",
            ROOT / seed_freeze["prompts"]["core"]["path"],
            ROOT / seed_freeze["prompts"]["draft"]["path"],
            ROOT / seed_freeze["prompts"]["answer_schema"]["path"],
            HERE / "run_loop_v1.py",
        ]
        value = {
            "schema_version": 1,
            "status": "frozen",
            "candidate": CANDIDATE,
            "question_ids": list(ALL_QUESTIONS[1:]),
            "expected_calls": 5,
            "prompts": {name: seed_freeze["prompts"][name] for name in ("core", "draft", "answer_schema")},
            "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in paths},
        }
        target.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    frozen = read_json(target)
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"draft-build frozen artifact changed: {relative}")
    return frozen


def build_drafts() -> None:
    frozen = draft_build_freeze()
    target = HERE / "draft-build"
    target.mkdir(parents=True, exist_ok=True)
    base.HERE = target
    minimal = {
        "candidate": CANDIDATE,
        "prompts": frozen["prompts"],
        "input_limit_characters": 1_048_576,
    }
    questions = question_map()

    def call(qid: str) -> dict[str, Any]:
        core = base.read_record(frozen["prompts"]["core"])
        prompt = base.read_record(frozen["prompts"]["draft"])
        user = f"{prompt.rstrip()}\n\n{question_block(questions[qid])}\n\nReturn the complete draft in `answer`."
        return base.call_answer(minimal, qid, "draft", [{"role": "system", "content": core.rstrip()}, {"role": "user", "content": user}])

    load_playmaker_provider_env()
    rows = parallel([(qid,) for qid in ALL_QUESTIONS[1:]], call, workers=5)
    if any(row["status"] != "answered" for row in rows):
        raise RuntimeError("derived draft build incomplete")
    by_id = {row["question"]: row for row in rows}
    manifest = {
        "schema_version": 1,
        "status": "complete",
        "candidate": CANDIDATE,
        "expected_calls": 5,
        "completed_calls": 5,
        "drafts": {qid: {**by_id[qid], "answer": record(ROOT / by_id[qid]["artifact_dir"] / "answer.md")} for qid in ALL_QUESTIONS[1:]},
    }
    (HERE / "draft-manifest-v1.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "DRAFTS_COMPLETE", "questions": list(manifest["drafts"])}, indent=2))


def latest_seed_draft() -> dict[str, Any]:
    rows = base.latest(SEED_ROOT / "candidate-manifest-luna-v1.jsonl")
    row = rows.get("luna:CX-17:draft")
    if not row or row.get("status") != "answered":
        raise RuntimeError("missing stored CX-17 source-free draft")
    return row


def normalized_inputs() -> dict[str, Any]:
    seed_freeze = read_json(SEED_ROOT / "freeze-manifest-v1.json")
    seed_controls = read_json(SEED_ROOT / "private/required-items-v3.json")["matters"]["CX-17"]
    questions = question_map()
    packet = seed_freeze["packets"]["CX-17"]
    sources = seed_freeze["map_sources"]["CX-17"]
    draft_manifest = read_json(HERE / "draft-manifest-v1.json")
    drafts = {"CX-17": latest_seed_draft()}
    items = {"CX-17": seed_controls["items"]}
    guards = {"CX-17": seed_controls["guards"]}
    references: dict[str, Any] = {"CX-17": None}
    for qid in ALL_QUESTIONS[1:]:
        drafts[qid] = draft_manifest["drafts"][qid]
        ref_path = HERE / "private/reference-records" / f"{qid}.json"
        ref = read_json(ref_path)
        items[qid] = ref["items"]
        guards[qid] = ref["guards"]
        references[qid] = record(ref_path)
    return {
        "questions": questions,
        "map_sources": {qid: sources for qid in ALL_QUESTIONS},
        "packets": {qid: packet for qid in ALL_QUESTIONS},
        "drafts": drafts,
        "required_items": items,
        "critical_guards": guards,
        "reference_answers": references,
        "required_item_ids": {qid: [row["id"] for row in items[qid]] for qid in ALL_QUESTIONS},
        "critical_guard_ids": {qid: [row["id"] for row in guards[qid]] for qid in ALL_QUESTIONS},
    }


def freeze_loop() -> None:
    if not (HERE / "draft-manifest-v1.json").exists():
        raise RuntimeError("build derived drafts first")
    current = read_json(ROOT_FREEZE)
    if current.get("status") == "frozen":
        raise RuntimeError("prompt loop is already frozen")
    if read_json(HERE / "validation/derived-coverage-check-v2.json")["status"] != "pass":
        raise RuntimeError("derived coverage did not pass")
    data = normalized_inputs()
    seed_freeze = read_json(SEED_ROOT / "freeze-manifest-v1.json")
    map_prompt = ROOT / "prompts/jit-branch-map-v36.md"
    revision_prompt = ROOT / "prompts/jit-branch-map-revision-v24.md"
    paths = [
        HERE / "origin-v1.md", HERE / "test-protocol-v1.md", HERE / "source-coverage-v2.md",
        HERE / "run_loop_v1.py", HERE / "input/questions.json", HERE / "private/derivation-manifest-v2.json",
        HERE / "private/source-coverage-v2.json", HERE / "validation/derived-coverage-check-v2.json",
        HERE / "validation/derived-substantive-review-v1.md",
        HERE / "draft-manifest-v1.json", map_prompt, revision_prompt,
        ROOT / seed_freeze["prompts"]["core"]["path"], ROOT / seed_freeze["prompts"]["answer_schema"]["path"],
        ROOT / seed_freeze["prompts"]["judge_rubric"]["path"], ROOT / seed_freeze["component"]["path"],
        SEED_ROOT / "candidate/packets/CX-17.md", SEED_ROOT / "private/required-items-v3.json",
        SEED_ROOT / "validation/independent-source-rereview-v3.md",
    ]
    for qid in ALL_QUESTIONS[1:]:
        paths.append(HERE / "private/reference-records" / f"{qid}.json")
    for draft in data["drafts"].values():
        paths.append(ROOT / draft["artifact_dir"] / "answer.md")
    for source in data["map_sources"]["CX-17"]:
        paths.append(ROOT / source["path"])
    value = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "frozen_on": "2026-08-23",
        "authorization": "User authorized skill updates and a bounded CX-17 derived-neighbor prompt loop.",
        "history": {"required": False, "used": True, "path": "experiments/jit-v24-v19-eight-question-luna-accuracy-loop-v1/iteration-summary-v1.jsonl", "selected_seed": "map v36 plus revision v24 from iterations 50-51"},
        "question_generator": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"},
        "reference_builder": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"},
        "candidate": CANDIDATE,
        "judge": JUDGE,
        "questions": list(ALL_QUESTIONS),
        "adaptive_questions": list(ADAPTIVE),
        "holdout_questions": list(HOLDOUT),
        "derived_review_status": "experimental_coverage_only",
        "prompts": {
            "map": record(map_prompt), "revision": record(revision_prompt),
            "core": seed_freeze["prompts"]["core"], "answer_schema": seed_freeze["prompts"]["answer_schema"],
            "judge_rubric": seed_freeze["prompts"]["judge_rubric"],
        },
        "component": seed_freeze["component"],
        "stop_rule": {
            "primary": {"measure": "legal_accuracy", "operator": ">=", "value": 95, "quantifier": "every_adaptive_question"},
            "additional_constraints": ["zero_material_legal_errors", "all_critical_guards_pass"],
            "consecutive_passing_iterations": 3,
            "maximum_completed_iterations": 100,
            "holdout_rule": "each held-out question passes the same per-answer constraints once; failure does not reopen adaptive training",
        },
        "expected_calls": {"per_adaptive_iteration": 12, "heldout_after_success": 6, "maximum_adaptive": 1200},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in sorted(set(paths))},
    }
    ROOT_FREEZE.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "LOOP_FROZEN", "adaptive_questions": list(ADAPTIVE), "stop_rule": value["stop_rule"]}, indent=2))


def load_root_freeze() -> dict[str, Any]:
    value = read_json(ROOT_FREEZE)
    if value.get("status") != "frozen":
        raise RuntimeError("prompt loop is not frozen")
    for relative, expected in value["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"loop frozen artifact changed: {relative}")
    return value


def iteration_dir(number: int) -> Path:
    return HERE / "iterations" / f"{number:03d}"


def load_iteration(number: int) -> dict[str, Any]:
    return read_json(iteration_dir(number) / "freeze-manifest-v1.json")


def prepare_iteration(number: int, map_prompt: Path, revision_prompt: Path, parent: int | None) -> None:
    root = load_root_freeze()
    target = iteration_dir(number)
    if target.exists() or not 1 <= number <= root["stop_rule"]["maximum_completed_iterations"]:
        raise RuntimeError("invalid or existing iteration")
    if number == 1 and parent is not None:
        raise RuntimeError("iteration 1 cannot have a parent")
    if number > 1 and (parent is None or parent >= number):
        raise RuntimeError("later iteration requires an earlier parent")
    seed_freeze = read_json(SEED_ROOT / "freeze-manifest-v1.json")
    data = normalized_inputs()
    prompts = {
        "map": record(map_prompt), "revision": record(revision_prompt),
        "core": seed_freeze["prompts"]["core"], "answer_schema": seed_freeze["prompts"]["answer_schema"],
        "judge_rubric": seed_freeze["prompts"]["judge_rubric"],
    }
    frozen = {
        "schema_version": 1, "experiment_id": HERE.name, "iteration": number, "status": "frozen",
        "parent_iteration": parent, "question_ids": list(ADAPTIVE),
        **data, "prompts": prompts, "candidate": CANDIDATE, "judge": JUDGE,
        "component": seed_freeze["component"], "input_limit_characters": 1_048_576,
        "expected_calls": {"map": 4, "revision": 4, "judge": 4, "total": 12},
        "stop_rule": root["stop_rule"],
    }
    frozen["parent_prompt_hashes"] = None if parent is None else {name: load_iteration(parent)["prompts"][name]["sha256"] for name in ("map", "revision")}
    target.mkdir(parents=True)
    (target / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "ITERATION_FROZEN", "iteration": number, "parent": parent, "prompts": prompts}, indent=2))


def prior_summaries() -> list[dict[str, Any]]:
    if not SUMMARY.exists():
        return []
    return [json.loads(line) for line in SUMMARY.read_text(encoding="utf-8").splitlines() if line.strip()]


def check_iteration(number: int) -> None:
    root = load_root_freeze()
    frozen = load_iteration(number)
    checks: list[dict[str, Any]] = []

    def add(name: str, passed: bool, detail: Any = None) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    add("candidate_identity", frozen["candidate"] == CANDIDATE, frozen["candidate"])
    add("judge_identity", frozen["judge"] == JUDGE, frozen["judge"])
    add("question_schedule", frozen["question_ids"] == list(ADAPTIVE), frozen["question_ids"])
    add("call_count", frozen["expected_calls"]["total"] == 12, frozen["expected_calls"])
    add("coverage_gate", read_json(HERE / "validation/derived-coverage-check-v2.json")["status"] == "pass")
    add("review_status", root["derived_review_status"] == "experimental_coverage_only")
    add("prompt_hashes", all(digest(ROOT / frozen["prompts"][name]["path"]) == frozen["prompts"][name]["sha256"] for name in ("map", "revision")))
    add("all_drafts_present", all((ROOT / frozen["drafts"][qid]["artifact_dir"] / "answer.md").exists() for qid in ADAPTIVE))
    private_tokens = [row["id"] for qid in ADAPTIVE for row in frozen["required_items"][qid] + frozen["critical_guards"][qid]]
    packet_text = base.read_record(frozen["packets"]["CX-17"])
    add("candidate_private_leakage", not any(token in packet_text for token in private_tokens))
    if number == 1:
        add("baseline_prompts", frozen["prompts"]["map"]["sha256"] == root["prompts"]["map"]["sha256"] and frozen["prompts"]["revision"]["sha256"] == root["prompts"]["revision"]["sha256"])
    else:
        changed = [name for name in ("map", "revision") if frozen["prompts"][name]["sha256"] != frozen["parent_prompt_hashes"][name]]
        parent_summary = next((row for row in prior_summaries() if row["iteration"] == frozen["parent_iteration"]), None)
        allowed_repeat = bool(parent_summary and parent_summary["iteration_passed_constraints"] and not changed)
        add("one_change_or_stability_repeat", len(changed) == 1 or allowed_repeat, {"changed": changed, "allowed_repeat": allowed_repeat})
        if changed:
            changed_text = base.read_record(frozen["prompts"][changed[0]])
            banned = ["CX-17", "CX17-N", "1681m", "1002.9", "FCRA", "ECOA", "bureau", "credit score"]
            add("overfit_screen", not any(token.casefold() in changed_text.casefold() for token in banned), banned)
    result = {"status": "pass" if all(row["passed"] for row in checks) else "fail", "checks": checks}
    (iteration_dir(number) / "preflight-v1.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if result["status"] != "pass":
        raise RuntimeError("iteration preflight failed")
    print(json.dumps(result, indent=2))


def judge_prompt(frozen: Mapping[str, Any], qid: str, answer: str) -> str:
    question = question_block(frozen["questions"][qid])
    item_lines = []
    for row in frozen["required_items"][qid]:
        line = f"{row['id']}. {row['proposition']}"
        if row.get("boundaries"):
            line += "\nBOUNDARIES " + json.dumps(row["boundaries"], ensure_ascii=False)
        item_lines.append(line)
    guard_lines = []
    for row in frozen["critical_guards"][qid]:
        line = f"{row['id']}. {row.get('text', row.get('guard', ''))}"
        if row.get("breach"):
            line += f"\nBREACH: {row['breach']}"
        guard_lines.append(line)
    reference = "No separate current-format reviewed reference answer. Use the frozen source and controls."
    if frozen["reference_answers"].get(qid):
        reference = read_json(ROOT / frozen["reference_answers"][qid]["path"])["reference_answer"]
    return f"""{base.read_record(frozen['prompts']['judge_rubric']).rstrip()}

{question}

SUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY
{base.read_record(frozen['packets'][qid]).rstrip()}

PRIVATE SOURCE-GROUNDED REFERENCE
{reference}

PRIVATE REQUIRED ITEMS AND STATE BOUNDARIES
{chr(10).join(item_lines)}

PRIVATE CRITICAL GUARDS
{chr(10).join(guard_lines)}

CANDIDATE A
{answer}"""


def run_question_set(frozen: dict[str, Any], target: Path, qids: tuple[str, ...]) -> None:
    base.HERE = target
    base.judge_prompt = judge_prompt
    load_playmaker_provider_env()
    maps = parallel([(frozen, qid) for qid in qids], base.run_map, workers=len(qids))
    map_by_id = {row["question"]: row for row in maps}
    if any(map_by_id[qid]["status"] not in {"compiled", "invalid_map"} for qid in qids):
        raise RuntimeError("map wave incomplete")
    revisions = parallel([(frozen, qid, frozen["drafts"][qid], map_by_id[qid]) for qid in qids], base.run_revision, workers=len(qids))
    revision_by_id = {row["question"]: row for row in revisions}
    if any(revision_by_id[qid]["status"] != "answered" for qid in qids):
        raise RuntimeError("revision wave incomplete")
    judgments = parallel([(frozen, qid, revision_by_id[qid]) for qid in qids], base.run_judge, workers=len(qids))
    if any(row["status"] != "complete" for row in judgments):
        raise RuntimeError("judge wave incomplete")


def analyze_judgments(target: Path, qids: tuple[str, ...]) -> dict[str, Any]:
    rows = base.latest(target / "judge-manifest-sol-v1.jsonl")
    questions: dict[str, Any] = {}
    for qid in qids:
        row = rows[f"sol:{qid}:judge"]
        profile = row["profile"]
        accuracy = float(profile["dimensions"]["legal_accuracy"]["score"])
        material_errors = profile["material_legal_errors"]
        breached = [guard["id"] for guard in profile["critical_guards"] if guard["status"] == "breached"]
        passed = accuracy >= 95 and not material_errors and not breached
        questions[qid] = {
            "legal_accuracy": accuracy,
            "aggregate": row["aggregate"],
            "dimensions": {name: profile["dimensions"][name]["score"] for name in WEIGHTS},
            "material_legal_errors": material_errors,
            "material_omissions": profile["material_omissions"],
            "breached_guards": breached,
            "required_items": profile["required_items"],
            "passed_constraints": passed,
            "artifact_dir": row["artifact_dir"],
        }
    return {
        "questions": questions,
        "all_passed_constraints": all(row["passed_constraints"] for row in questions.values()),
        "minimum_legal_accuracy": min(row["legal_accuracy"] for row in questions.values()),
        "mean_legal_accuracy": sum(row["legal_accuracy"] for row in questions.values()) / len(questions),
        "mean_aggregate": sum(row["aggregate"] for row in questions.values()) / len(questions),
    }


def run_iteration(number: int) -> None:
    check_iteration(number)
    frozen = load_iteration(number)
    target = iteration_dir(number)
    run_question_set(frozen, target, ADAPTIVE)
    result = analyze_judgments(target, ADAPTIVE)
    prompts = {name: frozen["prompts"][name]["sha256"] for name in ("map", "revision")}
    consecutive = 0
    if result["all_passed_constraints"]:
        consecutive = 1
        for prior in reversed(prior_summaries()):
            if prior["prompt_hashes"] != prompts or not prior["iteration_passed_constraints"]:
                break
            consecutive += 1
    result.update({"schema_version": 1, "iteration": number, "prompt_hashes": prompts, "parent_iteration": frozen["parent_iteration"], "iteration_passed_constraints": result.pop("all_passed_constraints"), "consecutive_passes": consecutive})
    (target / "analysis-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if not any(row["iteration"] == number for row in prior_summaries()):
        append_jsonl(SUMMARY, result)
    print(json.dumps(result, indent=2, ensure_ascii=False))


def heldout() -> None:
    root = load_root_freeze()
    summaries = prior_summaries()
    passing = [row for row in summaries if row["consecutive_passes"] >= root["stop_rule"]["consecutive_passing_iterations"]]
    if not passing:
        raise RuntimeError("adaptive stop rule has not passed")
    leader = passing[0]
    source = load_iteration(leader["iteration"])
    target = HERE / "heldout-v1"
    if target.exists():
        raise RuntimeError("held-out run already exists")
    target.mkdir()
    frozen = {**source, "iteration": "heldout-v1", "question_ids": list(HOLDOUT), "status": "frozen", "parent_iteration": leader["iteration"], "expected_calls": {"map": 2, "revision": 2, "judge": 2, "total": 6}}
    (target / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    run_question_set(frozen, target, HOLDOUT)
    result = analyze_judgments(target, HOLDOUT)
    result.update({"schema_version": 1, "status": "pass" if result["all_passed_constraints"] else "fail", "adaptive_prompt_iteration": leader["iteration"], "claim_boundary": "experimental process transfer; derived questions are not lawyer-reviewed"})
    (target / "analysis-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("drafts")
    sub.add_parser("freeze")
    prepare = sub.add_parser("prepare")
    prepare.add_argument("--iteration", type=int, required=True)
    prepare.add_argument("--map-prompt", type=Path, required=True)
    prepare.add_argument("--revision-prompt", type=Path, required=True)
    prepare.add_argument("--parent", type=int)
    check = sub.add_parser("check")
    check.add_argument("--iteration", type=int, required=True)
    run = sub.add_parser("run")
    run.add_argument("--iteration", type=int, required=True)
    sub.add_parser("heldout")
    args = parser.parse_args()
    if args.command == "drafts":
        build_drafts()
    elif args.command == "freeze":
        freeze_loop()
    elif args.command == "prepare":
        prepare_iteration(args.iteration, args.map_prompt.resolve(), args.revision_prompt.resolve(), args.parent)
    elif args.command == "check":
        check_iteration(args.iteration)
    elif args.command == "run":
        run_iteration(args.iteration)
    else:
        heldout()


if __name__ == "__main__":
    main()
