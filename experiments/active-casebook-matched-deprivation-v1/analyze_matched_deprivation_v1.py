"""Validate and summarize the matched-deprivation extension."""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT_DIR = ROOT / "experiments" / "active-casebook-matched-deprivation-v1"
FREEZE_PATH = EXPERIMENT_DIR / "freeze-manifest-v1.json"
ANALYSIS_PATH = EXPERIMENT_DIR / "analysis-v1.json"
RESULTS_PATH = EXPERIMENT_DIR / "results-v1.md"
PARENT_ANALYSIS = ROOT / "experiments" / "active-casebook-v1" / "analysis-v1.json"
PREFIX = "active-casebook-matched-deprivation-v1"
LANES = ("luna", "gemini", "deepseek")
METRICS = ("aggregate", "legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality")


def mean(values: Iterable[float]) -> float | None:
    data = [float(value) for value in values if isinstance(value, (int, float)) and math.isfinite(float(value))]
    return round(statistics.mean(data), 3) if data else None


def terminal_manifest(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                record = json.loads(line)
                state[record["cell_key"]] = record
    return state


def specialist_key(lane: str, matter: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:memo:rules_summary_only"


def final_key(lane: str, matter: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:S1p"


def judge_key(lane: str, matter: str, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:judge:{contrast}"


def profile_metric(profile: Mapping[str, Any], metric: str) -> float:
    return float(profile["aggregate"] if metric == "aggregate" else profile["dimensions"][metric]["score"])


def metric_means(rows: list[Mapping[str, Any]]) -> dict[str, float | None]:
    return {metric: mean(row["delta"][metric] for row in rows) for metric in METRICS}


def summarize(rows: list[Mapping[str, Any]], frozen: Mapping[str, Any]) -> dict[str, Any]:
    contrasts = [item["id"] for item in frozen["contrasts"]]
    combined = {contrast: metric_means([row for row in rows if row["contrast"] == contrast]) for contrast in contrasts}
    by_model = {lane: {contrast: metric_means([row for row in rows if row["lane"] == lane and row["contrast"] == contrast]) for contrast in contrasts} for lane in LANES}
    by_matter = {matter: {contrast: metric_means([row for row in rows if row["matter_id"] == matter and row["contrast"] == contrast]) for contrast in contrasts} for matter in frozen["matters"]}
    wins = {}
    for contrast in contrasts:
        values = [row["delta"]["aggregate"] for row in rows if row["contrast"] == contrast]
        wins[contrast] = {"positive": sum(value > 0 for value in values), "tie": sum(value == 0 for value in values), "negative": sum(value < 0 for value in values)}
    return {"combined": combined, "by_model": by_model, "by_matter": by_matter, "win_loss_tie": wins}


def interval_90(values: list[float]) -> dict[str, float | int | None]:
    if len(values) < 2:
        return {"n": len(values), "mean": mean(values), "low": None, "high": None}
    center = statistics.mean(values)
    critical = 1.796 if len(values) == 12 else 1.895
    margin = critical * statistics.stdev(values) / math.sqrt(len(values))
    return {"n": len(values), "mean": round(center, 3), "low": round(center - margin, 3), "high": round(center + margin, 3)}


def fmt(value: Any) -> str:
    return f"{float(value):.3f}" if isinstance(value, (int, float)) else "n/a"


def table(title: str, rows: Mapping[str, Mapping[str, Any]]) -> list[str]:
    lines = [f"### {title}", "", "| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |", "|---|---:|---:|---:|---:|---:|---:|"]
    for label, row in rows.items():
        lines.append("| " + " | ".join((label, *(fmt(row.get(metric)) for metric in METRICS))) + " |")
    lines.append("")
    return lines


def main() -> None:
    frozen = json.loads(FREEZE_PATH.read_text(encoding="utf-8"))
    candidate_states = {lane: terminal_manifest(EXPERIMENT_DIR / f"candidate-manifest-{lane}-v1.jsonl") for lane in LANES}
    judge_states = {lane: terminal_manifest(EXPERIMENT_DIR / f"judge-manifest-{lane}-v1.jsonl") for lane in LANES}
    errors: list[dict[str, str]] = []
    candidate_statuses: Counter[str] = Counter()
    judge_statuses: Counter[str] = Counter()
    specialist_records, final_records, pairs = [], [], []
    for lane in LANES:
        for block in frozen["schedule"]["blocks"]:
            matter = block["matter_id"]
            memo = candidate_states[lane].get(specialist_key(lane, matter))
            final = candidate_states[lane].get(final_key(lane, matter))
            for kind, record in (("specialist", memo), ("final", final)):
                if record is None:
                    errors.append({"cell_key": f"{lane}:{matter}:{kind}", "error": "missing"})
                else:
                    candidate_statuses[f"{kind}:{record.get('status')}"] += 1
                    (specialist_records if kind == "specialist" else final_records).append(record)
                    if record.get("status") != "answered":
                        errors.append({"cell_key": record["cell_key"], "error": f"status {record.get('status')}"})
            if memo and final and final.get("memo_sha256") != memo.get("memo_sha256"):
                errors.append({"cell_key": final["cell_key"], "error": "memo hash mismatch"})
            for contrast in frozen["contrasts"]:
                record = judge_states[lane].get(judge_key(lane, matter, contrast["id"]))
                if record is None:
                    errors.append({"cell_key": f"{lane}:{matter}:{contrast['id']}", "error": "missing judge"})
                    continue
                judge_statuses[str(record.get("status"))] += 1
                if record.get("status") != "complete":
                    errors.append({"cell_key": record["cell_key"], "error": f"judge status {record.get('status')}"})
                    continue
                numerator, denominator = contrast["numerator"], contrast["denominator"]
                profiles = record.get("profiles", {})
                if numerator not in profiles or denominator not in profiles:
                    errors.append({"cell_key": record["cell_key"], "error": "incomplete profiles"})
                    continue
                pairs.append({
                    "lane": lane, "matter_id": matter, "repetition": 1,
                    "contrast": contrast["id"], "numerator": numerator, "denominator": denominator,
                    "delta": {metric: round(profile_metric(profiles[numerator], metric) - profile_metric(profiles[denominator], metric), 3) for metric in METRICS},
                    "profiles": profiles, "comparison": record.get("comparison", ""),
                    "mapping": record.get("mapping", {}), "artifact_dir": record.get("artifact_dir"),
                })
    summary = summarize(pairs, frozen)
    main_rows = [row for row in pairs if row["contrast"] == "S2-S1p"]
    interval = interval_90([row["delta"]["aggregate"] for row in main_rows])
    excluded = set(frozen["boundary_sensitivity_exclusions"])
    sensitivity_rows = [row for row in main_rows if f"{row['lane']}:{row['matter_id']}:r1" not in excluded]
    sensitivity = {"excluded_cells": sorted(excluded), "included_n": len(sensitivity_rows), "metrics": metric_means(sensitivity_rows), "win_loss_tie": {"positive": sum(row["delta"]["aggregate"] > 0 for row in sensitivity_rows), "tie": sum(row["delta"]["aggregate"] == 0 for row in sensitivity_rows), "negative": sum(row["delta"]["aggregate"] < 0 for row in sensitivity_rows)}}
    parent = json.loads(PARENT_ANALYSIS.read_text(encoding="utf-8"))
    old_main = parent["summary"]["combined"]["S2-S1"]
    result = {
        "version": PREFIX, "specialist_records": len(specialist_records),
        "final_records": len(final_records), "paired_judgments": len(pairs),
        "candidate_statuses": dict(candidate_statuses), "judge_statuses": dict(judge_statuses),
        "validation_errors": errors,
        "memo_word_limit_violations": sum(record.get("status") == "answered" and not record.get("word_limit_compliant") for record in specialist_records),
        "final_word_limit_violations": sum(record.get("status") == "answered" and not record.get("word_limit_compliant") for record in final_records),
        "degenerate_final_outputs": sum(bool(record.get("degenerate_output")) for record in final_records),
        "summary": summary, "main_contrast_90_percent_descriptive_interval": interval,
        "boundary_sensitivity": sensitivity, "original_S2_minus_S1": old_main,
        "manual_review_status": "pending", "pairs": pairs,
        "specialist_details": specialist_records, "final_details": final_records,
    }
    ANALYSIS_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Active Casebook Matched-Deprivation Extension, Version 1", "",
        "Status: automated run complete; manual review pending", "",
        "## Completion", "",
        f"- New specialist records: `{len(specialist_records)}/12`.",
        f"- New final-answer records: `{len(final_records)}/12`.",
        f"- Fresh paired Sol judgments: `{len(pairs)}/24`.",
        f"- Validation errors: `{len(errors)}`.", "",
    ]
    lines.extend(table("Combined paired effects", summary["combined"]))
    for lane in LANES:
        lines.extend(table(f"{lane.title()} paired effects", summary["by_model"][lane]))
    lines.extend(table("S2-S1p by matter", {matter: values["S2-S1p"] for matter, values in summary["by_matter"].items()}))
    lines.extend((
        "## Confound correction", "",
        f"The original S2-S1 aggregate was `{fmt(old_main['aggregate'])}`. The matched-deprivation S2-S1p aggregate is `{fmt(summary['combined']['S2-S1p']['aggregate'])}`.", "",
        f"Its descriptive 90% t interval is `{fmt(interval['low'])}` to `{fmt(interval['high'])}` over `{interval['n']}` cells.", "",
        f"Win/loss/tie: `{json.dumps(summary['win_loss_tie']['S2-S1p'], sort_keys=True)}`.", "",
        "## Boundary-violation sensitivity", "",
        "The primary result retains every cell. The predeclared sensitivity omits Gemini JR-02, DeepSeek JR-02, and DeepSeek JR-03 because their reused casebook memos cited material outside the supplied casebook.", "",
        f"Sensitivity S2-S1p aggregate: `{fmt(sensitivity['metrics']['aggregate'])}` across `{sensitivity['included_n']}` cells.", "",
        "## Integrity boundary", "",
        "This extension changes only the rules specialist's source access and its dependent S1p artifacts. S0 and S2 are exact reused answers. It does not test playbooks, no-analogy restraint, routing, Workspace, or application behavior.", "",
    ))
    RESULTS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"specialists": len(specialist_records), "finals": len(final_records), "judgments": len(pairs), "validation_errors": len(errors), "analysis": str(ANALYSIS_PATH.relative_to(ROOT)), "results": str(RESULTS_PATH.relative_to(ROOT))}, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

