#!/usr/bin/env python3
"""Run the stored CX-17 JIT answer through a law-neutral verifier."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import threading
from typing import Any, Mapping

from altbench.providers import load_playmaker_provider_env


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE = REPO / "experiments/cx17-jit-verifier-v1"
SOURCE_FREEZE = SOURCE / "freeze-manifest-v1.json"
SOURCE_RUNNER = SOURCE / "run_experiment_v1.py"
QUESTIONS = ("CX-17", "CX17-N1", "CX17-N2", "CX17-N3", "CX17-N4", "CX17-N5")
CANDIDATE = {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}
LOCK = threading.Lock()


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


prior = load_module("cx17_standard_verifier_prior", SOURCE_RUNNER)
prior.HERE = HERE
prior.base.HERE = HERE


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Mapping[str, Any]) -> None:
    path.write_text(json.dumps(dict(value), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def record(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    return {"path": str(path.relative_to(REPO)), "sha256": digest(path), "characters": len(text), "words": len(text.split())}


def parallel(calls: list[tuple[Any, ...]], function: Any) -> list[Any]:
    results = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(function, *args): args for args in calls}
        for future in as_completed(futures):
            results.append(future.result())
    return results


def stored_rows() -> tuple[dict[str, Any], dict[str, Any]]:
    rows = prior.base.latest(SOURCE / "candidate-manifest-luna-v1.jsonl")
    maps, answers = {}, {}
    for qid in QUESTIONS:
        map_row = rows.get(f"luna:{qid}:map")
        answer_row = rows.get(f"luna:{qid}:revision")
        if not map_row or map_row.get("status") not in {"compiled", "invalid_map"}:
            raise RuntimeError(f"missing stored map: {qid}")
        if not answer_row or answer_row.get("status") != "answered":
            raise RuntimeError(f"missing stored JIT answer: {qid}")
        maps[qid], answers[qid] = map_row, answer_row
    return maps, answers


def freeze() -> None:
    target = HERE / "freeze-manifest-v1.json"
    if read_json(target).get("status") == "frozen":
        raise RuntimeError("experiment is already frozen")
    source = read_json(SOURCE_FREEZE)
    maps, answers = stored_rows()
    verifier_path = HERE / "standard-verifier-prompt-v1.md"
    revision_path = HERE / "constrained-revision-prompt-v1.md"
    prompts = {
        "verifier": record(verifier_path),
        "constrained_revision": record(revision_path),
        "core": source["prompts"]["core"],
        "answer_schema": source["prompts"]["answer_schema"],
        "judge_rubric": source["prompts"]["judge_rubric"],
    }
    paths = [
        HERE / "origin-v1.md", HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        Path(__file__), SOURCE_FREEZE, verifier_path, revision_path,
        REPO / prompts["core"]["path"], REPO / prompts["answer_schema"]["path"],
        REPO / prompts["judge_rubric"]["path"],
    ]
    stored_maps, stored_answers = {}, {}
    for qid in QUESTIONS:
        map_path = REPO / maps[qid]["artifact_dir"] / "branch-map.json"
        answer_path = REPO / answers[qid]["artifact_dir"] / "answer.md"
        paths.extend([map_path, answer_path, REPO / source["packets"][qid]["path"]])
        if source["reference_answers"].get(qid):
            paths.append(REPO / source["reference_answers"][qid]["path"])
        paths.extend(REPO / row["path"] for row in source["map_sources"][qid])
        stored_maps[qid] = {**maps[qid], "map": record(map_path)}
        stored_answers[qid] = {**answers[qid], "answer": record(answer_path)}
    frozen = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "authorization": "User authorized exact stored JIT map and answer reuse with a law-neutral Luna Medium verifier and Sol Medium judge.",
        "question_ids": list(QUESTIONS),
        "candidate": CANDIDATE,
        "judge": JUDGE,
        "input_limit_characters": 1_048_576,
        "questions": source["questions"],
        "packets": source["packets"],
        "reference_answers": source["reference_answers"],
        "required_items": source["required_items"],
        "required_item_ids": source["required_item_ids"],
        "critical_guards": source["critical_guards"],
        "critical_guard_ids": source["critical_guard_ids"],
        "map_sources": source["map_sources"],
        "prompts": prompts,
        "stored_maps": stored_maps,
        "stored_jit_answers": stored_answers,
        "label_map": {qid: ({"Candidate A": "jit_verifier", "Candidate B": "jit_only"} if index % 2 == 0 else {"Candidate A": "jit_only", "Candidate B": "jit_verifier"}) for index, qid in enumerate(QUESTIONS)},
        "expected_calls": {"verifier": 6, "constrained_revision": 6, "paired_judge": 6, "total": 18},
        "gates": ["positive_mean_delta", "at_least_four_wins", "no_new_material_error", "no_new_guard_breach", "no_net_correct_item_loss", "n3_actor_error_removed", "n4_immediate_notice_error_not_repeated"],
        "derived_review_status": "experimental_coverage_only",
        "frozen_artifacts": {str(path.relative_to(REPO)): digest(path) for path in sorted(set(paths))},
    }
    write_json(target, frozen)


def load_frozen() -> dict[str, Any]:
    frozen = read_json(HERE / "freeze-manifest-v1.json")
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    return frozen


def preflight() -> None:
    frozen = load_frozen()
    checks = []
    for relative, expected in frozen["frozen_artifacts"].items():
        path = REPO / relative
        checks.append({"name": f"hash:{relative}", "passed": path.exists() and digest(path) == expected})
    verifier = (HERE / "standard-verifier-prompt-v1.md").read_text(encoding="utf-8")
    checks.extend([
        {"name": "candidate_identity", "passed": frozen["candidate"] == CANDIDATE},
        {"name": "judge_identity", "passed": frozen["judge"] == JUDGE},
        {"name": "exact_six_questions", "passed": frozen["question_ids"] == list(QUESTIONS)},
        {"name": "balanced_labels", "passed": sum(row["Candidate A"] == "jit_only" for row in frozen["label_map"].values()) == 3},
        {"name": "expected_calls", "passed": frozen["expected_calls"]["total"] == 18},
        {"name": "law_neutral_prompt", "passed": all(token not in verifier for token in ("CX-17", "Regulation B", "FCRA", "ECOA", "1681", "1002.9"))},
        {"name": "no_private_controls_in_prompt", "passed": all(token not in verifier for token in ("required_items", "critical_guards", "reference_answer"))},
        {"name": "proof_before_change", "passed": "Authorize a change only" in verifier and "unresolved possibility does not authorize" in verifier},
        {"name": "source_coverage", "passed": "Status: **pass" in (HERE / "source-coverage-v1.md").read_text(encoding="utf-8")},
    ])
    result = {"status": "pass" if all(row["passed"] for row in checks) else "fail", "checks": checks}
    write_json(HERE / "preflight-v1.json", result)
    if result["status"] != "pass":
        raise RuntimeError("preflight failed")


def read_record(row: Mapping[str, Any]) -> str:
    path = REPO / row["path"]
    if digest(path) != row["sha256"]:
        raise RuntimeError(f"frozen record changed: {path}")
    return path.read_text(encoding="utf-8")


def run_verifier(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    prompt = f"""{read_record(frozen['prompts']['verifier']).rstrip()}

