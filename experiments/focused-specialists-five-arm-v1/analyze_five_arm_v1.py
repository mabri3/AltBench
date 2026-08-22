"""Validate and summarize the focused-specialists five-arm experiment."""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE_PATH = HERE / "freeze-manifest-v1.json"
ANALYSIS_PATH = HERE / "analysis-v1.json"
RESULTS_PATH = HERE / "results-v1.md"
PREFIX = "focused-specialists-five-arm-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("S0", "S1", "S2", "P", "C")
SPECIALISTS = ("decision", "challenge", "playbook", "casebook")
DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)
METRICS = ("aggregate",) + DIMENSIONS


def mean(values: Iterable[float | None]) -> float | None:
    data = [
        float(value)
        for value in values
        if isinstance(value, (int, float))
        and not isinstance(value, bool)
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


def specialist_key(lane: str, matter: str, specialist: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r2:memo:{specialist}"


def final_key(lane: str, matter: str, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r2:{condition}"


def judge_key(lane: str, matter: str, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r2:judge:{contrast}"


def profile_metric(profile: Mapping[str, Any], metric: str) -> float:
    if metric == "aggregate":
        return float(profile["aggregate"])
    return float(profile["dimensions"][metric]["score"])


def fmt(value: Any) -> str:
    return f"{float(value):.3f}" if isinstance(value, (int, float)) and not isinstance(value, bool) else "n/a"


def metric_means(rows: list[Mapping[str, Any]]) -> dict[str, float | None]:
    return {metric: mean(row["delta"][metric] for row in rows) for metric in METRICS}


def summarize(rows: list[Mapping[str, Any]], frozen: Mapping[str, Any]) -> dict[str, Any]:
    contrasts = [item["id"] for item in frozen["contrasts"]]
    combined = {
        contrast: metric_means([row for row in rows if row["contrast"] == contrast])
        for contrast in contrasts
    }
    by_model = {
        lane: {
            contrast: metric_means([
                row for row in rows if row["lane"] == lane and row["contrast"] == contrast
            ])
            for contrast in contrasts
        }
        for lane in LANES
    }
    by_matter = {
        matter: {
            contrast: metric_means([
                row for row in rows if row["matter_id"] == matter and row["contrast"] == contrast
            ])
            for contrast in contrasts
        }
        for matter in frozen["matters"]
    }
    wins: dict[str, dict[str, int]] = {}
    for contrast in contrasts:
        values = [row["delta"]["aggregate"] for row in rows if row["contrast"] == contrast]
        wins[contrast] = {
            "positive": sum(value > 0 for value in values),
            "tie": sum(value == 0 for value in values),
            "negative": sum(value < 0 for value in values),
        }
    return {
        "combined": combined,
        "by_model": by_model,
        "by_matter": by_matter,
        "win_loss_tie": wins,
    }


def numeric_metric(record: Mapping[str, Any], *names: str) -> float | None:
    metrics = record.get("metrics", {})
    for name in names:
        value = metrics.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
    return None


def path_resources(records: list[Mapping[str, Any]]) -> dict[str, float | None]:
    usable = [record for record in records if record.get("status") == "answered"]

    def total(*names: str) -> float | None:
        values = [numeric_metric(record, *names) for record in usable]
        present = [value for value in values if value is not None]
        return round(sum(present), 3) if present else None

    final = records[-1]
    return {
        "calls": float(len(usable)),
        "tokens": total("total_tokens", "tokens"),
        "input_tokens": total("input_tokens", "prompt_tokens"),
        "output_tokens": total("output_tokens", "completion_tokens"),
        "latency_ms": total("latency_ms"),
        "cost_usd": total("cost_usd"),
        "answer_words": float(final.get("answer_words", 0)),
        "memo_words": float(sum(record.get("memo_words", 0) for record in records[:-1])),
    }


def interval_90(values: list[float]) -> dict[str, float | int | None]:
    if len(values) < 2:
        return {"n": len(values), "mean": mean(values), "low": None, "high": None}
    center = statistics.mean(values)
    critical = 1.796 if len(values) == 12 else 1.833
    margin = critical * statistics.stdev(values) / math.sqrt(len(values))
    return {
        "n": len(values),
        "mean": round(center, 3),
        "low": round(center - margin, 3),
        "high": round(center + margin, 3),
    }


def table(title: str, rows: Mapping[str, Mapping[str, Any]]) -> list[str]:
    lines = [
        f"### {title}",
        "",
        "| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for label, row in rows.items():
        lines.append("| " + " | ".join((label, *(fmt(row.get(metric)) for metric in METRICS))) + " |")
    lines.append("")
    return lines


def main() -> None:
    frozen = json.loads(FREEZE_PATH.read_text(encoding="utf-8"))
    candidate_states = {
        lane: terminal_manifest(HERE / f"candidate-manifest-{lane}-v1.jsonl")
        for lane in LANES
    }
    judge_states = {
        lane: terminal_manifest(HERE / f"judge-manifest-{lane}-v1.jsonl")
        for lane in LANES
    }
    errors: list[dict[str, str]] = []
    candidate_statuses: Counter[str] = Counter()
    judge_statuses: Counter[str] = Counter()
    specialist_records: list[dict[str, Any]] = []
    final_records: list[dict[str, Any]] = []
    pairs: list[dict[str, Any]] = []

    required_memos = {
        "S0": (),
        "S1": ("decision",),
        "S2": ("decision", "challenge"),
        "P": ("playbook",),
        "C": ("casebook",),
    }
    for lane in LANES:
        candidates = candidate_states[lane]
        judges = judge_states[lane]
        for block in frozen["schedule"]["blocks"]:
            matter = block["matter_id"]
            for specialist in SPECIALISTS:
                key = specialist_key(lane, matter, specialist)
                record = candidates.get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing specialist"})
                    continue
                candidate_statuses[f"specialist:{record.get('status')}"] += 1
                specialist_records.append(record)
                if record.get("status") != "answered":
                    errors.append({"cell_key": key, "error": f"specialist status {record.get('status')}"})
            for condition in CONDITIONS:
                key = final_key(lane, matter, condition)
                record = candidates.get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing final"})
                    continue
                candidate_statuses[f"final:{record.get('status')}"] += 1
                final_records.append(record)
                expected_draft = frozen["drafts"][f"{lane}:{matter}:r2"]["sha256"]
                if record.get("draft_sha256") != expected_draft:
                    errors.append({"cell_key": key, "error": "stored draft hash mismatch"})
                if record.get("status") != "answered":
                    errors.append({"cell_key": key, "error": f"final status {record.get('status')}"})
                expected_hashes = {}
                for specialist in required_memos[condition]:
                    memo_record = candidates.get(specialist_key(lane, matter, specialist), {})
                    if memo_record.get("status") == "answered":
                        expected_hashes[specialist] = memo_record.get("memo_sha256")
                if record.get("memo_sha256") != expected_hashes:
                    errors.append({"cell_key": key, "error": "specialist memo hash mismatch"})
            for contrast in frozen["contrasts"]:
                key = judge_key(lane, matter, contrast["id"])
                record = judges.get(key)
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
                    "lane": lane,
                    "matter_id": matter,
                    "repetition": 2,
                    "contrast": contrast["id"],
                    "numerator": numerator,
                    "denominator": denominator,
                    "delta": {
                        metric: round(
                            profile_metric(profiles[numerator], metric)
                            - profile_metric(profiles[denominator], metric),
                            3,
                        )
                        for metric in METRICS
                    },
                    "profiles": profiles,
                    "comparison": record.get("comparison", ""),
                    "mapping": record.get("mapping", {}),
                    "artifact_dir": record.get("artifact_dir"),
                })

    summary = summarize(pairs, frozen)
    intervals = {
        contrast["id"]: interval_90([
            row["delta"]["aggregate"] for row in pairs if row["contrast"] == contrast["id"]
        ])
        for contrast in frozen["contrasts"]
    }

    profile_occurrences: dict[str, list[Mapping[str, Any]]] = {condition: [] for condition in CONDITIONS}
    for pair in pairs:
        for condition, profile in pair["profiles"].items():
            profile_occurrences[condition].append(profile)
    descriptive_profiles = {
        condition: {
            metric: mean(profile_metric(profile, metric) for profile in profiles)
            for metric in METRICS
        }
        for condition, profiles in profile_occurrences.items()
    }

    resource_cells: list[dict[str, Any]] = []
    for lane in LANES:
        state = candidate_states[lane]
        for block in frozen["schedule"]["blocks"]:
            matter = block["matter_id"]
            for condition in CONDITIONS:
                final = state.get(final_key(lane, matter, condition))
                if not final:
                    continue
                records = [
                    state[specialist_key(lane, matter, specialist)]
                    for specialist in required_memos[condition]
                    if specialist_key(lane, matter, specialist) in state
                ] + [final]
                resource_cells.append({
                    "lane": lane,
                    "matter_id": matter,
                    "condition": condition,
                    **path_resources(records),
                })
    resources = {
        lane: {
            condition: {
                name: mean(
                    row[name]
                    for row in resource_cells
                    if row["lane"] == lane and row["condition"] == condition
                )
                for name in (
                    "calls",
                    "tokens",
                    "input_tokens",
                    "output_tokens",
                    "latency_ms",
                    "cost_usd",
                    "answer_words",
                    "memo_words",
                )
            }
            for condition in CONDITIONS
        }
        for lane in LANES
    }

    result = {
        "version": PREFIX,
        "specialist_records": len(specialist_records),
        "final_records": len(final_records),
        "paired_judgments": len(pairs),
        "candidate_statuses": dict(candidate_statuses),
        "judge_statuses": dict(judge_statuses),
        "validation_errors": errors,
        "degenerate_final_outputs": sum(bool(record.get("degenerate_output")) for record in final_records),
        "memo_word_limit_violations": sum(
            record.get("status") == "answered" and not record.get("word_limit_compliant")
            for record in specialist_records
        ),
        "final_word_limit_violations": sum(
            record.get("status") == "answered" and not record.get("word_limit_compliant")
            for record in final_records
        ),
        "summary": summary,
        "descriptive_profile_occurrences": descriptive_profiles,
        "descriptive_90_percent_intervals": intervals,
        "resources": resources,
        "resource_cells": resource_cells,
        "pairs": pairs,
        "manual_review_status": "pending",
    }
    ANALYSIS_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Focused Specialists Five-Arm Experiment, Version 1",
        "",
        "Status: automated run complete; manual review pending",
        "",
        "## Completion",
        "",
        f"- Specialist records: `{len(specialist_records)}/48`.",
        f"- Final-answer records: `{len(final_records)}/60`.",
        f"- Paired Sol judgments: `{len(pairs)}/72`.",
        f"- Candidate statuses: `{json.dumps(dict(candidate_statuses), sort_keys=True)}`.",
        f"- Judge statuses: `{json.dumps(dict(judge_statuses), sort_keys=True)}`.",
        f"- Validation errors: `{len(errors)}`.",
        f"- Memo word-limit violations: `{result['memo_word_limit_violations']}`.",
        f"- Final word-limit violations: `{result['final_word_limit_violations']}`.",
        f"- Degenerate final outputs: `{result['degenerate_final_outputs']}`.",
        "",
        "Every delta is numerator minus denominator from the same fresh blinded pair.",
        "",
    ]
    lines.extend(table("Combined paired effects", summary["combined"]))
    for lane in LANES:
        lines.extend(table(f"{lane.title()} paired effects", summary["by_model"][lane]))
    for contrast in ("S1-S0", "S2-S1", "P-S1", "C-S1"):
        lines.extend(table(
            f"{contrast} by matter",
            {matter: values[contrast] for matter, values in summary["by_matter"].items()},
        ))
    lines.extend((
        "## Direction counts and descriptive intervals",
        "",
        "| Contrast | Positive | Tie | Negative | 90% low | 90% high |",
        "|---|---:|---:|---:|---:|---:|",
    ))
    for contrast in frozen["contrasts"]:
        identifier = contrast["id"]
        counts = summary["win_loss_tie"][identifier]
        interval = intervals[identifier]
        lines.append(
            f"| {identifier} | {counts['positive']} | {counts['tie']} | {counts['negative']} | "
            f"{fmt(interval['low'])} | {fmt(interval['high'])} |"
        )
    lines.extend((
        "",
        "## Mean candidate resources per final path",
        "",
        "| Model | Condition | Calls | Tokens | Latency ms | Final words | Memo words |",
        "|---|---|---:|---:|---:|---:|---:|",
    ))
    for lane in LANES:
        for condition in CONDITIONS:
            row = resources[lane][condition]
            lines.append("| " + " | ".join((
                lane,
                condition,
                fmt(row["calls"]),
                fmt(row["tokens"]),
                fmt(row["latency_ms"]),
                fmt(row["answer_words"]),
                fmt(row["memo_words"]),
            )) + " |")
    lines.extend((
        "",
        "## Integrity boundary",
        "",
        "The condition-profile occurrences come from different paired judging contexts and are descriptive only. The paired contrasts control the experiment conclusions.",
        "",
        "This run uses another draft sample for the same four questions. It does not establish transfer to new questions, automatic routing, or application readiness.",
        "",
    ))
    RESULTS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "specialists": len(specialist_records),
        "finals": len(final_records),
        "paired_judgments": len(pairs),
        "validation_errors": len(errors),
        "analysis": str(ANALYSIS_PATH.relative_to(ROOT)),
        "results": str(RESULTS_PATH.relative_to(ROOT)),
    }, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
