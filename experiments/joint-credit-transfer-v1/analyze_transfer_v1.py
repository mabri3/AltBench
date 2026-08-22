"""Validate and summarize the roles-and-permissions transfer experiment."""

from __future__ import annotations

import importlib.util
import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
TRANSFER_DIR = ROOT / "experiments" / "joint-credit-transfer-v1"
BASE_ANALYZER_PATH = ROOT / "experiments" / "joint-credit-packet" / "analyze_joint_credit_v1.py"
FREEZE_PATH = TRANSFER_DIR / "freeze-manifest-v1.json"
ANALYSIS_PATH = TRANSFER_DIR / "transfer-analysis-v1.json"
RESULTS_PATH = TRANSFER_DIR / "transfer-results-v1.md"
PREFIX = "joint-credit-transfer-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("A", "B", "C", "D")
CONTRASTS = (
    ("B-A", "B", "A"), ("C-A", "C", "A"), ("D-B", "D", "B"),
    ("D-C", "D", "C"), ("D-A", "D", "A"),
)
DIMENSIONS = (
    "legal_accuracy", "material_issue_coverage",
    "practical_usefulness_actionability", "source_support_traceability",
    "communication_quality",
)
METRICS = ("aggregate",) + DIMENSIONS


def load_base() -> Any:
    spec = importlib.util.spec_from_file_location("joint_credit_analyzer_base", BASE_ANALYZER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load the reviewed joint-credit analyzer")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.PREFIX = PREFIX
    return module


BASE = load_base()


def mean(values: Iterable[float | None]) -> float | None:
    data = [
        float(value) for value in values
        if isinstance(value, (int, float)) and not isinstance(value, bool)
        and math.isfinite(float(value))
    ]
    return round(statistics.mean(data), 3) if data else None


def terminal_manifest(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    if not path.exists():
        return state
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            state[record["cell_key"]] = record
    return state


def candidate_key(lane: str, matter: str, repetition: int, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r{repetition}:{condition}"


def judge_key(lane: str, matter: str, repetition: int, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r{repetition}:judge:{contrast}"


def profile_metric(profile: Mapping[str, Any], metric: str) -> float:
    if metric == "aggregate":
        return float(profile["aggregate"])
    return float(profile["dimensions"][metric]["score"])


def fmt(value: Any) -> str:
    return f"{float(value):.3f}" if isinstance(value, (int, float)) and not isinstance(value, bool) else "n/a"


def metric_means(rows: list[Mapping[str, Any]], field: str = "delta") -> dict[str, float | None]:
    return {metric: mean(row[field][metric] for row in rows) for metric in METRICS}


def contrast_table(title: str, summary: Mapping[str, Any]) -> list[str]:
    lines = [
        f"### {title}", "",
        "| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for contrast, _, _ in CONTRASTS:
        row = summary.get(contrast, {})
        lines.append("| " + " | ".join((contrast, *(fmt(row.get(metric)) for metric in METRICS))) + " |")
    lines.append("")
    return lines


def main() -> None:
    frozen = json.loads(FREEZE_PATH.read_text(encoding="utf-8"))
    candidate_states = {
        lane: terminal_manifest(TRANSFER_DIR / f"transfer-manifest-{lane}-v1.jsonl")
        for lane in LANES
    }
    judge_states = {
        lane: terminal_manifest(TRANSFER_DIR / f"transfer-judge-manifest-{lane}-v1.jsonl")
        for lane in LANES
    }
    errors: list[dict[str, str]] = []
    candidate_statuses: Counter[str] = Counter()
    judge_statuses: Counter[str] = Counter()
    candidate_records: list[dict[str, Any]] = []
    pairs: list[dict[str, Any]] = []

    for lane in LANES:
        for block in frozen["schedule"]["candidate_blocks"]:
            matter = block["matter_id"]
            repetition = int(block["repetition"])
            for condition in CONDITIONS:
                key = candidate_key(lane, matter, repetition, condition)
                record = candidate_states[lane].get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing candidate"})
                    continue
                candidate_statuses[str(record.get("status"))] += 1
                candidate_records.append(record)
                if condition in {"C", "D"} and record.get("status") == "answered":
                    draft_condition = "A" if condition == "C" else "B"
                    draft = candidate_states[lane].get(candidate_key(lane, matter, repetition, draft_condition))
                    if not draft or record.get("draft_sha256") != draft.get("answer_sha256"):
                        errors.append({"cell_key": key, "error": "revision draft hash mismatch"})
            for contrast, numerator, denominator in CONTRASTS:
                key = judge_key(lane, matter, repetition, contrast)
                record = judge_states[lane].get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing judge"})
                    continue
                judge_statuses[str(record.get("status"))] += 1
                if record.get("status") != "complete":
                    errors.append({"cell_key": key, "error": f"judge status {record.get('status')}"})
                    continue
                profiles = record.get("profiles", {})
                if numerator not in profiles or denominator not in profiles:
                    errors.append({"cell_key": key, "error": "paired profiles incomplete"})
                    continue
                delta = {
                    metric: round(profile_metric(profiles[numerator], metric) - profile_metric(profiles[denominator], metric), 3)
                    for metric in METRICS
                }
                pairs.append({
                    "lane": lane, "matter_id": matter, "repetition": repetition,
                    "contrast": contrast, "numerator": numerator,
                    "denominator": denominator, "delta": delta,
                    "numerator_profile": profiles[numerator],
                    "denominator_profile": profiles[denominator],
                    "comparison": record.get("comparison", ""),
                    "artifact_dir": record.get("artifact_dir"),
                })

    by_model: dict[str, dict[str, dict[str, float | None]]] = {}
    for lane in LANES:
        by_model[lane] = {}
        for contrast, _, _ in CONTRASTS:
            by_model[lane][contrast] = metric_means([
                row for row in pairs if row["lane"] == lane and row["contrast"] == contrast
            ])
    combined = {
        contrast: metric_means([row for row in pairs if row["contrast"] == contrast])
        for contrast, _, _ in CONTRASTS
    }
    by_matter: dict[str, dict[str, dict[str, dict[str, float | None]]]] = {}
    for lane in (*LANES, "combined"):
        by_matter[lane] = {}
        for matter in frozen["matters"]:
            by_matter[lane][matter] = {}
            for contrast, _, _ in CONTRASTS:
                selected = [
                    row for row in pairs
                    if row["matter_id"] == matter and row["contrast"] == contrast
                    and (lane == "combined" or row["lane"] == lane)
                ]
                by_matter[lane][matter][contrast] = metric_means(selected)

    teaching_by_model: dict[str, dict[str, float | None]] = {}
    for lane in (*LANES, "combined"):
        source = combined if lane == "combined" else by_model[lane]
        teaching_by_model[lane] = {
            metric: mean((source["B-A"][metric], source["D-C"][metric]))
            for metric in METRICS
        }
    teaching_by_matter: dict[str, dict[str, dict[str, float | None]]] = {}
    for lane in (*LANES, "combined"):
        teaching_by_matter[lane] = {}
        for matter in frozen["matters"]:
            source = by_matter[lane][matter]
            teaching_by_matter[lane][matter] = {
                metric: mean((source["B-A"][metric], source["D-C"][metric]))
                for metric in METRICS
            }

    positive_matters = {
        lane: sum((teaching_by_matter[lane][matter]["aggregate"] or 0) > 0 for matter in frozen["matters"])
        for lane in LANES
    }
    model_matter_gate = sum(count >= 3 for count in positive_matters.values()) >= 2
    teaching = teaching_by_model["combined"]
    automated_screen = {
        "teaching_main_effect_aggregate_positive": bool((teaching["aggregate"] or 0) > 0),
        "teaching_main_effect_accuracy_nonnegative": bool((teaching["legal_accuracy"] or 0) >= 0),
        "teaching_main_effect_coverage_at_least_3": bool((teaching["material_issue_coverage"] or 0) >= 3),
        "positive_on_3_of_4_matters_for_2_of_3_models": model_matter_gate,
    }

    condition_profiles: dict[str, dict[str, dict[str, float | None]]] = {}
    source_contrast = {"A": ("B-A", "denominator_profile"), "B": ("B-A", "numerator_profile"), "C": ("D-C", "denominator_profile"), "D": ("D-C", "numerator_profile")}
    for lane in (*LANES, "combined"):
        condition_profiles[lane] = {}
        for condition, (contrast, field) in source_contrast.items():
            selected = [row for row in pairs if row["contrast"] == contrast and (lane == "combined" or row["lane"] == lane)]
            condition_profiles[lane][condition] = {
                metric: mean(profile_metric(row[field], metric) for row in selected)
                for metric in METRICS
            }

    resource_cells: list[dict[str, Any]] = []
    for record in candidate_records:
        if record.get("status") != "answered":
            continue
        condition = str(record["condition"])
        resource_cells.append({
            "lane": record["lane"], "matter_id": record["matter_id"],
            "repetition": record["repetition"], "condition": condition,
            **BASE.resource_row(condition, record, candidate_states[str(record["lane"])]),
        })
    resources: dict[str, dict[str, dict[str, float | None]]] = {}
    for lane in LANES:
        resources[lane] = {}
        for condition in CONDITIONS:
            selected = [row for row in resource_cells if row["lane"] == lane and row["condition"] == condition]
            resources[lane][condition] = {
                name: mean(row[name] for row in selected)
                for name in ("calls", "tokens", "input_tokens", "output_tokens", "latency_ms", "cost_usd", "answer_words")
            }

    output = {
        "version": PREFIX,
        "candidate_terminal_records": len(candidate_records),
        "paired_judgments": len(pairs),
        "candidate_statuses": dict(candidate_statuses),
        "judge_statuses": dict(judge_statuses),
        "validation_errors": errors,
        "summary": {
            "by_model": by_model, "combined_equal_model": combined,
            "by_matter": by_matter, "condition_profiles": condition_profiles,
            "teaching_main_effect_by_model": teaching_by_model,
            "teaching_main_effect_by_matter": teaching_by_matter,
            "positive_matter_counts_by_model": positive_matters,
        },
        "automated_transfer_screen": automated_screen,
        "automated_transfer_screen_pass": all(automated_screen.values()),
        "manual_screen_status": "pending manual review",
        "resources": resources,
        "pairs": pairs,
        "resource_cells": resource_cells,
    }
    ANALYSIS_PATH.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Roles-and-Permissions Transfer Experiment, Version 1", "",
        "Status: automated run complete; manual legal review pending", "",
        "## Completion", "",
        f"- Candidate terminal records: `{len(candidate_records)}/96`.",
        f"- Paired Sol judgments: `{len(pairs)}/120`.",
        f"- Candidate statuses: `{json.dumps(dict(candidate_statuses), sort_keys=True)}`.",
        f"- Judge statuses: `{json.dumps(dict(judge_statuses), sort_keys=True)}`.",
        f"- Validation errors: `{len(errors)}`.", "",
        "All deltas are numerator minus denominator from the same fresh blinded pair.", "",
    ]
    for lane, title in (("luna", "Luna"), ("gemini", "Gemini"), ("deepseek", "DeepSeek")):
        lines.extend(contrast_table(title, by_model[lane]))
    lines.extend(contrast_table("Combined equal-model result", combined))
    lines.extend((
        "## Average condition scores", "",
        "| Scope | A | B | C | D |", "|---|---:|---:|---:|---:|",
    ))
    for lane, title in (("luna", "Luna"), ("gemini", "Gemini"), ("deepseek", "DeepSeek"), ("combined", "Combined")):
        row = condition_profiles[lane]
        lines.append(f"| {title} | {fmt(row['A']['aggregate'])} | {fmt(row['B']['aggregate'])} | {fmt(row['C']['aggregate'])} | {fmt(row['D']['aggregate'])} |")
    lines.extend((
        "", "## Teaching-packet main effect", "",
        "The teaching effect is the equal-cell mean of `B-A` and `D-C`.", "",
        "| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ))
    for lane, title in (("luna", "Luna"), ("gemini", "Gemini"), ("deepseek", "DeepSeek"), ("combined", "Combined")):
        row = teaching_by_model[lane]
        lines.append("| " + " | ".join((title, *(fmt(row[metric]) for metric in METRICS))) + " |")
    lines.extend(("", "## Automated transfer screen", ""))
    for name, passed in automated_screen.items():
        lines.append(f"- `{'PASS' if passed else 'FAIL'}` — {name}.")
    lines.extend((
        "", "The critical-check, repeated-error, casebook-copying, and proportional-cost gates require manual review.", "",
        "## Mean candidate resources per answer path", "",
        "| Model | Condition | Calls | Tokens | Latency ms | Answer words | Cost USD |",
        "|---|---|---:|---:|---:|---:|---:|",
    ))
    for lane in LANES:
        for condition in CONDITIONS:
            row = resources[lane][condition]
            lines.append("| " + " | ".join((lane, condition, fmt(row["calls"]), fmt(row["tokens"]), fmt(row["latency_ms"]), fmt(row["answer_words"]), fmt(row["cost_usd"]))) + " |")
    lines.extend((
        "", "## Integrity boundary", "",
        "This automated result does not replace lawyer review and does not establish complete Regulation B or FCRA coverage.", "",
    ))
    RESULTS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "candidate_records": len(candidate_records), "paired_judgments": len(pairs),
        "validation_errors": len(errors),
        "automated_transfer_screen_pass": output["automated_transfer_screen_pass"],
        "analysis": str(ANALYSIS_PATH.relative_to(ROOT)),
        "results": str(RESULTS_PATH.relative_to(ROOT)),
    }, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
