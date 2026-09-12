#!/usr/bin/env python3
"""Run the frozen CX-17 JIT-only versus JIT-plus-verifier experiment."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
from typing import Any, Mapping

from altbench.providers import load_playmaker_provider_env


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_PATH = REPO / "experiments/jit-v24-clean-new-questions-luna-v1/run_experiment_v1.py"
ADAPTIVE_PATH = REPO / "experiments/cx17-derived-neighbor-prompt-loop-v1/iterations/016/freeze-manifest-v1.json"
HOLDOUT_PATH = REPO / "experiments/cx17-derived-neighbor-prompt-loop-v1/heldout-v1/freeze-manifest-v1.json"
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


base = load_module("cx17_verifier_base", BASE_PATH)
base.HERE = HERE
base.QUESTIONS = QUESTIONS


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Mapping[str, Any]) -> None:
    path.write_text(json.dumps(dict(value), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def record(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    return {"path": str(path.relative_to(REPO)), "sha256": digest(path), "characters": len(text), "words": len(text.split())}


def append(path: Path, value: Mapping[str, Any]) -> None:
    with LOCK:
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(dict(value), sort_keys=True, ensure_ascii=False) + "\n")


def parallel(calls: list[tuple[Any, ...]], function: Any) -> list[Any]:
    results = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(function, *args): args for args in calls}
        for future in as_completed(futures):
            results.append(future.result())
    return results


def freeze() -> None:
    target = HERE / "freeze-manifest-v1.json"
    existing = read_json(target)
    if existing.get("status") == "frozen":
        raise RuntimeError("experiment is already frozen")
    adaptive, holdout = read_json(ADAPTIVE_PATH), read_json(HOLDOUT_PATH)
    merged = {}
    for key in ("questions", "drafts", "packets", "reference_answers", "required_items", "required_item_ids", "critical_guards", "critical_guard_ids", "map_sources"):
        merged[key] = {**adaptive[key], **holdout[key]}
    verifier = HERE / "verifier-prompt-v1.md"
    final_revision = HERE / "final-revision-prompt-v1.md"
    prompts = {**adaptive["prompts"], "verifier": record(verifier), "final_revision": record(final_revision)}
    paths = [
        HERE / "origin-v1.md", HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        Path(__file__), ADAPTIVE_PATH, HOLDOUT_PATH, verifier, final_revision,
        REPO / prompts["map"]["path"], REPO / prompts["revision"]["path"],
        REPO / prompts["core"]["path"], REPO / prompts["answer_schema"]["path"],
        REPO / prompts["judge_rubric"]["path"], REPO / adaptive["component"]["path"],
    ]
    for qid in QUESTIONS:
        paths.append(REPO / merged["packets"][qid]["path"])
        paths.append(REPO / merged["drafts"][qid]["artifact_dir"] / "answer.md")
        if merged["reference_answers"].get(qid):
            paths.append(REPO / merged["reference_answers"][qid]["path"])
        paths.extend(REPO / row["path"] for row in merged["map_sources"][qid])
    frozen = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "authorization": "User authorized CX-17 plus near-neighbor JIT and verifier scoring with Luna Medium and Sol Medium.",
        "question_ids": list(QUESTIONS),
        "candidate": CANDIDATE,
        "judge": JUDGE,
        "input_limit_characters": 1_048_576,
        "prompts": prompts,
        "component": adaptive["component"],
        **merged,
        "label_map": {qid: ({"Candidate A": "jit_only", "Candidate B": "jit_verifier"} if index % 2 == 0 else {"Candidate A": "jit_verifier", "Candidate B": "jit_only"}) for index, qid in enumerate(QUESTIONS)},
        "expected_calls": {"map": 6, "jit_revision": 6, "verifier": 6, "final_revision": 6, "paired_judge": 6, "total": 30},
        "gates": {"mean_delta_positive": True, "minimum_wins": 4, "no_new_guard_breach": True, "no_new_material_error": True, "no_net_correct_item_loss": True},
        "derived_review_status": "experimental_coverage_only",
        "frozen_artifacts": {str(path.relative_to(REPO)): digest(path) for path in sorted(set(paths))},
    }
    write_json(target, frozen)


def load_frozen() -> dict[str, Any]:
    value = read_json(HERE / "freeze-manifest-v1.json")
    if value.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    return value


def preflight() -> None:
    frozen = load_frozen()
    checks = []
    for relative, expected in frozen["frozen_artifacts"].items():
        path = REPO / relative
        checks.append({"name": f"hash:{relative}", "passed": path.exists() and digest(path) == expected})
    checks.extend([
        {"name": "candidate_identity", "passed": frozen["candidate"] == CANDIDATE},
        {"name": "judge_identity", "passed": frozen["judge"] == JUDGE},
        {"name": "six_questions", "passed": frozen["question_ids"] == list(QUESTIONS)},
        {"name": "balanced_labels", "passed": sum(v["Candidate A"] == "jit_only" for v in frozen["label_map"].values()) == 3},
        {"name": "source_coverage", "passed": "Status: **pass" in (HERE / "source-coverage-v1.md").read_text(encoding="utf-8")},
        {"name": "private_controls_not_in_verifier", "passed": "required_items" not in (HERE / "verifier-prompt-v1.md").read_text(encoding="utf-8")},
        {"name": "expected_calls", "passed": frozen["expected_calls"]["total"] == 30},
    ])
    result = {"status": "pass" if all(row["passed"] for row in checks) else "fail", "checks": checks}
    write_json(HERE / "preflight-v1.json", result)
    if result["status"] != "pass":
        raise RuntimeError("preflight failed")


def answer_text(row: Mapping[str, Any]) -> str:
    return (REPO / row["artifact_dir"] / "answer.md").read_text(encoding="utf-8")


def run_verifier(frozen: Mapping[str, Any], qid: str, map_row: Mapping[str, Any], jit_row: Mapping[str, Any]) -> dict[str, Any]:
    prompt = f"""{base.read_record(frozen['prompts']['verifier']).rstrip()}

