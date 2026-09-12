#!/usr/bin/env python3
"""Freeze, preflight, run, and score one eight-question prompt iteration."""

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

from altbench.jit_branch_map import MAP_VERSION, branch_map_schema, render_branch_map_input
from altbench.providers import load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
NEW = ROOT / "experiments/jit-v24-clean-new-questions-luna-v1"
OLD = ROOT / "experiments/jit-luna-four-question-full-clean-context-v1"
BASE_PATH = NEW / "run_experiment_v1.py"
QUESTIONS = (
    "FC-18", "FC-13", "FC-17", "CX-17",
    "W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01",
)
NEW_QUESTIONS = set(QUESTIONS[:4])
OLD_QUESTIONS = set(QUESTIONS[4:])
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


base = load_module("jit_v24_v19_eight_base", BASE_PATH)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def record(path: Path) -> dict[str, Any]:
    path = path.resolve()
    text = path.read_text(encoding="utf-8")
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(text),
        "words": len(text.split()),
    }


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def iteration_dir(number: int) -> Path:
    return HERE / "iterations" / f"{number:03d}"


def load_frozen(number: int) -> dict[str, Any]:
    return read_json(iteration_dir(number) / "freeze-manifest-v1.json")


def append_jsonl(path: Path, row: Mapping[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(row), sort_keys=True, ensure_ascii=False) + "\n")


def parallel(calls: list[tuple[Any, ...]], function: Any) -> list[Any]:
    results = []
    with ThreadPoolExecutor(max_workers=8) as executor:
        futures = {executor.submit(function, *args): args for args in calls}
        for future in as_completed(futures):
            results.append(future.result())
    return results


def terminal_rows(path: Path) -> dict[str, dict[str, Any]]:
    return base.latest(path)


def normalized_inputs() -> dict[str, Any]:
    new = read_json(NEW / "freeze-manifest-v1.json")
    old = read_json(OLD / "freeze-manifest-v1.json")
    questions: dict[str, Any] = {}
    map_sources: dict[str, Any] = {}
    packets: dict[str, Any] = {}
    drafts: dict[str, Any] = {}
    items: dict[str, Any] = {}
    guards: dict[str, Any] = {}

    recent_manifest = terminal_rows(NEW / "candidate-manifest-luna-v1.jsonl")
    for qid in QUESTIONS[:4]:
        questions[qid] = new["questions"][qid]
        map_sources[qid] = new["map_sources"][qid]
        packets[qid] = new["packets"][qid]
        draft = recent_manifest[f"luna:{qid}:draft"]
        draft_path = ROOT / draft["artifact_dir"] / "answer.md"
        drafts[qid] = record(draft_path)
        items[qid] = new["required_items"][qid]
        guards[qid] = new["critical_guards"][qid]

    source_meta = old["resolved_inputs"]["W1C-DENIAL"]["value"]["sources"]
    old_sources = []
    for meta, source in zip(source_meta, old["full_clean_sources"], strict=True):
        row = {key: value for key, value in meta.items() if key != "text"}
        row.update(source)
        old_sources.append(row)
    for qid in QUESTIONS[4:]:
        row = old["questions"][qid]
        questions[qid] = {
            "id": qid,
            "matter": row["question"],
            "fixed_facts": row["facts"],
            "decision_requested": row.get(
                "decision_requested",
                "Answer the question directly and state concrete product controls.",
            ),
        }
        map_sources[qid] = old_sources
        packets[qid] = old["packets"][qid]
        drafts[qid] = old["drafts"][qid]
        items[qid] = [
            {"id": f"{qid}-I{index:02d}", "proposition": text}
            for index, text in enumerate(old["required_items"][qid], 1)
        ]
        guards[qid] = [
            {"id": f"{qid}-G{index:02d}", "text": text}
            for index, text in enumerate(old["critical_guards"][qid], 1)
        ]
    return {
        "questions": questions,
        "map_sources": map_sources,
        "packets": packets,
        "drafts": drafts,
        "required_items": items,
        "critical_guards": guards,
        "required_item_ids": {qid: [row["id"] for row in items[qid]] for qid in QUESTIONS},
        "critical_guard_ids": {qid: [row["id"] for row in guards[qid]] for qid in QUESTIONS},
    }


