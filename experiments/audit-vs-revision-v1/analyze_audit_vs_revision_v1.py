"""Validate and summarize the frozen C2-versus-E experiment."""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT_DIR = ROOT / "experiments" / "audit-vs-revision-v1"
FREEZE_PATH = EXPERIMENT_DIR / "freeze-manifest-v1.json"
ANALYSIS_PATH = EXPERIMENT_DIR / "analysis-v1.json"
RESULTS_PATH = EXPERIMENT_DIR / "results-v1.md"
PREFIX = "audit-vs-revision-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("C2", "E")
DIMENSIONS = (
    "legal_accuracy", "material_issue_coverage",
    "practical_usefulness_actionability", "source_support_traceability",
    "communication_quality",
)
METRICS = ("aggregate",) + DIMENSIONS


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


def judge_key(lane: str, matter: str, repetition: int) -> str:
    return f"{PREFIX}:{lane}:{matter}:r{repetition}:judge:C2-E"


def profile_metric(profile: Mapping[str, Any], metric: str) -> float:
    if metric == "aggregate":
        return float(profile["aggregate"])
    return float(profile["dimensions"][metric]["score"])


def fmt(value: Any) -> str:
    return f"{float(value):.3f}" if isinstance(value, (int, float)) and not isinstance(value, bool) else "n/a"


def metric_means(rows: list[Mapping[str, Any]], field: str = "delta") -> dict[str, float | None]:
    return {metric: mean(row[field][metric] for row in rows) for metric in METRICS}


def profile_means(rows: list[Mapping[str, Any]], condition: str) -> dict[str, float | None]:
    return {
        metric: mean(profile_metric(row["profiles"][condition], metric) for row in rows)
        for metric in METRICS
    }


def numeric_metric(record: Mapping[str, Any], *names: str) -> float | None:
    metrics = record.get("metrics", {})
    for name in names:
        value = metrics.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
    return None


def summarize_pairs(rows: list[Mapping[str, Any]]) -> dict[str, Any]:
    by_model = {
        lane: metric_means([row for row in rows if row["lane"] == lane])
        for lane in LANES
    }
    by_matter = {
        matter: metric_means([row for row in rows if row["matter_id"] == matter])
        for matter in ("JR-01", "JR-02", "JR-03", "JR-04")
    }
    conditions = {
        scope: {
            condition: profile_means(
                rows if scope == "combined" else [row for row in rows if row["lane"] == scope],
                condition,
            )
            for condition in CONDITIONS
        }
        for scope in (*LANES, "combined")
    }
    return {
        "pairs": len(rows),
        "combined": metric_means(rows),
        "by_model": by_model,
        "by_matter": by_matter,
        "condition_profiles": conditions,
    }


def interval_90(model_matter_means: list[float]) -> dict[str, float | int | None]:
    if len(model_matter_means) != 12:
        return {"n": len(model_matter_means), "mean": mean(model_matter_means), "low": None, "high": None}
    center = statistics.mean(model_matter_means)
    standard_error = statistics.stdev(model_matter_means) / math.sqrt(len(model_matter_means))
    margin = 1.796 * standard_error  # two-sided 90%, df=11
    return {
        "n": 12,
        "mean": round(center, 3),
        "low": round(center - margin, 3),
        "high": round(center + margin, 3),
    }


def screen(summary: Mapping[str, Any], frozen: Mapping[str, Any]) -> dict[str, Any]:
    delta = summary["combined"]
    thresholds = frozen["practical_effect_thresholds"]
    positive_models = sum((summary["by_model"][lane]["aggregate"] or 0) > 0 for lane in LANES)
    positive_matters = sum((summary["by_matter"][matter]["aggregate"] or 0) > 0 for matter in summary["by_matter"])
    c2 = {
        "aggregate_at_least_1_5": bool((delta["aggregate"] or 0) >= thresholds["superiority_aggregate"]),
        "accuracy_nonnegative": bool((delta["legal_accuracy"] or 0) >= 0),
        "coverage_at_least_2": bool((delta["material_issue_coverage"] or 0) >= thresholds["superiority_coverage"]),
        "positive_for_2_of_3_models": positive_models >= 2,
        "positive_for_3_of_4_matters": positive_matters >= 3,
    }
    e = {
        "aggregate_at_least_1_5": bool((delta["aggregate"] or 0) <= -thresholds["superiority_aggregate"]),
        "accuracy_nonnegative": bool((delta["legal_accuracy"] or 0) <= 0),
        "coverage_at_least_2": bool((delta["material_issue_coverage"] or 0) <= -thresholds["superiority_coverage"]),
        "positive_for_2_of_3_models": positive_models <= 1,
        "positive_for_3_of_4_matters": positive_matters <= 1,
    }
    def absolute(value: Any) -> float:
        return abs(float(value)) if isinstance(value, (int, float)) and not isinstance(value, bool) else math.inf

    similar = {
        "aggregate_within_1_5": absolute(delta["aggregate"]) <= thresholds["similar_aggregate"],
        "accuracy_within_2": absolute(delta["legal_accuracy"]) <= thresholds["similar_dimension"],
        "coverage_within_2": absolute(delta["material_issue_coverage"]) <= thresholds["similar_dimension"],
        "usefulness_within_2": absolute(delta["practical_usefulness_actionability"]) <= thresholds["similar_dimension"],
        "3_of_4_matters_within_2": sum(
            absolute(summary["by_matter"][matter]["aggregate"]) <= thresholds["similar_matter"]
            for matter in summary["by_matter"]
        ) >= 3,
    }
    return {
        "c2_superiority_automated": c2,
        "c2_superiority_automated_pass": all(c2.values()),
        "e_superiority_automated": e,
        "e_superiority_automated_pass": all(e.values()),
        "practical_similarity_automated": similar,
        "practical_similarity_automated_pass": all(similar.values()),
        "manual_repeated_unique_material_error_and_cost_gates": "pending",
    }