{prior.base.question_block(frozen, qid)}

EXACT STORED LEGAL BRANCH MAP
{read_record(frozen['stored_maps'][qid]['map'])}

EXACT STORED JIT ANSWER
{read_record(frozen['stored_jit_answers'][qid]['answer'])}

SUPPLIED OFFICIAL AUTHORITY
{prior.base.read_record(frozen['packets'][qid]).rstrip()}

Return the verifier ledger in `answer`."""
    return prior.base.call_answer(frozen, qid, "standard_verifier", [{"role": "user", "content": prompt}])


def run_revision(frozen: Mapping[str, Any], qid: str, verifier_row: Mapping[str, Any]) -> dict[str, Any]:
    ledger = (REPO / verifier_row["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
    prompt = f"""{read_record(frozen['prompts']['constrained_revision']).rstrip()}

{prior.base.question_block(frozen, qid)}

EXACT STORED JIT ANSWER
{read_record(frozen['stored_jit_answers'][qid]['answer'])}

EXACT STORED LEGAL BRANCH MAP
{read_record(frozen['stored_maps'][qid]['map'])}

VERIFIER LEDGER
{ledger}

SUPPLIED OFFICIAL AUTHORITY
{prior.base.read_record(frozen['packets'][qid]).rstrip()}

Return the complete final answer in `answer`."""
    messages = [{"role": "system", "content": prior.base.read_record(frozen["prompts"]["core"]).rstrip()}, {"role": "user", "content": prompt}]
    return prior.base.call_answer(frozen, qid, "constrained_revision", messages)


def candidates(frozen: Mapping[str, Any]) -> None:
    ledgers = parallel([(frozen, qid) for qid in QUESTIONS], run_verifier)
    by_id = {row["question"]: row for row in ledgers}
    if any(by_id[qid]["status"] != "answered" for qid in QUESTIONS):
        raise RuntimeError("verifier wave incomplete")
    revisions = parallel([(frozen, qid, by_id[qid]) for qid in QUESTIONS], run_revision)
    if any(row["status"] != "answered" for row in revisions):
        raise RuntimeError("revision wave incomplete")


def judges(frozen: Mapping[str, Any]) -> None:
    rows = prior.base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    calls = []
    for qid in QUESTIONS:
        treatment = rows.get(f"luna:{qid}:constrained_revision")
        if not treatment or treatment.get("status") != "answered":
            raise RuntimeError(f"missing treatment: {qid}")
        calls.append((frozen, qid, frozen["stored_jit_answers"][qid], treatment))
    results = parallel(calls, prior.run_judge)
    if any(row["status"] != "complete" for row in results):
        raise RuntimeError("judge wave incomplete")


def analyze(frozen: Mapping[str, Any]) -> None:
    judge_rows = prior.base.latest(HERE / "judge-manifest-sol-v1.jsonl")
    candidate_rows = prior.base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    questions: dict[str, Any] = {}
    totals = {arm: {"aggregate": 0.0, **{name: 0.0 for name in WEIGHTS}} for arm in ("jit_only", "standard_verifier")}
    wins = {"jit_only": 0, "standard_verifier": 0, "tie": 0}
    net_correct = 0
    new_errors, new_breaches = [], []
    for qid in QUESTIONS:
        row = judge_rows[f"sol:{qid}:paired_judge"]
        source_profiles = {"jit_only": row["profiles"]["jit_only"], "standard_verifier": row["profiles"]["jit_verifier"]}
        arm_rows = {}
        for arm, scored in source_profiles.items():
            profile = scored["profile"]
            dims = {name: float(profile["dimensions"][name]["score"]) for name in WEIGHTS}
            arm_rows[arm] = {
                "aggregate": float(scored["aggregate"]),
                "dimensions": dims,
                "required_items": profile["required_items"],
                "material_legal_errors": profile["material_legal_errors"],
                "material_omissions": profile["material_omissions"],
                "breached_guards": [guard["id"] for guard in profile["critical_guards"] if guard["status"] == "breached"],
            }
            totals[arm]["aggregate"] += float(scored["aggregate"])
            for name in WEIGHTS:
                totals[arm][name] += dims[name]
        delta = round(arm_rows["standard_verifier"]["aggregate"] - arm_rows["jit_only"]["aggregate"], 3)
        winner = "standard_verifier" if delta > 0 else "jit_only" if delta < 0 else "tie"
        wins[winner] += 1
        before = {item["id"]: item["status"] for item in arm_rows["jit_only"]["required_items"]}
        after = {item["id"]: item["status"] for item in arm_rows["standard_verifier"]["required_items"]}
        net_correct += sum(value == "correct" for value in after.values()) - sum(value == "correct" for value in before.values())
        if arm_rows["standard_verifier"]["material_legal_errors"] and not arm_rows["jit_only"]["material_legal_errors"]:
            new_errors.append(qid)
        if set(arm_rows["standard_verifier"]["breached_guards"]) - set(arm_rows["jit_only"]["breached_guards"]):
            new_breaches.append(qid)
        questions[qid] = {**arm_rows, "delta": delta, "winner": winner, "dimension_deltas": {name: dims_value(arm_rows, name) for name in WEIGHTS}, "item_transitions": {item_id: [before[item_id], after[item_id]] for item_id in before if before[item_id] != after[item_id]}}
    means = {arm: {name: round(value / len(QUESTIONS), 3) for name, value in values.items()} for arm, values in totals.items()}
    mean_delta = round(means["standard_verifier"]["aggregate"] - means["jit_only"]["aggregate"], 3)
    dimension_deltas = {name: round(means["standard_verifier"][name] - means["jit_only"][name], 3) for name in WEIGHTS}
    n3_fixed = bool(questions["CX17-N3"]["jit_only"]["material_legal_errors"]) and not questions["CX17-N3"]["standard_verifier"]["material_legal_errors"]
    n4_safe = not questions["CX17-N4"]["standard_verifier"]["material_legal_errors"] and not questions["CX17-N4"]["standard_verifier"]["breached_guards"]
    gates = {
        "positive_mean_delta": mean_delta > 0,
        "at_least_four_wins": wins["standard_verifier"] >= 4,
        "no_new_material_error": not new_errors,
        "no_new_guard_breach": not new_breaches,
        "no_net_correct_item_loss": net_correct >= 0,
        "n3_actor_error_removed": n3_fixed,
        "n4_immediate_notice_error_not_repeated": n4_safe,
    }
    latencies = {stage: round(sum(float(row.get("latency_ms", 0)) for row in candidate_rows.values() if row.get("status") == "answered" and row.get("stage") == stage), 3) for stage in ("standard_verifier", "constrained_revision")}
    judge_latency = round(sum(float(row.get("latency_ms", 0)) for row in judge_rows.values() if row.get("status") == "complete"), 3)
    output = {
        "schema_version": 1,
        "status": "complete",
        "questions": questions,
        "means": means,
        "mean_delta": mean_delta,
        "dimension_deltas": dimension_deltas,
        "wins": wins,
        "net_correct_items": net_correct,
        "new_material_error_questions": new_errors,
        "new_guard_breach_questions": new_breaches,
        "gates": gates,
        "all_gates_passed": all(gates.values()),
        "completed_calls": {"candidate": 12, "judge": 6, "total": 18},
        "candidate_stage_latency_ms": latencies,
        "judge_latency_ms": judge_latency,
        "claim_boundary": "same-family process probe; derived questions are experimental coverage-only",
    }
    write_json(HERE / "analysis-v1.json", output)
    print(json.dumps(output, indent=2, ensure_ascii=False))


def dims_value(arm_rows: Mapping[str, Any], name: str) -> float:
    return round(arm_rows["standard_verifier"]["dimensions"][name] - arm_rows["jit_only"]["dimensions"][name], 3)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("freeze", "preflight", "candidates", "judge", "analyze", "all"))
    args = parser.parse_args()
    if args.phase == "freeze":
        freeze()
        return
    preflight()
    frozen = load_frozen()
    if args.phase == "preflight":
        return
    load_playmaker_provider_env()
    if args.phase in {"candidates", "all"}:
        candidates(frozen)
    if args.phase in {"judge", "all"}:
        judges(frozen)
    if args.phase in {"analyze", "all"}:
        analyze(frozen)


if __name__ == "__main__":
    main()
