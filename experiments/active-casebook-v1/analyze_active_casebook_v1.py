"""Validate and summarize the frozen active-casebook probe."""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT_DIR = ROOT / "experiments" / "active-casebook-v1"
FREEZE_PATH = EXPERIMENT_DIR / "freeze-manifest-v1.json"
ANALYSIS_PATH = EXPERIMENT_DIR / "analysis-v1.json"
RESULTS_PATH = EXPERIMENT_DIR / "results-v1.md"
PREFIX = "active-casebook-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("S0", "S1", "S2")
DIMENSIONS = (
    "legal_accuracy", "material_issue_coverage",
    "practical_usefulness_actionability", "source_support_traceability",
    "communication_quality",
)
METRICS = ("aggregate",) + DIMENSIONS


def mean(values: Iterable[float | None]) -> float | None:
    data = [float(value) for value in values if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value))]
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


def specialist_key(lane: str, matter: str, specialist: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:memo:{specialist}"


def final_key(lane: str, matter: str, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:{condition}"


def judge_key(lane: str, matter: str, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:judge:{contrast}"


def profile_metric(profile: Mapping[str, Any], metric: str) -> float:
    return float(profile["aggregate"] if metric == "aggregate" else profile["dimensions"][metric]["score"])


def fmt(value: Any) -> str:
    return f"{float(value):.3f}" if isinstance(value, (int, float)) and not isinstance(value, bool) else "n/a"


def metric_means(rows: list[Mapping[str, Any]]) -> dict[str, float | None]:
    return {metric: mean(row["delta"][metric] for row in rows) for metric in METRICS}


def summarize(rows: list[Mapping[str, Any]], frozen: Mapping[str, Any]) -> dict[str, Any]:
    contrasts = [item["id"] for item in frozen["contrasts"]]
    combined = {contrast: metric_means([row for row in rows if row["contrast"] == contrast]) for contrast in contrasts}
    by_model = {
        lane: {contrast: metric_means([row for row in rows if row["lane"] == lane and row["contrast"] == contrast]) for contrast in contrasts}
        for lane in LANES
    }
    by_matter = {
        matter: {contrast: metric_means([row for row in rows if row["matter_id"] == matter and row["contrast"] == contrast]) for contrast in contrasts}
        for matter in frozen["matters"]
    }
    wins = {}
    for contrast in contrasts:
        selected = [row["delta"]["aggregate"] for row in rows if row["contrast"] == contrast]
        wins[contrast] = {
            "positive": sum(value > 0 for value in selected),
            "tie": sum(value == 0 for value in selected),
            "negative": sum(value < 0 for value in selected),
        }
    return {"combined": combined, "by_model": by_model, "by_matter": by_matter, "win_loss_tie": wins}


def numeric_metric(record: Mapping[str, Any], *names: str) -> float | None:
    metrics = record.get("metrics", {})
    for name in names:
        value = metrics.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
    return None


def path_resources(final: Mapping[str, Any], memo: Mapping[str, Any] | None) -> dict[str, float | None]:
    records = [item for item in (memo, final) if item is not None and item.get("status") == "answered"]
    def total(*names: str) -> float | None:
        values = [numeric_metric(record, *names) for record in records]
        usable = [value for value in values if value is not None]
        return round(sum(usable), 3) if usable else None
    return {
        "calls": float(len(records)),
        "tokens": total("total_tokens", "tokens"),
        "input_tokens": total("input_tokens", "prompt_tokens"),
        "output_tokens": total("output_tokens", "completion_tokens"),
        "latency_ms": total("latency_ms"),
        "cost_usd": total("cost_usd"),
        "answer_words": float(final.get("answer_words", 0)),
        "memo_words": float(memo.get("memo_words", 0)) if memo else 0.0,
    }


def interval_90(values: list[float]) -> dict[str, float | int | None]:
    if len(values) < 2:
        return {"n": len(values), "mean": mean(values), "low": None, "high": None}
    center = statistics.mean(values)
    critical = 1.796 if len(values) == 12 else 1.833
    margin = critical * statistics.stdev(values) / math.sqrt(len(values))
    return {"n": len(values), "mean": round(center, 3), "low": round(center - margin, 3), "high": round(center + margin, 3)}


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
    specialist_records: list[dict[str, Any]] = []
    final_records: list[dict[str, Any]] = []
    pairs: list[dict[str, Any]] = []

    for lane in LANES:
        state = candidate_states[lane]
        for block in frozen["schedule"]["blocks"]:
            matter = block["matter_id"]
            for specialist in ("rules", "casebook"):
                key = specialist_key(lane, matter, specialist)
                record = state.get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing specialist"})
                    continue
                candidate_statuses[f"specialist:{record.get('status')}"] += 1
                specialist_records.append(record)
                if record.get("status") != "answered":
                    errors.append({"cell_key": key, "error": f"specialist status {record.get('status')}"})
            for condition in CONDITIONS:
                key = final_key(lane, matter, condition)
                record = state.get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing final"})
                    continue
                candidate_statuses[f"final:{record.get('status')}"] += 1
                final_records.append(record)
                expected_draft = frozen["drafts"][f"{lane}:{matter}:r1"]["sha256"]
                if record.get("draft_sha256") != expected_draft:
                    errors.append({"cell_key": key, "error": "stored A draft hash mismatch"})
                if record.get("status") != "answered":
                    errors.append({"cell_key": key, "error": f"final status {record.get('status')}"})
                expected_specialist = {"S1": "rules", "S2": "casebook"}.get(condition)
                if expected_specialist:
                    memo_record = state.get(specialist_key(lane, matter, expected_specialist), {})
                    if record.get("memo_sha256") != memo_record.get("memo_sha256"):
                        errors.append({"cell_key": key, "error": "specialist memo hash mismatch"})
                elif record.get("memo_sha256") is not None:
                    errors.append({"cell_key": key, "error": "S0 received a specialist memo"})
            for contrast in frozen["contrasts"]:
                key = judge_key(lane, matter, contrast["id"])
                record = judge_states[lane].get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing judge"})
                    continue
                judge_statuses[str(record.get("status"))] += 1
                if record.get("status") != "complete":
                    errors.append({"cell_key": key, "error": f"judge status {record.get('status')}"})
                    continue
                profiles = record.get("profiles", {})
                numerator = contrast["numerator"]
                denominator = contrast["denominator"]
                if numerator not in profiles or denominator not in profiles:
                    errors.append({"cell_key": key, "error": "paired profiles incomplete"})
                    continue
                pairs.append({
                    "lane": lane, "matter_id": matter, "repetition": 1,
                    "contrast": contrast["id"], "numerator": numerator, "denominator": denominator,
                    "delta": {metric: round(profile_metric(profiles[numerator], metric) - profile_metric(profiles[denominator], metric), 3) for metric in METRICS},
                    "profiles": profiles, "comparison": record.get("comparison", ""),
                    "mapping": record.get("mapping", {}), "artifact_dir": record.get("artifact_dir"),
                })

    summary = summarize(pairs, frozen)
    profile_occurrences: dict[str, list[Mapping[str, Any]]] = {condition: [] for condition in CONDITIONS}
    for pair in pairs:
        for condition, profile in pair["profiles"].items():
            profile_occurrences[condition].append(profile)
    condition_profiles = {
        condition: {metric: mean(profile_metric(profile, metric) for profile in profiles) for metric in METRICS}
        for condition, profiles in profile_occurrences.items()
    }
    main_rows = [row for row in pairs if row["contrast"] == "S2-S1"]
    interval = interval_90([row["delta"]["aggregate"] for row in main_rows])
    main = summary["combined"]["S2-S1"]
    directional = {
        "aggregate_strictly_positive": bool((main["aggregate"] or 0) > 0),
        "accuracy_nonnegative": bool((main["legal_accuracy"] or 0) >= 0),
        "automated_directional_screen_pass": bool((main["aggregate"] or 0) > 0 and (main["legal_accuracy"] or 0) >= 0),
        "manual_unique_error_gate": "pending",
    }

    resource_cells: list[dict[str, Any]] = []
    for final in final_records:
        if final.get("status") != "answered":
            continue
        condition = final["condition"]
        specialist = {"S1": "rules", "S2": "casebook"}.get(condition)
        memo = candidate_states[final["lane"]].get(specialist_key(final["lane"], final["matter_id"], specialist)) if specialist else None
        resource_cells.append({
            "lane": final["lane"], "matter_id": final["matter_id"], "condition": condition,
            **path_resources(final, memo),
        })
    resources = {
        lane: {
            condition: {
                name: mean(row[name] for row in resource_cells if row["lane"] == lane and row["condition"] == condition)
                for name in ("calls", "tokens", "input_tokens", "output_tokens", "latency_ms", "cost_usd", "answer_words", "memo_words")
            }
            for condition in CONDITIONS
        }
        for lane in LANES
    }

    result = {
        "version": PREFIX,
        "specialist_records": len(specialist_records), "final_records": len(final_records),
        "paired_judgments": len(pairs), "candidate_statuses": dict(candidate_statuses),
        "judge_statuses": dict(judge_statuses), "validation_errors": errors,
        "degenerate_final_outputs": sum(bool(record.get("degenerate_output")) for record in final_records),
        "memo_word_limit_violations": sum(record.get("status") == "answered" and not record.get("word_limit_compliant") for record in specialist_records),
        "final_word_limit_violations": sum(record.get("status") == "answered" and not record.get("word_limit_compliant") for record in final_records),
        "summary": summary, "condition_profiles": condition_profiles,
        "main_contrast_90_percent_descriptive_interval": interval,
        "directional_screen": directional, "manual_review_status": "pending",
        "resources": resources, "resource_cells": resource_cells, "pairs": pairs,
    }
    ANALYSIS_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Active Casebook Probe, Version 1", "",
        "Status: automated run complete; manual review pending", "",
        "## Completion", "",
        f"- Specialist records: `{len(specialist_records)}/24`.",
        f"- Final-answer records: `{len(final_records)}/36`.",
        f"- Paired Sol judgments: `{len(pairs)}/36`.",
        f"- Candidate statuses: `{json.dumps(dict(candidate_statuses), sort_keys=True)}`.",
        f"- Judge statuses: `{json.dumps(dict(judge_statuses), sort_keys=True)}`.",
        f"- Validation errors: `{len(errors)}`.",
        f"- Degenerate final outputs: `{result['degenerate_final_outputs']}`.", "",
        "Every delta is numerator minus denominator from the same fresh blinded pair.", "",
    ]
    lines.extend(table("Combined paired effects", summary["combined"]))
    for lane in LANES:
        lines.extend(table(f"{lane.title()} paired effects", summary["by_model"][lane]))
    lines.extend(table("Main S2-S1 effect by matter", {matter: values["S2-S1"] for matter, values in summary["by_matter"].items()}))
    lines.extend(table("Descriptive condition scores", condition_profiles))
    lines.extend((
        "## Main-contrast direction", "",
        f"The `S2-S1` aggregate mean is `{fmt(main['aggregate'])}`. Its descriptive 90% t interval over 12 model-matter cells is `{fmt(interval['low'])}` to `{fmt(interval['high'])}`.", "",
        f"Win/loss/tie count: `{json.dumps(summary['win_loss_tie']['S2-S1'], sort_keys=True)}`.", "",
    ))
    for name, value in directional.items():
        lines.append(f"- `{'PASS' if value else 'FAIL'}` — `{name}`." if isinstance(value, bool) else f"- `{name}`: {value}.")
    lines.extend(("", "## Mean candidate resources per final path", "", "| Model | Condition | Calls | Tokens | Latency ms | Final words | Memo words |", "|---|---|---:|---:|---:|---:|---:|"))
    for lane in LANES:
        for condition in CONDITIONS:
            row = resources[lane][condition]
            lines.append("| " + " | ".join((lane, condition, fmt(row["calls"]), fmt(row["tokens"]), fmt(row["latency_ms"]), fmt(row["answer_words"]), fmt(row["memo_words"]))) + " |")
    lines.extend(("", "## Integrity boundary", "", "This is a one-repetition mechanism probe. It does not establish cross-family generalization or application readiness.", ""))
    RESULTS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "specialists": len(specialist_records), "finals": len(final_records), "paired_judgments": len(pairs),
        "validation_errors": len(errors), "analysis": str(ANALYSIS_PATH.relative_to(ROOT)), "results": str(RESULTS_PATH.relative_to(ROOT)),
    }, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
