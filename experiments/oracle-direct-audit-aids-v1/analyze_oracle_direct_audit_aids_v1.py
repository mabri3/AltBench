"""Validate and analyze the corrected-oracle direct-audit aid screen."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import statistics
from collections import Counter
from itertools import combinations
from pathlib import Path
from typing import Any

from altbench.judge import DIMENSION_WEIGHTS


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PREFIX = "oracle-direct-audit-aids-v1"
LANES = ("luna", "gemini", "deepseek")
ARMS = ("S0", "R", "C", "P", "ALL")
DIMENSIONS = tuple(DIMENSION_WEIGHTS)
METRICS = ("aggregate", *DIMENSIONS)
PRIMARY = {"R-S0": ("R", "S0"), "C-S0": ("C", "S0"), "P-S0": ("P", "S0"), "ALL-S0": ("ALL", "S0"), "ALL-R": ("ALL", "R")}


def load_citation_analyzer():
    path = ROOT / "experiments/context-precision-v1/analyze_context_precision_v1.py"
    spec = importlib.util.spec_from_file_location("direct_audit_citations", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load citation analyzer")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def records(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def state(path: Path) -> dict[str, dict[str, Any]]:
    result = {}
    for item in records(path):
        result[item["cell_key"]] = item
    return result


def hash_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def mean(values) -> float:
    values = list(values)
    return statistics.fmean(values) if values else 0.0


def effect(values: list[float], mde: float) -> dict[str, Any]:
    average = mean(values)
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    dz = average / sd if sd else None
    half = 2.1447866879169273 * sd / math.sqrt(len(values)) if len(values) > 1 else 0.0
    return {
        "n": len(values),
        "mean": average,
        "sd": sd,
        "standardized_effect_dz": dz,
        "exploratory_95pct_ci": [average - half, average + half],
        "signs": dict(Counter("positive" if value > 0 else "negative" if value < 0 else "tie" for value in values)),
        "below_mde": dz is None or abs(dz) < mde,
    }


def resource_summary(rows: list[dict[str, Any]], conditions: tuple[str, ...]) -> dict[str, Any]:
    summary = {}
    for condition in conditions:
        selected = [row for row in rows if row["condition"] == condition]
        summary[condition] = {}
        for field in ("words", "input_tokens", "output_tokens", "cost", "latency_ms"):
            values = [row[field] for row in selected if isinstance(row.get(field), (int, float))]
            summary[condition][field] = {"reported": len(values), "mean": mean(values), "total": sum(values)}
    return summary


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    citations = load_citation_analyzer()
    errors: list[str] = []
    cells = []
    resources = []
    d0_repairs = []
    required = {arm: Counter() for arm in ARMS}
    repaired = {arm: Counter() for arm in ARMS}
    preferences = Counter()
    rank_positions = {arm: Counter() for arm in ARMS}
    citation_rows = []
    oracle = "\n\n".join((ROOT / item["path"]).read_text(encoding="utf-8") for item in frozen["oracle"])
    full_aids = "\n\n".join((ROOT / item["path"]).read_text(encoding="utf-8") for item in frozen["aids"].values())

    failures = Counter()
    retries = Counter()
    for lane in LANES:
        candidate_path = HERE / f"candidate-manifest-{lane}-v1.jsonl"
        judge_path = HERE / f"judge-manifest-{lane}-v1.jsonl"
        candidate_records = records(candidate_path)
        candidate_state = state(candidate_path)
        judge_records = records(judge_path)
        judge_state = state(judge_path)
        failures.update(item.get("status") for item in candidate_records + judge_records if item.get("status") in {"provider_error", "no_answer", "judge_error"})
        retries[lane] = sum(1 for item in candidate_records if item.get("attempt", 1) > 1 and item.get("status") != "started")
        for question in frozen["questions"]:
            d0_key = f"{PREFIX}:{lane}:{question}:D0"
            d0_record = candidate_state.get(d0_key)
            if not d0_record or d0_record.get("status") != "answered":
                errors.append(f"Missing D0: {d0_key}")
                continue
            d0 = (ROOT / d0_record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
            if hash_text(d0) != d0_record.get("answer_sha256"):
                errors.append(f"D0 hash mismatch: {d0_key}")
            d0_metrics = d0_record.get("metrics", {})
            resources.append({"lane": lane, "question": question, "condition": "D0", "words": d0_record.get("answer_words"), "input_tokens": d0_metrics.get("input_tokens"), "output_tokens": d0_metrics.get("output_tokens"), "cost": d0_metrics.get("cost"), "latency_ms": d0_record.get("latency_ms")})

            answers = {}
            for arm in ARMS:
                key = f"{PREFIX}:{lane}:{question}:{arm}"
                record = candidate_state.get(key)
                if not record or record.get("status") != "answered":
                    errors.append(f"Missing audit answer: {key}")
                    continue
                answer = (ROOT / record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
                if hash_text(answer) != record.get("answer_sha256"):
                    errors.append(f"Audit hash mismatch: {key}")
                if record.get("draft_sha256") != hash_text(d0):
                    errors.append(f"Wrong D0 handoff: {key}")
                expected_aids = frozen["packets"][arm]
                expected_hashes = [hash_text((ROOT / frozen["aids"][aid]["path"]).read_text(encoding="utf-8").rstrip("\n")) for aid in expected_aids]
                if record.get("aid_sha256") != expected_hashes:
                    errors.append(f"Wrong aid packet: {key}")
                answers[arm] = answer
                metrics = record.get("metrics", {})
                resources.append({"lane": lane, "question": question, "condition": arm, "words": record.get("answer_words"), "input_tokens": metrics.get("input_tokens"), "output_tokens": metrics.get("output_tokens"), "cost": metrics.get("cost"), "latency_ms": record.get("latency_ms")})
                available = oracle + "\n\n" + "\n\n".join((ROOT / frozen["aids"][aid]["path"]).read_text(encoding="utf-8") for aid in expected_aids)
                classified = citations.classify_citations(answer, available, oracle + "\n\n" + full_aids)
                citation_rows.append({"lane": lane, "question": question, "arm": arm, "counts": dict(Counter(item["status"] for item in classified)), "citations": classified})
                d0_repairs.append({"lane": lane, "question": question, "arm": arm, "d0_sha256": hash_text(d0), "answer_sha256": hash_text(answer), "d0_words": len(d0.split()), "answer_words": len(answer.split()), "word_delta": len(answer.split()) - len(d0.split())})

            judge_key = f"{PREFIX}:{lane}:{question}:judge"
            judgment = judge_state.get(judge_key)
            if not judgment or judgment.get("status") != "complete":
                errors.append(f"Missing judgment: {judge_key}")
                continue
            if set(judgment.get("profiles", {})) != set(ARMS):
                errors.append(f"Wrong judgment arms: {judge_key}")
                continue
            profiles = judgment["profiles"]
            scores = {}
            for arm in ARMS:
                if arm not in answers:
                    continue
                if judgment["answer_sha256"].get(arm) != hash_text(answers[arm]):
                    errors.append(f"Judgment answer hash mismatch: {judge_key}:{arm}")
                issues = profiles[arm]["required_issues"]
                if len(issues) != len(frozen["checklists"][question]):
                    errors.append(f"Issue count mismatch: {judge_key}:{arm}")
                for issue in issues:
                    required[arm][issue["status"]] += 1
                    if issue["index"] in frozen["checklist_repairs"].get(question, []):
                        repaired[arm][issue["status"]] += 1
                scores[arm] = {"aggregate": profiles[arm]["aggregate"], **{dimension: profiles[arm]["dimensions"][dimension]["score"] for dimension in DIMENSIONS}}
            preferences[judgment["preference"]] += 1
            for position, arm in enumerate(judgment["ranking"], 1):
                rank_positions[arm][str(position)] += 1
            cells.append({"lane": lane, "question": question, "scores": scores, "profiles": profiles, "preference": judgment["preference"], "ranking": judgment["ranking"], "comparison": judgment["comparison"]})

    mde = frozen["minimum_detectable_effect_within_judge_sd"]
    arm_means = {arm: {metric: mean(cell["scores"][arm][metric] for cell in cells) for metric in METRICS} for arm in ARMS}
    all_pairs = {}
    for left, right in combinations(ARMS, 2):
        name = f"{left}-{right}"
        all_pairs[name] = {metric: effect([cell["scores"][left][metric] - cell["scores"][right][metric] for cell in cells], mde) for metric in METRICS}
    primary = {name: {metric: effect([cell["scores"][positive][metric] - cell["scores"][negative][metric] for cell in cells], mde) for metric in METRICS} for name, (positive, negative) in PRIMARY.items()}
    gates = {}
    for arm in ("R", "C", "P", "ALL"):
        contrast = primary[f"{arm}-S0"]
        gates[arm] = {
            "aggregate_points_pass": contrast["aggregate"]["mean"] >= frozen["gates"]["aggregate_points"],
            "coverage_points_pass": contrast["material_issue_coverage"]["mean"] >= frozen["gates"]["coverage_points"],
            "accuracy_nonnegative_pass": contrast["legal_accuracy"]["mean"] >= 0,
            "effect_size_pass": contrast["aggregate"]["standardized_effect_dz"] is not None and abs(contrast["aggregate"]["standardized_effect_dz"]) >= frozen["gates"]["standardized_effect_dz"],
            "positive_cells_pass": contrast["aggregate"]["signs"].get("positive", 0) >= frozen["gates"]["positive_cells"],
            "manual_error_gate_pending": True,
        }

    by_lane = {lane: {arm: mean(cell["scores"][arm]["aggregate"] for cell in cells if cell["lane"] == lane) for arm in ARMS} for lane in LANES}
    by_question = {question: {arm: mean(cell["scores"][arm]["aggregate"] for cell in cells if cell["question"] == question) for arm in ARMS} for question in frozen["questions"]}
    citation_summary = {}
    for arm in ARMS:
        counts = Counter()
        for row in citation_rows:
            if row["arm"] == arm:
                counts.update(row["counts"])
        citation_summary[arm] = dict(counts)

    result = {
        "version": PREFIX,
        "validation_errors": errors,
        "cell_count": len(cells),
        "d0_count": sum(1 for row in resources if row["condition"] == "D0"),
        "audit_count": sum(1 for row in resources if row["condition"] in ARMS),
        "judgment_count": len(cells),
        "arm_means": arm_means,
        "all_ten_pairwise_contrasts": all_pairs,
        "primary_contrasts": primary,
        "advancement_gates_before_manual_error_review": gates,
        "preferences": dict(preferences),
        "ranking_positions": {arm: dict(counts) for arm, counts in rank_positions.items()},
        "by_lane": by_lane,
        "by_question": by_question,
        "required_issue_status": {arm: dict(counts) for arm, counts in required.items()},
        "repaired_check_status": {arm: dict(counts) for arm, counts in repaired.items()},
        "citation_summary": citation_summary,
        "citation_rows": citation_rows,
        "d0_repair_descriptives": d0_repairs,
        "resource_summary": resource_summary(resources, ("D0", *ARMS)),
        "resources": resources,
        "failures": dict(failures),
        "retries": dict(retries),
        "cells": cells,
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS" if not errors else "FAIL", "errors": errors, "cells": len(cells), "d0": result["d0_count"], "audits": result["audit_count"], "arm_means": arm_means, "primary": primary, "gates": gates}, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
