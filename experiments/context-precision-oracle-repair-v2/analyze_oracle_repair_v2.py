"""Validate and analyze the corrected-oracle playbook probe v2."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import statistics
from collections import Counter
from pathlib import Path
from typing import Any

from altbench.judge import DIMENSION_WEIGHTS


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PREFIX = "context-precision-oracle-repair-v2"
LANES = ("luna", "gemini", "deepseek")
ARMS = ("A_rules", "B_rules_playbook")
DIMENSIONS = tuple(DIMENSION_WEIGHTS)


def load_v1_analyzer():
    path = ROOT / "experiments/context-precision-v1/analyze_context_precision_v1.py"
    spec = importlib.util.spec_from_file_location("context_precision_analyzer_for_oracle_repair", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load citation analyzer")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def state(path: Path) -> dict[str, dict[str, Any]]:
    result = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                result[item["cell_key"]] = item
    return result


def mean(values) -> float:
    values = list(values)
    return statistics.fmean(values) if values else 0.0


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v2.json").read_text(encoding="utf-8"))
    citation_analyzer = load_v1_analyzer()
    supplied = "\n\n".join((ROOT / item["path"]).read_text(encoding="utf-8") for item in frozen["doses"]["oracle"])
    rules = (ROOT / "experiments/reg-b-casebook/matched-rule-summary-v2.md").read_text(encoding="utf-8")
    supplied_with_rules = supplied + "\n\n" + rules
    v1 = json.loads((ROOT / "experiments/context-precision-v1/freeze-manifest-v1.json").read_text(encoding="utf-8"))
    full = "\n\n".join((ROOT / item["path"]).read_text(encoding="utf-8") for item in v1["doses"]["inflated"]) + "\n\n" + rules

    errors = []
    rows = []
    citations = []
    resources = []
    required_status = {arm: Counter() for arm in ARMS}
    required_by_question = {question: {arm: Counter() for arm in ARMS} for question in frozen["questions"]}

    for lane in LANES:
        candidates = state(HERE / f"candidate-manifest-{lane}-v2.jsonl")
        judgments = state(HERE / f"judge-manifest-{lane}-v2.jsonl")
        for question in frozen["questions"]:
            answers = {}
            for arm in ARMS:
                key = f"{PREFIX}:{lane}:oracle:{question}:{arm}"
                record = candidates.get(key)
                if not record or record.get("status") != "answered":
                    errors.append(f"Missing answered candidate: {key}")
                    continue
                answer = (ROOT / record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
                if digest_text(answer) != record["answer_sha256"]:
                    errors.append(f"Candidate hash mismatch: {key}")
                answers[arm] = answer
                classified = citation_analyzer.classify_citations(answer, supplied_with_rules, full)
                citations.append({"lane": lane, "question": question, "arm": arm, "counts": dict(Counter(item["status"] for item in classified)), "citations": classified})
                metrics = record.get("metrics", {})
                resources.append({"lane": lane, "question": question, "arm": arm, "input_tokens": metrics.get("input_tokens"), "output_tokens": metrics.get("output_tokens"), "cost": metrics.get("cost"), "latency_ms": record.get("latency_ms"), "words": record.get("answer_words")})

            judge_key = f"{PREFIX}:{lane}:oracle:{question}:judge"
            judge = judgments.get(judge_key)
            if not judge or judge.get("status") != "complete":
                errors.append(f"Missing complete judgment: {judge_key}")
                continue
            for arm in ARMS:
                if arm in answers and judge["answer_sha256"].get(arm) != digest_text(answers[arm]):
                    errors.append(f"Judgment answer hash mismatch: {judge_key}:{arm}")
                for issue in judge["profiles"][arm]["required_issues"]:
                    required_status[arm][issue["status"]] += 1
                    required_by_question[question][arm][issue["status"]] += 1
            scores = {
                arm: {"aggregate": judge["profiles"][arm]["aggregate"], **{dimension: judge["profiles"][arm]["dimensions"][dimension]["score"] for dimension in DIMENSIONS}}
                for arm in ARMS
            }
            delta = {metric: scores[ARMS[1]][metric] - scores[ARMS[0]][metric] for metric in scores[ARMS[0]]}
            rows.append({"lane": lane, "question": question, "delta": delta, "profiles": judge["profiles"], "preference": judge["preference"], "comparison": judge["comparison"]})

    deltas = [row["delta"]["aggregate"] for row in rows]
    sd = statistics.stdev(deltas) if len(deltas) > 1 else 0.0
    dz = mean(deltas) / sd if sd else None
    summary = {
        "cells": len(rows),
        "delta": {metric: mean(row["delta"][metric] for row in rows) for metric in ("aggregate", *DIMENSIONS)},
        "signs": dict(Counter("positive" if value > 0 else "negative" if value < 0 else "tie" for value in deltas)),
        "preferences": dict(Counter(row["preference"] for row in rows)),
        "within_judge_delta_sd": sd,
        "standardized_effect_dz": dz,
        "below_mde_is_null": dz is None or abs(dz) < frozen["minimum_detectable_effect_within_judge_sd"],
        "coverage_gate_pass": mean(row["delta"]["material_issue_coverage"] for row in rows) >= frozen["gates"]["coverage_points"],
        "by_lane": {lane: mean(row["delta"]["aggregate"] for row in rows if row["lane"] == lane) for lane in LANES},
        "by_question": {question: mean(row["delta"]["aggregate"] for row in rows if row["question"] == question) for question in frozen["questions"]},
    }
    citation_summary = {}
    for arm in ARMS:
        counts = Counter()
        for row in citations:
            if row["arm"] == arm:
                counts.update(row["counts"])
        total = sum(counts.values())
        citation_summary[arm] = {"counts": dict(counts), "total": total, "rates": {status: counts[status] / total if total else 0.0 for status in ("resolves", "unresolvable", "outside_supplied")}}
    result = {
        "version": PREFIX,
        "validation_errors": errors,
        "sol": summary,
        "required_issue_status": {arm: dict(counts) for arm, counts in required_status.items()},
        "required_issue_by_question": {question: {arm: dict(counts) for arm, counts in arms.items()} for question, arms in required_by_question.items()},
        "citation_summary": citation_summary,
        "citation_rows": citations,
        "resources": resources,
        "rows": rows,
    }
    (HERE / "analysis-v2.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS" if not errors else "FAIL", "errors": errors, "cells": len(rows), "sol": summary}, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