{base.question_block(frozen, qid)}

EXACT JIT BRANCH MAP
{base.map_handoff(map_row)}

EXACT JIT ANSWER
{answer_text(jit_row)}

SUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY
{base.read_record(frozen['packets'][qid]).rstrip()}

Return the complete defect ledger in `answer`."""
    return base.call_answer(frozen, qid, "verifier", [{"role": "user", "content": prompt}])


def run_final(frozen: Mapping[str, Any], qid: str, map_row: Mapping[str, Any], jit_row: Mapping[str, Any], verifier_row: Mapping[str, Any]) -> dict[str, Any]:
    prompt = f"""{base.read_record(frozen['prompts']['final_revision']).rstrip()}

{base.question_block(frozen, qid)}

EXACT JIT ANSWER
{answer_text(jit_row)}

EXACT JIT BRANCH MAP
{base.map_handoff(map_row)}

EXACT VERIFIER LEDGER
{answer_text(verifier_row)}

SUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY
{base.read_record(frozen['packets'][qid]).rstrip()}

Return the complete final answer in `answer`."""
    return base.call_answer(frozen, qid, "final_revision", [{"role": "system", "content": base.read_record(frozen["prompts"]["core"]).rstrip()}, {"role": "user", "content": prompt}])


def candidates(frozen: Mapping[str, Any]) -> None:
    maps = parallel([(frozen, qid) for qid in QUESTIONS], base.run_map)
    map_by_id = {row["question"]: row for row in maps}
    if any(map_by_id[qid]["status"] not in {"compiled", "invalid_map"} for qid in QUESTIONS):
        raise RuntimeError("map wave incomplete")
    jit = parallel([(frozen, qid, frozen["drafts"][qid], map_by_id[qid]) for qid in QUESTIONS], base.run_revision)
    jit_by_id = {row["question"]: row for row in jit}
    if any(jit_by_id[qid]["status"] != "answered" for qid in QUESTIONS):
        raise RuntimeError("JIT revision wave incomplete")
    ledgers = parallel([(frozen, qid, map_by_id[qid], jit_by_id[qid]) for qid in QUESTIONS], run_verifier)
    ledger_by_id = {row["question"]: row for row in ledgers}
    if any(ledger_by_id[qid]["status"] != "answered" for qid in QUESTIONS):
        raise RuntimeError("verifier wave incomplete")
    finals = parallel([(frozen, qid, map_by_id[qid], jit_by_id[qid], ledger_by_id[qid]) for qid in QUESTIONS], run_final)
    if any(row["status"] != "answered" for row in finals):
        raise RuntimeError("final revision wave incomplete")


def score_profile_schema(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    return base.score_schema(frozen, qid)["properties"]["candidate"]


def paired_schema(frozen: Mapping[str, Any], qid: str) -> dict[str, Any]:
    profile = score_profile_schema(frozen, qid)
    return {
        "type": "object",
        "properties": {
            "question_id": {"type": "string", "enum": [qid]},
            "Candidate A": profile,
            "Candidate B": profile,
            "comparison": {
                "type": "object",
                "properties": {"winner": {"type": "string", "enum": ["Candidate A", "Candidate B", "Tie"]}, "rationale": {"type": "string"}},
                "required": ["winner", "rationale"],
                "additionalProperties": False,
            },
        },
        "required": ["question_id", "Candidate A", "Candidate B", "comparison"],
        "additionalProperties": False,
    }


def control_text(frozen: Mapping[str, Any], qid: str) -> tuple[str, str]:
    items = []
    for row in frozen["required_items"][qid]:
        items.append(f"{row['id']}. {row['proposition']}" + ("\nBOUNDARIES " + json.dumps(row["boundaries"], ensure_ascii=False) if row.get("boundaries") else ""))
    guards = []
    for row in frozen["critical_guards"][qid]:
        guards.append(f"{row['id']}. {row.get('text', row.get('guard', ''))}" + (f"\nBREACH: {row['breach']}" if row.get("breach") else ""))
    return "\n".join(items), "\n".join(guards)


def run_judge(frozen: Mapping[str, Any], qid: str, jit_row: Mapping[str, Any], final_row: Mapping[str, Any]) -> dict[str, Any]:
    manifest = HERE / "judge-manifest-sol-v1.jsonl"
    key = f"sol:{qid}:paired_judge"
    prior = base.latest(manifest).get(key)
    if prior and prior.get("status") in {"complete", "technical_exhausted"}:
        return prior
    answers = {"jit_only": answer_text(jit_row), "jit_verifier": answer_text(final_row)}
    labels = frozen["label_map"][qid]
    items, guards = control_text(frozen, qid)
    reference = "Use the frozen source and controls."
    if frozen["reference_answers"].get(qid):
        reference = read_json(REPO / frozen["reference_answers"][qid]["path"])["reference_answer"]
    prompt = f"""{base.read_record(frozen['prompts']['judge_rubric']).rstrip()}