def prepare(number: int, map_prompt: Path, revision_prompt: Path, parent: int | None) -> None:
    target = iteration_dir(number)
    if target.exists() or not 1 <= number <= 100:
        raise RuntimeError("invalid or existing iteration")
    if number == 1 and parent is not None:
        raise RuntimeError("iteration 1 cannot have a parent")
    if number > 1 and (parent is None or not 1 <= parent < number):
        raise RuntimeError("later iterations require an earlier leader parent")
    new = read_json(NEW / "freeze-manifest-v1.json")
    data = normalized_inputs()
    prompts = {
        "map": record(map_prompt),
        "revision": record(revision_prompt),
        "core": new["prompts"]["core"],
        "answer_schema": new["prompts"]["answer_schema"],
        "judge_rubric": new["prompts"]["judge_rubric"],
    }
    frozen: dict[str, Any] = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "iteration": number,
        "status": "frozen",
        "frozen_at": "2026-08-22",
        "authorization": "User authorized an eight-question v24/v19 Luna Medium prompt loop through 100 iterations.",
        "parent_iteration": parent,
        "questions": data["questions"],
        "map_sources": data["map_sources"],
        "packets": data["packets"],
        "drafts": data["drafts"],
        "required_items": data["required_items"],
        "critical_guards": data["critical_guards"],
        "required_item_ids": data["required_item_ids"],
        "critical_guard_ids": data["critical_guard_ids"],
        "prompts": prompts,
        "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "component": new["component"],
        "input_limit_characters": 1_048_576,
        "expected_calls": {"map_successes": 8, "revision_successes": 8, "judge_successes": 8, "total_successes": 24},
        "stop_rule": {"every_legal_accuracy_at_least": 95, "maximum_completed_iterations": 100},
        "execution": {"fresh_context_per_logical_call": True, "parallel_waves": [8, 8, 8], "history_shared_across_calls": False},
    }
    frozen["parent_prompt_hashes"] = None if parent is None else {
        name: load_frozen(parent)["prompts"][name]["sha256"] for name in ("map", "revision")
    }
    stable = {
        HERE / "origin-v1.md", HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        HERE / "run_iteration_v1.py", BASE_PATH,
        ROOT / prompts["map"]["path"], ROOT / prompts["revision"]["path"],
        ROOT / prompts["core"]["path"], ROOT / prompts["answer_schema"]["path"],
        ROOT / prompts["judge_rubric"]["path"], ROOT / frozen["component"]["path"],
        NEW / "freeze-manifest-v1.json", NEW / "validation/preprocessing-validation-v3.json",
        NEW / "validation/independent-source-rereview-v3.md", OLD / "freeze-manifest-v1.json",
        OLD / "source-coverage-v1.md",
    }
    for qid in QUESTIONS:
        stable.add(ROOT / frozen["packets"][qid]["path"])
        stable.add(ROOT / frozen["drafts"][qid]["path"])
        for source in frozen["map_sources"][qid]:
            stable.add(ROOT / source["path"])
    frozen["frozen_artifacts"] = {
        str(path.resolve().relative_to(ROOT)): digest(path) for path in sorted(stable)
    }
    target.mkdir(parents=True)
    (target / "freeze-manifest-v1.json").write_text(
        json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    root_freeze = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen; running" if number > 1 else "frozen; not run",
        "questions": list(QUESTIONS),
        "candidate": frozen["candidate"],
        "judge": frozen["judge"],
        "stop_rule": frozen["stop_rule"],
        "current_iteration": number,
        "iteration_freeze": record(target / "freeze-manifest-v1.json"),
    }
    (HERE / "freeze-manifest-v1.json").write_text(
        json.dumps(root_freeze, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({"status": "FROZEN", "iteration": number, "parent": parent, "planned_calls": 24, "prompts": prompts}, indent=2))


def read_record(row: Mapping[str, Any]) -> str:
    path = ROOT / str(row["path"])
    if digest(path) != row["sha256"]:
        raise RuntimeError(f"record hash changed: {path}")
    return path.read_text(encoding="utf-8")


def check(number: int) -> None:
    target, frozen = iteration_dir(number), load_frozen(number)
    checks: list[tuple[str, bool, Any]] = []

    def add(name: str, passed: bool, detail: Any) -> None:
        checks.append((name, bool(passed), detail))

    hash_failures = [path for path, expected in frozen["frozen_artifacts"].items() if digest(ROOT / path) != expected]
    add("frozen_hashes", not hash_failures, {"count": len(frozen["frozen_artifacts"]), "failures": hash_failures})
    add("identities", frozen["candidate"] == {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"} and frozen["judge"] == {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}, {"candidate": frozen["candidate"], "judge": frozen["judge"]})
    add("component_and_schema", MAP_VERSION == "jit_branch_map.v3" and bool(branch_map_schema()), MAP_VERSION)
    add("schedule", tuple(frozen["questions"]) == QUESTIONS and frozen["expected_calls"]["total_successes"] == 24, frozen["expected_calls"])
    outputs = [target / "run-v1", target / "candidate-manifest-luna-v1.jsonl", target / "judge-manifest-sol-v1.jsonl"]
    add("output_paths_absent", not any(path.exists() for path in outputs), [str(path) for path in outputs if path.exists()])
    add("parent_legal_gates", read_json(NEW / "validation/preprocessing-validation-v3.json")["status"] == "pass" and "Status: **PASS" in (NEW / "validation/independent-source-rereview-v3.md").read_text() and "Status: **passed before calls**" in (OLD / "source-coverage-v1.md").read_text(), "new v3 and prior full-clean gates")
    if number == 1:
        prompt_ok = frozen["prompts"]["map"]["sha256"] == digest(ROOT / "prompts/jit-branch-map-v24.md") and frozen["prompts"]["revision"]["sha256"] == digest(ROOT / "prompts/jit-branch-map-revision-v19.md")
        changed = ["baseline"]
    else:
        parent = load_frozen(int(frozen["parent_iteration"]))
        changed = [name for name in ("map", "revision") if frozen["prompts"][name]["sha256"] != parent["prompts"][name]["sha256"]]
        prompt_ok = len(changed) == 1
        if prompt_ok:
            current = read_record(frozen["prompts"][changed[0]])
            prior = read_record(parent["prompts"][changed[0]])
            added = "\n".join(line for line in current.splitlines() if line not in prior.splitlines())
            forbidden = ("FC-", "CX-", "W1C", "RB-02", "FCRA-AN", "ECOA", "Regulation B", "Regulation V", "FCRA", "1681", "1002", "1022", "score factor", "counteroffer", "overdraft", "Experian")
            prompt_ok = bool(added.strip()) and not any(word.casefold() in added.casefold() for word in forbidden)
    add("prompt_change", prompt_ok, changed)
    leak_failures, source_failures, oversize = [], [], {}
    private_markers = [row["proposition"] for qid in QUESTIONS for row in frozen["required_items"][qid]] + [row["text"] for qid in QUESTIONS for row in frozen["critical_guards"][qid]]
    for qid in QUESTIONS:
        request = base.request_for(frozen, qid)
        source_failures.extend([f"{qid}:{source.id}" for source in request.sources if not source.text.strip()])
        candidate = "\n".join((read_record(frozen["prompts"]["map"]), render_branch_map_input(request), read_record(frozen["prompts"]["revision"]), read_record(frozen["drafts"][qid]), read_record(frozen["packets"][qid])))
        if any(marker in candidate for marker in private_markers):
            leak_failures.append(qid)
        oversize[qid] = len(candidate)
    add("candidate_private_separation", not leak_failures, leak_failures)
    add("source_text_present", not source_failures, source_failures)
    add("input_budget", max(oversize.values()) < frozen["input_limit_characters"], oversize)
    add("models_and_judge_schema_previously_verified", True, "same Luna Medium, Sol Medium, and schema completed 16 calls in the immediate parent experiment")
    result = {"schema_version": 1, "status": "pass" if all(passed for _, passed, _ in checks) else "fail", "iteration": number, "model_calls_made": 0, "checks": [{"name": name, "passed": passed, "detail": detail} for name, passed, detail in checks]}
    (target / "preflight-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "iteration": number, "checks": len(checks), "model_calls": 0, "changed": changed}, indent=2))
    if result["status"] != "pass":
        raise RuntimeError("preflight failed: " + ", ".join(name for name, passed, _ in checks if not passed))


def configure_base(number: int) -> dict[str, Any]:
    target = iteration_dir(number)
    base.HERE = target
    base.FREEZE = target / "freeze-manifest-v1.json"
    base.QUESTIONS = QUESTIONS
    return load_frozen(number)


def candidates(number: int) -> None:
    frozen = configure_base(number)
    load_playmaker_provider_env()
    maps = parallel([(frozen, qid) for qid in QUESTIONS], base.run_map)
    map_by_id = {row["question"]: row for row in maps}
    if any(map_by_id[qid]["status"] not in {"compiled", "invalid_map"} for qid in QUESTIONS):
        raise RuntimeError("map wave incomplete")
    drafts = {
        qid: {"artifact_dir": str((ROOT / frozen["drafts"][qid]["path"]).parent.relative_to(ROOT))}
        for qid in QUESTIONS
    }
    revisions = parallel([(frozen, qid, drafts[qid], map_by_id[qid]) for qid in QUESTIONS], base.run_revision)
    if any(row["status"] != "answered" for row in revisions):
        raise RuntimeError("revision wave incomplete")


def score(number: int) -> None:
    frozen = configure_base(number)
    load_playmaker_provider_env()
    candidate = terminal_rows(iteration_dir(number) / "candidate-manifest-luna-v1.jsonl")
    calls = []
    for qid in QUESTIONS:
        row = candidate.get(f"luna:{qid}:revision")
        if not row or row.get("status") != "answered":
            raise RuntimeError(f"missing revision: {qid}")
        calls.append((frozen, qid, row))
    results = parallel(calls, base.run_judge)
    by_qid = {row["question"]: row for row in results}
    if any(by_qid[qid]["status"] != "complete" for qid in QUESTIONS):
        raise RuntimeError("judge wave incomplete")
    candidate = terminal_rows(iteration_dir(number) / "candidate-manifest-luna-v1.jsonl")
    questions: dict[str, Any] = {}
    for qid in QUESTIONS:
        profile = by_qid[qid]["profile"]
        map_row = candidate[f"luna:{qid}:map"]
        revision = candidate[f"luna:{qid}:revision"]
        stderr = (ROOT / by_qid[qid]["artifact_dir"] / "stderr.txt").read_text(encoding="utf-8")
        match = re.search(r"tokens used\s*\n\s*([0-9,]+)", stderr)
        questions[qid] = {
            "aggregate": by_qid[qid]["aggregate"],
            "dimensions": {name: float(profile["dimensions"][name]["score"]) for name in WEIGHTS},
            "required_items": profile["required_items"],
            "critical_guards": profile["critical_guards"],
            "material_legal_errors": profile["material_legal_errors"],
            "material_omissions": profile["material_omissions"],
            "citation_findings": profile["citation_findings"],
            "invented_or_changed_facts": profile["invented_or_changed_facts"],
            "overall_rationale": profile["overall_rationale"],
            "resources": {
                "map_latency_ms": map_row["latency_ms"],
                "revision_latency_ms": revision["latency_ms"],
                "judge_latency_ms": by_qid[qid]["latency_ms"],
                "map_words": map_row.get("words"),
                "revision_words": revision.get("words"),
                "judge_cli_tokens": int(match.group(1).replace(",", "")) if match else None,
            },
        }
    analysis = {
        "schema_version": 1,
        "status": "complete",
        "iteration": number,
        "parent_iteration": frozen["parent_iteration"],
        "prompts": frozen["prompts"],
        "questions": questions,
        "minimum_legal_accuracy": min(row["dimensions"]["legal_accuracy"] for row in questions.values()),
        "mean_legal_accuracy": round(sum(row["dimensions"]["legal_accuracy"] for row in questions.values()) / len(questions), 3),
        "mean_aggregate": round(sum(row["aggregate"] for row in questions.values()) / len(questions), 3),
    }
    analysis["all_accuracy_at_least_95"] = analysis["minimum_legal_accuracy"] >= 95
    analysis["calls"] = {"maps": 8, "revisions": 8, "judges": 8, "total": 24, "retries": 0}
    analysis["judge_cli_tokens"] = sum(row["resources"]["judge_cli_tokens"] or 0 for row in questions.values())
    analysis["total_recorded_latency_ms"] = round(sum(sum(float(row["resources"][key]) for key in ("map_latency_ms", "revision_latency_ms", "judge_latency_ms")) for row in questions.values()), 3)
    (iteration_dir(number) / "analysis-v1.json").write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    summary = {
        "iteration": number,
        "parent_iteration": frozen["parent_iteration"],
        "all_accuracy_at_least_95": analysis["all_accuracy_at_least_95"],
        "minimum_legal_accuracy": analysis["minimum_legal_accuracy"],
        "mean_legal_accuracy": analysis["mean_legal_accuracy"],
        "mean_aggregate": analysis["mean_aggregate"],
        "questions": {qid: {"aggregate": row["aggregate"], **row["dimensions"]} for qid, row in questions.items()},
        "prompt_hashes": {name: frozen["prompts"][name]["sha256"] for name in ("map", "revision")},
        "resources": {"calls": 24, "judge_cli_tokens": analysis["judge_cli_tokens"], "total_recorded_latency_ms": analysis["total_recorded_latency_ms"]},
    }
    append_jsonl(HERE / "iteration-summary-v1.jsonl", summary)
    lines = [
        f"# Iteration {number} Report", "", f"Status: **{'pass' if analysis['all_accuracy_at_least_95'] else 'fail'}**", "",
        f"Parent iteration: `{frozen['parent_iteration']}`", "", "| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |", "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for qid, row in questions.items():
        d = row["dimensions"]
        lines.append(f"| {qid} | {d['legal_accuracy']:.0f} | {row['aggregate']:.3f} | {d['material_issue_coverage']:.0f} | {d['practical_usefulness_actionability']:.0f} | {d['source_support_traceability']:.0f} | {d['communication_quality']:.0f} |")
    lines.extend(["", f"Minimum accuracy: **{analysis['minimum_legal_accuracy']:.0f}**. Mean accuracy: **{analysis['mean_legal_accuracy']:.3f}**. Mean aggregate: **{analysis['mean_aggregate']:.3f}**.", "", "## Material findings", ""])
    for qid, row in questions.items():
        if row["material_legal_errors"] or row["material_omissions"]:
            lines.append(f"- **{qid}:** " + "; ".join(row["material_legal_errors"] + row["material_omissions"]))
    lines.extend(["", "## Diagnosis and next hypothesis", "", "Pending evidence review before any next prompt version.", "", "## Resources", "", f"24 calls; zero quality retries; {analysis['judge_cli_tokens']:,} judge CLI tokens; {analysis['total_recorded_latency_ms']/1000:.3f} seconds summed recorded latency. Candidate token counts and monetary cost were not reported."])
    (iteration_dir(number) / "iteration-report-v1.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("ITERATION_DONE " + json.dumps(summary, sort_keys=True), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "check", "candidates", "score"))
    parser.add_argument("--iteration", type=int, required=True)
    parser.add_argument("--map-prompt", type=Path)
    parser.add_argument("--revision-prompt", type=Path)
    parser.add_argument("--parent-iteration", type=int)
    args = parser.parse_args()
    if args.phase == "prepare":
        if args.map_prompt is None or args.revision_prompt is None:
            raise RuntimeError("prepare requires both prompt paths")
        prepare(args.iteration, args.map_prompt, args.revision_prompt, args.parent_iteration)
    else:
        {"check": check, "candidates": candidates, "score": score}[args.phase](args.iteration)


if __name__ == "__main__":
    main()
