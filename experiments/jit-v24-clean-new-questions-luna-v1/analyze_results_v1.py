#!/usr/bin/env python3
"""Analyze the frozen JIT transfer outputs without making model calls."""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
from statistics import mean
from typing import Any


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
QUESTIONS = ("FC-18", "FC-13", "FC-17", "CX-17")
DIMENSIONS = ("legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality")


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def rows(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def latest(path: Path) -> dict[str, dict[str, Any]]:
    state = {}
    for row in rows(path):
        state[row["cell_key"]] = row
    return state


def token_metrics(value: Any) -> dict[str, float]:
    found: dict[str, float] = {}
    if isinstance(value, dict):
        for key, child in value.items():
            normalized = key.casefold()
            if isinstance(child, (int, float)) and "token" in normalized:
                found[key] = float(child)
            found.update(token_metrics(child))
    elif isinstance(value, list):
        for child in value:
            found.update(token_metrics(child))
    return found


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if frozen["status"] != "frozen":
        raise SystemExit("experiment is not frozen")
    for path, expected in frozen["frozen_artifacts"].items():
        if digest(REPO / path) != expected:
            raise SystemExit(f"frozen artifact changed: {path}")
    candidate_path = HERE / "candidate-manifest-luna-v1.jsonl"
    judge_path = HERE / "judge-manifest-sol-v1.jsonl"
    candidate_latest, judge_latest = latest(candidate_path), latest(judge_path)
    question_packets = json.loads((HERE / "candidate/question-packet-manifest-v1.json").read_text(encoding="utf-8"))["questions"]

    questions: dict[str, Any] = {}
    candidate_reported_tokens: dict[str, dict[str, float]] = {}
    judge_tokens: dict[str, int | None] = {}
    for qid in QUESTIONS:
        draft = candidate_latest.get(f"luna:{qid}:draft")
        branch_map = candidate_latest.get(f"luna:{qid}:map")
        revision = candidate_latest.get(f"luna:{qid}:revision")
        judgment = judge_latest.get(f"sol:{qid}:judge")
        if not draft or draft.get("status") != "answered":
            raise SystemExit(f"draft missing: {qid}")
        if not branch_map or branch_map.get("status") not in {"compiled", "invalid_map"}:
            raise SystemExit(f"map missing: {qid}")
        if not revision or revision.get("status") != "answered":
            raise SystemExit(f"revision missing: {qid}")
        if not judgment or judgment.get("status") != "complete":
            raise SystemExit(f"judgment missing: {qid}")
        profile = judgment["profile"]
        stderr = (REPO / judgment["artifact_dir"] / "stderr.txt").read_text(encoding="utf-8")
        match = re.search(r"tokens used\s*\n\s*([0-9,]+)", stderr)
        judge_tokens[qid] = int(match.group(1).replace(",", "")) if match else None
        candidate_reported_tokens[qid] = {}
        for stage, row in (("draft", draft), ("map", branch_map), ("revision", revision)):
            for key, value in token_metrics(row.get("metrics", {})).items():
                candidate_reported_tokens[qid][f"{stage}.{key}"] = value
        questions[qid] = {
            "aggregate": float(judgment["aggregate"]),
            "dimensions": {name: float(profile["dimensions"][name]["score"]) for name in DIMENSIONS},
            "required_items": profile["required_items"],
            "critical_guards": profile["critical_guards"],
            "material_legal_errors": profile["material_legal_errors"],
            "material_omissions": profile["material_omissions"],
            "citation_findings": profile["citation_findings"],
            "invented_or_changed_facts": profile["invented_or_changed_facts"],
            "overall_rationale": profile["overall_rationale"],
            "artifact_counts": {
                "source_packet_words": question_packets[qid]["words"],
                "source_packet_characters": question_packets[qid]["characters"],
                "draft_words": draft["words"],
                "draft_characters": draft["characters"],
                "map_words": branch_map.get("words", 0),
                "map_characters": branch_map.get("characters", 0),
                "revision_words": revision["words"],
                "revision_characters": revision["characters"],
            },
            "resources": {
                "candidate_latency_ms": round(sum(float(row["latency_ms"]) for row in (draft, branch_map, revision)), 3),
                "judge_latency_ms": float(judgment["latency_ms"]),
                "candidate_reported_tokens": candidate_reported_tokens[qid] or None,
                "judge_cli_total_tokens": judge_tokens[qid],
                "monetary_cost": "not reported",
            },
            "first_observed_failure_stage": "pending manual review",
        }

    candidate_rows, judge_rows = rows(candidate_path), rows(judge_path)
    candidate_terminal = [row for row in candidate_rows if row["status"] in {"answered", "compiled", "invalid_map", "technical_exhausted"}]
    judge_terminal = [row for row in judge_rows if row["status"] in {"complete", "malformed_usable", "technical_exhausted"}]
    status_counts = Counter(row["status"] for row in candidate_rows + judge_rows)
    analysis = {
        "schema_version": 1,
        "status": "complete_pending_manual_review",
        "experiment_id": HERE.name,
        "questions": questions,
        "aggregate": {
            "mean_weighted_score": round(mean(row["aggregate"] for row in questions.values()), 3),
            "mean_dimensions": {name: round(mean(row["dimensions"][name] for row in questions.values()), 3) for name in DIMENSIONS},
            "required_item_states": dict(Counter(item["status"] for row in questions.values() for item in row["required_items"])),
            "critical_guard_states": dict(Counter(item["status"] for row in questions.values() for item in row["critical_guards"])),
        },
        "resources": {
            "successful_logical_calls": len(candidate_terminal) + len(judge_terminal),
            "candidate_successes": len(candidate_terminal),
            "judge_successes": len(judge_terminal),
            "attempt_counts": {"candidate": sum(1 for row in candidate_rows if row["status"] == "started"), "judge": sum(1 for row in judge_rows if row["status"] == "started")},
            "retries": sum(1 for row in candidate_rows + judge_rows if row.get("attempt", 1) > 1 and row["status"] == "started"),
            "status_counts": dict(status_counts),
            "candidate_reported_tokens": candidate_reported_tokens,
            "judge_cli_total_tokens": judge_tokens,
            "judge_cli_total_tokens_sum": sum(value for value in judge_tokens.values() if value is not None),
            "total_recorded_latency_ms": round(sum(float(row["resources"]["candidate_latency_ms"]) + float(row["resources"]["judge_latency_ms"]) for row in questions.values()), 3),
            "monetary_cost": "not reported",
        },
        "limits": [
            "One sample per question; no repeatability estimate.",
            "No concurrent comparator; historical scores are context only.",
            "Candidate token usage may be unavailable when the provider does not report it.",
            "The FCRA compilation is revised through September 2018.",
        ],
    }
    if analysis["resources"]["successful_logical_calls"] != 16:
        raise SystemExit("successful call count does not equal 16")
    (HERE / "analysis-v1.json").write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": analysis["status"], "mean": analysis["aggregate"]["mean_weighted_score"], "calls": analysis["resources"]["successful_logical_calls"]}, indent=2))


if __name__ == "__main__":
    main()