Score Candidate A and Candidate B independently before comparing them. Do not infer the treatment, model, or process from style.

{base.question_block(frozen, qid)}

SUPPLIED COMPLETE CLEAN OFFICIAL AUTHORITY
{base.read_record(frozen['packets'][qid]).rstrip()}

PRIVATE SOURCE-GROUNDED REFERENCE
{reference}

PRIVATE REQUIRED ITEMS AND STATE BOUNDARIES
{items}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATE A
{answers[labels['Candidate A']]}

CANDIDATE B
{answers[labels['Candidate B']]}"""
    for attempt in range(1, 4):
        artifact = HERE / "run-v1/judge" / qid / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path, output_path = artifact / "schema.json", artifact / "output.json"
        write_json(schema_path, paired_schema(frozen, qid))
        (artifact / "input.txt").write_text(prompt, encoding="utf-8")
        started = {"cell_key": key, "status": "started", "question": qid, "stage": "paired_judge", "attempt": attempt, "neutral_labels": ["Candidate A", "Candidate B"], "hidden_mapping": labels, **frozen["judge"]}
        append(manifest, started)
        command = ["codex", "exec", "--model", frozen["judge"]["model"], "-c", f'model_reasoning_effort="{frozen["judge"]["effort"]}"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
        began = time.monotonic()
        with tempfile.TemporaryDirectory(prefix=f"altbench-cx17-verifier-{qid.lower()}-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        output = output_path.read_text(encoding="utf-8") if output_path.exists() else ""
        latency = round((time.monotonic() - began) * 1000, 3)
        if completed.returncode == 0 and output.strip():
            try:
                value = json.loads(output)
                profiles = {}
                for label, arm in labels.items():
                    profile = value[label]
                    item_ids = [row["id"] for row in profile["required_items"]]
                    guard_ids = [row["id"] for row in profile["critical_guards"]]
                    if item_ids != frozen["required_item_ids"][qid] or guard_ids != frozen["critical_guard_ids"][qid]:
                        raise ValueError("judge control IDs or order changed")
                    aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
                    profiles[arm] = {"aggregate": aggregate, "profile": profile, "neutral_label": label}
                row = {**started, "status": "complete", "profiles": profiles, "comparison": value["comparison"], "latency_ms": latency, "returncode": completed.returncode, "artifact_dir": str(artifact.relative_to(REPO))}
            except Exception as exc:
                row = {**started, "status": "malformed_usable", "error": f"{type(exc).__name__}: {exc}", "latency_ms": latency, "returncode": completed.returncode, "artifact_dir": str(artifact.relative_to(REPO))}
            append(manifest, row)
            print("JUDGE_DONE " + json.dumps(row, sort_keys=True), flush=True)
            return row
        error = completed.stderr[-1500:]
        retry = completed.returncode != 0 and any(token in error.casefold() for token in ("connect", "timeout", "429", "502", "503", "504", "temporar", "unavailable", "rate limit", "quota"))
        row = {**started, "status": "judge_error", "returncode": completed.returncode, "error": error, "retryable": retry, "latency_ms": latency, "artifact_dir": str(artifact.relative_to(REPO))}
        append(manifest, row)
        if retry and attempt < 3:
            time.sleep(2 ** attempt)
            continue
        exhausted = {**row, "status": "technical_exhausted"}
        append(manifest, exhausted)
        return exhausted
    raise AssertionError("unreachable")


def judges(frozen: Mapping[str, Any]) -> None:
    records = base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    calls = []
    for qid in QUESTIONS:
        jit = records.get(f"luna:{qid}:revision")
        final = records.get(f"luna:{qid}:final_revision")
        if not jit or not final or jit.get("status") != "answered" or final.get("status") != "answered":
            raise RuntimeError(f"missing candidate pair: {qid}")
        calls.append((frozen, qid, jit, final))
    results = parallel(calls, run_judge)
    if any(row["status"] != "complete" for row in results):
        raise RuntimeError("judge wave incomplete")


def item_value(status: str) -> int:
    return {"correct": 3, "partial": 2, "incorrect": 1, "not_addressed": 0}[status]


def analyze(frozen: Mapping[str, Any]) -> None:
    rows = base.latest(HERE / "judge-manifest-sol-v1.jsonl")
    candidate_rows = base.latest(HERE / "candidate-manifest-luna-v1.jsonl")
    questions = {}
    totals = {arm: {"aggregate": 0.0, **{name: 0.0 for name in WEIGHTS}} for arm in ("jit_only", "jit_verifier")}
    wins = {"jit_only": 0, "jit_verifier": 0, "tie": 0}
    net_correct = 0
    new_errors, new_breaches = [], []
    for qid in QUESTIONS:
        row = rows[f"sol:{qid}:paired_judge"]
        arm_rows = {}
        for arm in ("jit_only", "jit_verifier"):
            scored = row["profiles"][arm]
            profile = scored["profile"]
            dims = {name: float(profile["dimensions"][name]["score"]) for name in WEIGHTS}
            arm_rows[arm] = {"aggregate": float(scored["aggregate"]), "dimensions": dims, "required_items": profile["required_items"], "material_legal_errors": profile["material_legal_errors"], "material_omissions": profile["material_omissions"], "breached_guards": [g["id"] for g in profile["critical_guards"] if g["status"] == "breached"]}
            totals[arm]["aggregate"] += float(scored["aggregate"])
            for name in WEIGHTS:
                totals[arm][name] += dims[name]
        delta = round(arm_rows["jit_verifier"]["aggregate"] - arm_rows["jit_only"]["aggregate"], 3)
        winner = "jit_verifier" if delta > 0 else "jit_only" if delta < 0 else "tie"
        wins[winner] += 1
        before = {item["id"]: item["status"] for item in arm_rows["jit_only"]["required_items"]}
        after = {item["id"]: item["status"] for item in arm_rows["jit_verifier"]["required_items"]}
        net_correct += sum(v == "correct" for v in after.values()) - sum(v == "correct" for v in before.values())
        if arm_rows["jit_verifier"]["material_legal_errors"] and not arm_rows["jit_only"]["material_legal_errors"]:
            new_errors.append(qid)
        if set(arm_rows["jit_verifier"]["breached_guards"]) - set(arm_rows["jit_only"]["breached_guards"]):
            new_breaches.append(qid)
        questions[qid] = {**arm_rows, "delta": delta, "winner": winner, "item_transitions": {item_id: [before[item_id], after[item_id]] for item_id in before if before[item_id] != after[item_id]}}
    means = {arm: {name: round(value / len(QUESTIONS), 3) for name, value in values.items()} for arm, values in totals.items()}
    mean_delta = round(means["jit_verifier"]["aggregate"] - means["jit_only"]["aggregate"], 3)
    gates = {"mean_delta_positive": mean_delta > 0, "minimum_wins": wins["jit_verifier"] >= 4, "no_new_guard_breach": not new_breaches, "no_new_material_error": not new_errors, "no_net_correct_item_loss": net_correct >= 0}
    latencies = {stage: round(sum(float(row.get("latency_ms", 0)) for key, row in candidate_rows.items() if row.get("status") == "answered" and row.get("stage") == stage), 3) for stage in ("map", "revision", "verifier", "final_revision")}
    output = {"schema_version": 1, "status": "complete", "questions": questions, "means": means, "mean_delta": mean_delta, "wins": wins, "net_correct_items": net_correct, "new_material_error_questions": new_errors, "new_guard_breach_questions": new_breaches, "gates": gates, "all_gates_passed": all(gates.values()), "completed_calls": {"candidate": 24, "judge": 6, "total": 30}, "candidate_stage_latency_ms": latencies, "claim_boundary": "experimental process comparison; derived questions are not lawyer-reviewed"}
    write_json(HERE / "analysis-v1.json", output)
    print(json.dumps(output, indent=2, ensure_ascii=False))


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
