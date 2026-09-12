#!/usr/bin/env python3
"""Audit and freshly reassess exact RB-02 prompt configurations."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
TARGET = Path(__file__).resolve().parent
SOURCE = ROOT / "experiments/rb02-derived-neighbor-prompt-loop-v1/v3"
SHARED = ROOT / "experiments/derived-neighbor-prompt-loop-runner-v1.py"
IDENTITY_FIELDS = (
    "question_ids", "questions", "map_sources", "packets", "drafts",
    "required_items", "critical_guards", "reference_answers", "candidate",
    "judge", "component", "input_limit_characters",
)


def load_module():
    spec = importlib.util.spec_from_file_location("rb02_reassessment_shared", SHARED)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load shared experiment runner")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


shared = load_module()


def read(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def append(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(value, sort_keys=True, ensure_ascii=False) + "\n")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def identity(frozen: dict[str, Any]) -> str:
    value = {key: frozen[key] for key in IDENTITY_FIELDS}
    value["prompts"] = {key: frozen["prompts"][key] for key in ("core", "answer_schema", "judge_rubric")}
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    return hashlib.sha256(encoded).hexdigest()


def color(question: dict[str, Any]) -> str:
    incorrect = any(row.get("status") == "incorrect" for row in question.get("required_items", []))
    unsafe = bool(question.get("material_legal_errors") or question.get("breached_guards") or incorrect)
    if unsafe or float(question["legal_accuracy"]) < 90:
        return "Red"
    return "Green" if float(question["legal_accuracy"]) >= 95 else "Yellow"


def audit() -> dict[str, Any]:
    groups: dict[str, dict[str, Any]] = {}
    for analysis_path in sorted((SOURCE / "iterations").glob("*/analysis-v1.json")):
        result = read(analysis_path)
        frozen_path = analysis_path.parent / "freeze-manifest-v1.json"
        frozen = read(frozen_path)
        key = f"{result['prompt_hashes']['map']}:{result['prompt_hashes']['revision']}:{identity(frozen)}"
        group = groups.setdefault(key, {
            "map_sha256": result["prompt_hashes"]["map"],
            "revision_sha256": result["prompt_hashes"]["revision"],
            "identity_sha256": identity(frozen),
            "stored_runs": [],
        })
        questions = {qid: {**row, "color": color(row)} for qid, row in result["questions"].items()}
        group["stored_runs"].append({
            "iteration": result["iteration"],
            "analysis_path": str(analysis_path.relative_to(ROOT)),
            "freeze_path": str(frozen_path.relative_to(ROOT)),
            "questions": questions,
        })
    for group in groups.values():
        rows = [question for run in group["stored_runs"] for question in run["questions"].values()]
        group["known_red"] = any(question["color"] == "Red" for question in rows)
        group["eligible"] = not group["known_red"]
        group["green_results"] = sum(question["color"] == "Green" for question in rows)
        group["minimum_accuracy"] = min(float(question["legal_accuracy"]) for question in rows)
        group["mean_aggregate"] = sum(float(question["aggregate"]) for question in rows) / len(rows)
        group["finding_count"] = sum(
            len(question.get("material_legal_errors", [])) + len(question.get("breached_guards", []))
            + sum(item.get("status") == "incorrect" for item in question.get("required_items", []))
            for question in rows
        )
    ordered = sorted(groups.values(), key=lambda row: (
        not row["eligible"], row["finding_count"], -row["green_results"],
        -row["minimum_accuracy"], -row["mean_aggregate"], row["revision_sha256"],
    ))
    value = {
        "schema_version": 1,
        "status": "complete",
        "color_rule": {
            "green": "accuracy >=95 and no safety failure",
            "yellow": "accuracy 90-94 and no safety failure",
            "red": "accuracy <90 or any material error, guard breach, or incorrect required item",
            "required_item_conservatism": "No outcome-determinative flag exists in the stored schema; any incorrect required item is treated as outcome-determinative. This does not change any RB eligibility result because stored incorrect items coincide with another Red condition.",
        },
        "groups": ordered,
        "selected_candidate": {
            "stored_iteration": 25,
            "map_sha256": "45e3cac983c566fe05db6b741e1e6806613050b0822475702ac39b9a5d436f1f",
            "revision_sha256": "b1f39ead55a5fb30bf46b8c27cb6579531d209f716bcd7427f80bb02e1b1bd0e",
            "basis": "fewest safety findings, four Green stored question results, and highest minimum accuracy",
        },
    }
    write(TARGET / "history-audit-v1.json", value)
    lines = ["# RB-02 Stored-History Audit", "", "Old decisions are unchanged.", "", "| Map hash | Revision hash | Stored iterations | Colors | Known Red | Eligible |", "|---|---|---|---|---|---|"]
    for group in ordered:
        iterations = ", ".join(str(run["iteration"]) for run in group["stored_runs"])
        colors = "; ".join(f"{run['iteration']}:" + "/".join(row["color"][0] for row in run["questions"].values()) for run in group["stored_runs"])
        lines.append(f"| `{group['map_sha256'][:12]}` | `{group['revision_sha256'][:12]}` | {iterations} | {colors} | {'yes' if group['known_red'] else 'no'} | {'yes' if group['eligible'] else 'no'} |")
    lines += ["", "Selected first retest: stored iteration 25. It is G/G/G/G and has no safety finding.", ""]
    (TARGET / "history-audit-v1.md").write_text("\n".join(lines), encoding="utf-8")
    return value


def prepare() -> None:
    audit_value = read(TARGET / "history-audit-v1.json")
    selected = audit_value["selected_candidate"]
    source_freeze_path = SOURCE / "iterations" / f"{selected['stored_iteration']:03d}" / "freeze-manifest-v1.json"
    source_freeze = read(source_freeze_path)
    if identity(source_freeze) != "034cbfac3e119145937017a7e46a5c2eb8635bfceb8848acc14205c58da7fb25":
        raise RuntimeError("frozen identity mismatch")
    freeze = {
        "schema_version": 1,
        "status": "frozen",
        "authorization": "New question-level reassessment authorized 2026-08-23.",
        "source_freeze_path": str(source_freeze_path.relative_to(ROOT)),
        "source_freeze_sha256": digest(source_freeze_path),
        "history_audit_path": str((TARGET / "history-audit-v1.json").relative_to(ROOT)),
        "history_audit_sha256": digest(TARGET / "history-audit-v1.json"),
        "identity_sha256": identity(source_freeze),
        "map_sha256": selected["map_sha256"],
        "revision_sha256": selected["revision_sha256"],
        "candidate": source_freeze["candidate"],
        "judge": source_freeze["judge"],
        "question_ids": source_freeze["question_ids"],
        "stored_runs": [25],
        "stop_rule": {
            "maximum_fresh_iterations": 100,
            "window_size": 3,
            "maximum_stored_runs": 2,
            "minimum_fresh_runs": 1,
            "question_colors": "Green >=95 safe; Yellow 90-94 safe; Red <90 or unsafe",
            "candidate_pass": "no Red, each question Green at least once, all other results Green or Yellow",
            "candidate_reject": "any fresh Red",
        },
        "expected_calls_per_fresh_run": {"map": 4, "revision": 4, "judge": 4, "total": 12},
    }
    write(TARGET / "reassessment-freeze-v1.json", freeze)
    checks = [
        {"name": "history_audit", "passed": freeze["history_audit_sha256"] == digest(TARGET / "history-audit-v1.json")},
        {"name": "source_freeze", "passed": freeze["source_freeze_sha256"] == digest(source_freeze_path)},
        {"name": "identity", "passed": freeze["identity_sha256"] == identity(source_freeze)},
        {"name": "map", "passed": freeze["map_sha256"] == source_freeze["prompts"]["map"]["sha256"]},
        {"name": "revision", "passed": freeze["revision_sha256"] == source_freeze["prompts"]["revision"]["sha256"]},
        {"name": "stored_not_fresh", "passed": freeze["stored_runs"] == [25]},
    ]
    write(TARGET / "preflight-v1.json", {"status": "pass" if all(row["passed"] for row in checks) else "fail", "checks": checks})


def resource_summary(path: Path, complete_statuses: set[str]) -> dict[str, Any]:
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    complete = [row for row in rows if row.get("status") in complete_statuses]
    return {
        "logical_calls": len(complete),
        "latency_ms_sum": sum(float(row.get("latency_ms", 0)) for row in complete),
        "tokens": "unavailable" if not any("tokens" in row for row in complete) else sum(int(row.get("tokens", 0)) for row in complete),
        "cost": "unavailable" if not any("cost" in row for row in complete) else sum(float(row.get("cost", 0)) for row in complete),
    }


def run(number: int) -> None:
    if read(TARGET / "preflight-v1.json")["status"] != "pass":
        raise RuntimeError("reassessment preflight failed")
    freeze = read(TARGET / "reassessment-freeze-v1.json")
    source_path = ROOT / freeze["source_freeze_path"]
    if digest(source_path) != freeze["source_freeze_sha256"]:
        raise RuntimeError("source freeze changed")
    source_freeze = read(source_path)
    if identity(source_freeze) != freeze["identity_sha256"]:
        raise RuntimeError("identity changed")
    target = TARGET / "fresh-runs" / f"{number:03d}"
    if target.exists():
        raise RuntimeError("fresh run already exists")
    write(target / "freeze-manifest-v1.json", {
        **freeze, "fresh_run": number, "source_freeze": freeze["source_freeze_path"],
    })
    loop = shared.Loop(SOURCE)
    loop.run_set(source_freeze, target, tuple(source_freeze["question_ids"]))
    result = loop.analysis(target, tuple(source_freeze["question_ids"]))
    for question in result["questions"].values():
        question["color"] = color(question)
    resources = {
        "candidate": resource_summary(target / "candidate-manifest-luna-v1.jsonl", {"compiled", "invalid_map", "answered"}),
        "judge": resource_summary(target / "judge-manifest-sol-v1.jsonl", {"complete"}),
    }
    result.update({
        "schema_version": 1,
        "fresh_run": number,
        "map_sha256": freeze["map_sha256"],
        "revision_sha256": freeze["revision_sha256"],
        "identity_sha256": freeze["identity_sha256"],
        "resources": resources,
        "candidate_red": any(row["color"] == "Red" for row in result["questions"].values()),
    })
    write(target / "analysis-v1.json", result)
    append(TARGET / "fresh-run-summary-v1.jsonl", result)
    stored = read(SOURCE / "iterations/025/analysis-v1.json")
    window = [{"kind": "stored", "id": 25, "questions": {qid: color(row) for qid, row in stored["questions"].items()}}]
    for path in sorted((TARGET / "fresh-runs").glob("*/analysis-v1.json")):
        row = read(path)
        window.append({"kind": "fresh", "id": row["fresh_run"], "questions": {qid: value["color"] for qid, value in row["questions"].items()}})
    window = window[-3:]
    all_colors = [value for item in window for value in item["questions"].values()]
    questions = source_freeze["question_ids"]
    status = "rejected" if result["candidate_red"] else "continue"
    if len(window) == 3 and "Red" not in all_colors and all(any(item["questions"][qid] == "Green" for item in window) for qid in questions):
        status = "pass"
    state = {"schema_version": 1, "status": status, "candidate": {"map_sha256": freeze["map_sha256"], "revision_sha256": freeze["revision_sha256"]}, "evidence_window": window, "fresh_runs": sum(item["kind"] == "fresh" for item in window)}
    write(TARGET / "reassessment-state-v1.json", state)
    print(json.dumps({"analysis": result, "state": state}, indent=2, ensure_ascii=False))


def heldout() -> None:
    state = read(TARGET / "reassessment-state-v1.json")
    if state["status"] != "pass":
        raise RuntimeError("adaptive reassessment has not passed")
    freeze = read(TARGET / "reassessment-freeze-v1.json")
    source_path = ROOT / freeze["source_freeze_path"]
    if digest(source_path) != freeze["source_freeze_sha256"]:
        raise RuntimeError("source freeze changed")
    source_freeze = read(source_path)
    if identity(source_freeze) != freeze["identity_sha256"]:
        raise RuntimeError("identity changed")
    target = TARGET / "heldout-v1"
    qids = ("RB02-N4", "RB02-N5")
    loop = shared.Loop(SOURCE)
    if target.exists():
        if (target / "analysis-v1.json").exists():
            raise RuntimeError("held-out analysis already exists")
        candidate_rows = shared.base.latest(target / "candidate-manifest-luna-v1.jsonl")
        judge_rows = shared.base.latest(target / "judge-manifest-sol-v1.jsonl")
        if len(candidate_rows) != 4 or len(judge_rows) != 2:
            raise RuntimeError("held-out recovery requires six completed logical calls")
    else:
        write(target / "freeze-manifest-v1.json", {
            **freeze,
            "status": "frozen",
            "question_ids": list(qids),
            "heldout_rule": "run once after adaptive pass; report only; do not adapt",
            "expected_calls": {"map": 2, "revision": 2, "judge": 2, "total": 6},
        })
        loop.run_set(source_freeze, target, qids)
    result = loop.analysis(target, qids)
    for question in result["questions"].values():
        question["color"] = color(question)
    result.update({
        "schema_version": 1,
        "status": "complete",
        "map_sha256": freeze["map_sha256"],
        "revision_sha256": freeze["revision_sha256"],
        "identity_sha256": freeze["identity_sha256"],
        "adaptive_status": "pass_preserved",
        "adaptation_permitted": False,
        "resources": {
            "candidate": resource_summary(target / "candidate-manifest-luna-v1.jsonl", {"compiled", "invalid_map", "answered"}),
            "judge": resource_summary(target / "judge-manifest-sol-v1.jsonl", {"complete"}),
        },
        "claim_boundary": "held-out experimental process transfer; no lawyer review",
    })
    write(target / "analysis-v1.json", result)
    print(json.dumps(result, indent=2, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("audit", "prepare", "run", "heldout"))
    parser.add_argument("--number", type=int)
    args = parser.parse_args()
    if args.command == "audit":
        print(json.dumps(audit(), indent=2, ensure_ascii=False))
    elif args.command == "prepare":
        prepare()
    elif args.command == "run":
        if args.number is None:
            raise RuntimeError("run requires --number")
        run(args.number)
    else:
        heldout()


if __name__ == "__main__":
    main()