def table(title: str, rows: Mapping[str, Mapping[str, Any]]) -> list[str]:
    lines = [
        f"### {title}", "",
        "| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for label, row in rows.items():
        lines.append("| " + " | ".join((label, *(fmt(row.get(metric)) for metric in METRICS))) + " |")
    lines.append("")
    return lines


def main() -> None:
    frozen = json.loads(FREEZE_PATH.read_text(encoding="utf-8"))
    candidates = {
        lane: terminal_manifest(EXPERIMENT_DIR / f"candidate-manifest-{lane}-v1.jsonl")
        for lane in LANES
    }
    judges = {
        lane: terminal_manifest(EXPERIMENT_DIR / f"judge-manifest-{lane}-v1.jsonl")
        for lane in LANES
    }
    errors: list[dict[str, str]] = []
    candidate_statuses: Counter[str] = Counter()
    judge_statuses: Counter[str] = Counter()
    candidate_records: list[dict[str, Any]] = []
    pairs: list[dict[str, Any]] = []

    for lane in LANES:
        for block in frozen["schedule"]["blocks"]:
            matter = block["matter_id"]
            repetition = int(block["repetition"])
            cell_records: dict[str, dict[str, Any]] = {}
            for condition in CONDITIONS:
                key = candidate_key(lane, matter, repetition, condition)
                record = candidates[lane].get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing candidate"})
                    continue
                candidate_statuses[str(record.get("status"))] += 1
                candidate_records.append(record)
                cell_records[condition] = record
                expected = frozen["drafts"][f"{lane}:{matter}:r{repetition}"]["sha256"]
                if record.get("draft_sha256") != expected:
                    errors.append({"cell_key": key, "error": "stored A draft hash mismatch"})
                if record.get("status") != "answered":
                    errors.append({"cell_key": key, "error": f"candidate status {record.get('status')}"})

            key = judge_key(lane, matter, repetition)
            record = judges[lane].get(key)
            if record is None:
                errors.append({"cell_key": key, "error": "missing judge"})
                continue
            judge_statuses[str(record.get("status"))] += 1
            if record.get("status") != "complete":
                errors.append({"cell_key": key, "error": f"judge status {record.get('status')}"})
                continue
            profiles = record.get("profiles", {})
            if any(condition not in profiles for condition in CONDITIONS):
                errors.append({"cell_key": key, "error": "paired profiles incomplete"})
                continue
            delta = {
                metric: round(profile_metric(profiles["C2"], metric) - profile_metric(profiles["E"], metric), 3)
                for metric in METRICS
            }
            pairs.append({
                "lane": lane,
                "matter_id": matter,
                "repetition": repetition,
                "delta": delta,
                "profiles": profiles,
                "degenerate": any(bool(item.get("degenerate_output")) for item in cell_records.values()),
                "degenerate_conditions": [
                    condition for condition, item in cell_records.items() if item.get("degenerate_output")
                ],
                "comparison": record.get("comparison", ""),
                "artifact_dir": record.get("artifact_dir"),
            })

    operational = summarize_pairs(pairs)
    content_rows = [row for row in pairs if not row["degenerate"]]
    content_only = summarize_pairs(content_rows)
    clusters = [
        statistics.mean([
            row["delta"]["aggregate"] for row in pairs
            if row["lane"] == lane and row["matter_id"] == matter
        ])
        for lane in LANES for matter in frozen["matters"]
        if len([row for row in pairs if row["lane"] == lane and row["matter_id"] == matter]) == 2
    ]

    resources: dict[str, dict[str, dict[str, float | None]]] = {}
    for lane in LANES:
        resources[lane] = {}
        for condition in CONDITIONS:
            selected = [
                row for row in candidate_records
                if row.get("lane") == lane and row.get("condition") == condition and row.get("status") == "answered"
            ]
            resources[lane][condition] = {
                "calls": mean(1 for _ in selected),
                "tokens": mean(numeric_metric(row, "total_tokens", "tokens") for row in selected),
                "input_tokens": mean(numeric_metric(row, "input_tokens", "prompt_tokens") for row in selected),
                "output_tokens": mean(numeric_metric(row, "output_tokens", "completion_tokens") for row in selected),
                "latency_ms": mean(numeric_metric(row, "latency_ms") for row in selected),
                "cost_usd": mean(numeric_metric(row, "cost_usd") for row in selected),
                "answer_words": mean(row.get("answer_words") for row in selected),
            }

    result = {
        "version": PREFIX,
        "candidate_terminal_records": len(candidate_records),
        "paired_judgments": len(pairs),
        "candidate_statuses": dict(candidate_statuses),
        "judge_statuses": dict(judge_statuses),
        "validation_errors": errors,
        "degenerate_candidate_outputs": sum(bool(row.get("degenerate_output")) for row in candidate_records),
        "degenerate_pairs_excluded_from_content_only": len(pairs) - len(content_rows),
        "operational": operational,
        "content_only": content_only,
        "cluster_mean_aggregate_delta_90_percent_interval": interval_90(clusters),
        "operational_automated_screen": screen(operational, frozen),
        "content_only_automated_screen": screen(content_only, frozen),
        "manual_review_status": "pending",
        "resources": resources,
        "pairs": pairs,
    }
    ANALYSIS_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    condition_rows = {
        f"{scope} {condition}": operational["condition_profiles"][scope][condition]
        for scope in (*LANES, "combined") for condition in CONDITIONS
    }
    lines = [
        "# Audit Versus Neutral Revision Experiment, Version 1", "",
        "Status: automated run complete; manual legal review pending", "",
        "## Completion", "",
        f"- Candidate terminal records: `{len(candidate_records)}/48`.",
        f"- Paired Sol judgments: `{len(pairs)}/24`.",
        f"- Candidate statuses: `{json.dumps(dict(candidate_statuses), sort_keys=True)}`.",
        f"- Judge statuses: `{json.dumps(dict(judge_statuses), sort_keys=True)}`.",
        f"- Validation errors: `{len(errors)}`.",
        f"- Mechanically degenerate outputs: `{result['degenerate_candidate_outputs']}`.", "",
        "Every delta below is `C2 - E` from the same fresh, blinded pair.", "",
    ]
    lines.extend(table("Operational result: all nonempty outputs", {
        **operational["by_model"], "combined": operational["combined"],
    }))
    lines.extend(table("Operational result by matter", operational["by_matter"]))
    lines.extend(table("Average condition scores", condition_rows))
    lines.extend(table("Content-only sensitivity result", {
        **content_only["by_model"], "combined": content_only["combined"],
    }))
    interval = result["cluster_mean_aggregate_delta_90_percent_interval"]
    lines.extend((
        "## Descriptive interval", "",
        f"The aggregate `C2 - E` mean across 12 model-by-matter clusters is `{fmt(interval['mean'])}`. "
        f"Its descriptive 90% t interval is `{fmt(interval['low'])}` to `{fmt(interval['high'])}`.", "",
        "## Frozen automated screens", "",
    ))
    for name, value in result["operational_automated_screen"].items():
        if isinstance(value, bool):
            lines.append(f"- `{'PASS' if value else 'FAIL'}` — operational `{name}`.")
    lines.extend(("", "The repeated-error and proportional-cost gates require manual review.", "", "## Mean incremental revision resources", "",
                  "| Model | Condition | Tokens | Latency ms | Words | Cost USD |", "|---|---|---:|---:|---:|---:|"))
    for lane in LANES:
        for condition in CONDITIONS:
            row = resources[lane][condition]
            lines.append("| " + " | ".join((lane, condition, fmt(row["tokens"]), fmt(row["latency_ms"]), fmt(row["answer_words"]), fmt(row["cost_usd"]))) + " |")
    lines.extend(("", "## Integrity boundary", "", "This automated result does not replace lawyer review and does not establish complete Regulation B or FCRA coverage.", ""))
    RESULTS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "candidate_records": len(candidate_records),
        "paired_judgments": len(pairs),
        "validation_errors": len(errors),
        "degenerate_outputs": result["degenerate_candidate_outputs"],
        "analysis": str(ANALYSIS_PATH.relative_to(ROOT)),
        "results": str(RESULTS_PATH.relative_to(ROOT)),
    }, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
