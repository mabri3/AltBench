"""Validate and summarize the frozen Joint Credit v1 experiment."""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
PACKET_DIR = ROOT / "experiments" / "joint-credit-packet"
FREEZE_PATH = PACKET_DIR / "freeze-manifest-v1.json"
ANALYSIS_PATH = PACKET_DIR / "joint-credit-full-analysis-v1.json"
RESULTS_PATH = PACKET_DIR / "joint-credit-full-results-v1.md"
PREFIX = "joint-credit-full-v1"
LANES = ("luna", "gemini", "deepseek")
DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)
METRICS = ("aggregate",) + DIMENSIONS
CONTRASTS = (
    ("B-A", "B", "A"),
    ("C-A", "C", "A"),
    ("D-B", "D", "B"),
    ("D-C", "D", "C"),
    ("D-A", "D", "A"),
)


def mean(values: Iterable[float | None]) -> float | None:
    data = [
        float(value) for value in values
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


def candidate_key(lane: str, matter: str, repetition: int, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r{repetition}:{condition}"


def judge_key(lane: str, matter: str, repetition: int, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r{repetition}:judge:{contrast}"


def profile_metric(profile: Mapping[str, Any], name: str) -> float:
    if name == "aggregate":
        return float(profile["aggregate"])
    return float(profile["dimensions"][name]["score"])


def call_metric(record: Mapping[str, Any], name: str) -> float | None:
    metrics = record.get("metrics", {})
    aliases = {
        "tokens": "total_tokens",
        "input_tokens": "input_tokens",
        "output_tokens": "output_tokens",
        "latency_ms": "latency_ms",
        "cost_usd": "cost_usd",
    }
    value = metrics.get(aliases[name])
    return (
        float(value)
        if isinstance(value, (int, float)) and not isinstance(value, bool)
        else None
    )


def add_values(*values: float | None) -> float | None:
    if any(value is None for value in values):
        return None
    return round(sum(float(value) for value in values if value is not None), 3)


def resource_row(
    condition: str,
    record: Mapping[str, Any],
    state: Mapping[str, Mapping[str, Any]],
) -> dict[str, float | int | None]:
    calls = [record]
    if condition in {"C", "D"}:
        draft_condition = "A" if condition == "C" else "B"
        draft_key = candidate_key(
            str(record["lane"]),
            str(record["matter_id"]),
            int(record["repetition"]),
            draft_condition,
        )
        draft = state.get(draft_key)
        if draft:
            calls.insert(0, draft)
    output: dict[str, float | int | None] = {
        "calls": len(calls),
        "answer_words": int(record.get("answer_words", 0)),
    }
    for name in ("tokens", "input_tokens", "output_tokens", "latency_ms", "cost_usd"):
        output[name] = add_values(*(call_metric(call, name) for call in calls))
    return output


def fmt(value: Any) -> str:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return f"{float(value):.3f}"
    return "n/a"


def at_least(value: Any, threshold: float) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and float(value) >= threshold
    )


def greater_than(value: Any, threshold: float) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and float(value) > threshold
    )


def contrast_table(title: str, summary: Mapping[str, Any]) -> list[str]:
    lines = [
        f"### {title}",
        "",
        "| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for contrast, _, _ in CONTRASTS:
        row = summary.get(contrast, {})
        lines.append(
            "| " + " | ".join((
                contrast,
                fmt(row.get("aggregate")),
                fmt(row.get("legal_accuracy")),
                fmt(row.get("material_issue_coverage")),
                fmt(row.get("practical_usefulness_actionability")),
                fmt(row.get("source_support_traceability")),
                fmt(row.get("communication_quality")),
            )) + " |"
        )
    lines.append("")
    return lines


def main() -> None:
    frozen = json.loads(FREEZE_PATH.read_text(encoding="utf-8"))
    candidate_state = {
        lane: terminal_manifest(PACKET_DIR / f"joint-credit-full-manifest-{lane}-v1.jsonl")
        for lane in LANES
    }
    judge_state = {
        lane: terminal_manifest(PACKET_DIR / f"joint-credit-full-judge-manifest-{lane}-v1.jsonl")
        for lane in LANES
    }
    validation_errors: list[dict[str, Any]] = []
    candidate_statuses: Counter[str] = Counter()
    judge_statuses: Counter[str] = Counter()
    candidate_records: list[dict[str, Any]] = []
    judge_rows: list[dict[str, Any]] = []

    for lane in LANES:
        for block in frozen["schedule"]["candidate_blocks"]:
            matter = block["matter_id"]
            repetition = int(block["repetition"])
            for condition in ("A", "B", "C", "D"):
                key = candidate_key(lane, matter, repetition, condition)
                record = candidate_state[lane].get(key)
                if record is None:
                    validation_errors.append({"cell_key": key, "error": "missing candidate"})
                    continue
                candidate_statuses[str(record.get("status"))] += 1
                candidate_records.append(record)
                if condition in {"C", "D"} and record.get("status") == "answered":
                    draft_condition = "A" if condition == "C" else "B"
                    draft = candidate_state[lane].get(
                        candidate_key(lane, matter, repetition, draft_condition)
                    )
                    if not draft or record.get("draft_sha256") != draft.get("answer_sha256"):
                        validation_errors.append({
                            "cell_key": key,
                            "error": "revision does not match frozen draft",
                        })
            for contrast, numerator, denominator in CONTRASTS:
                key = judge_key(lane, matter, repetition, contrast)
                record = judge_state[lane].get(key)
                if record is None:
                    validation_errors.append({"cell_key": key, "error": "missing judge"})
                    continue
                judge_statuses[str(record.get("status"))] += 1
                if record.get("status") != "complete":
                    validation_errors.append({
                        "cell_key": key,
                        "error": f"judge status {record.get('status')}",
                    })
                    continue
                profiles = record.get("profiles", {})
                if numerator not in profiles or denominator not in profiles:
                    validation_errors.append({
                        "cell_key": key,
                        "error": "paired profiles are incomplete",
                    })
                    continue
                deltas = {
                    metric: round(
                        profile_metric(profiles[numerator], metric)
                        - profile_metric(profiles[denominator], metric),
                        3,
                    )
                    for metric in METRICS
                }
                judge_rows.append({
                    "lane": lane,
                    "matter_id": matter,
                    "repetition": repetition,
                    "contrast": contrast,
                    "numerator": numerator,
                    "denominator": denominator,
                    "numerator_profile": profiles[numerator],
                    "denominator_profile": profiles[denominator],
                    "delta": deltas,
                    "comparison": record.get("comparison", ""),
                    "findings": {
                        numerator: profiles[numerator].get("findings", []),
                        denominator: profiles[denominator].get("findings", []),
                    },
                    "artifact_dir": record.get("artifact_dir"),
                })

    by_lane: dict[str, dict[str, dict[str, float | None]]] = {}
    for lane in LANES:
        by_lane[lane] = {}
        for contrast, _, _ in CONTRASTS:
            selected = [
                row for row in judge_rows
                if row["lane"] == lane and row["contrast"] == contrast
            ]
            by_lane[lane][contrast] = {
                metric: mean(row["delta"][metric] for row in selected)
                for metric in METRICS
            }

    combined: dict[str, dict[str, float | None]] = {}
    for contrast, _, _ in CONTRASTS:
        selected = [row for row in judge_rows if row["contrast"] == contrast]
        combined[contrast] = {
            metric: mean(row["delta"][metric] for row in selected)
            for metric in METRICS
        }

    by_matter: dict[str, dict[str, dict[str, dict[str, float | None]]]] = {}
    for lane in (*LANES, "combined"):
        by_matter[lane] = {}
        for matter in frozen["matters"]:
            by_matter[lane][matter] = {}
            for contrast, _, _ in CONTRASTS:
                selected = [
                    row for row in judge_rows
                    if row["matter_id"] == matter
                    and row["contrast"] == contrast
                    and (lane == "combined" or row["lane"] == lane)
                ]
                by_matter[lane][matter][contrast] = {
                    metric: mean(row["delta"][metric] for row in selected)
                    for metric in METRICS
                }

    interactions: dict[str, dict[str, float | None]] = {}
    for lane in (*LANES, "combined"):
        source = combined if lane == "combined" else by_lane[lane]
        interactions[lane] = {
            metric: (
                round(float(source["D-C"][metric]) - float(source["B-A"][metric]), 3)
                if source["D-C"][metric] is not None and source["B-A"][metric] is not None
                else None
            )
            for metric in METRICS
        }

    resource_cells: list[dict[str, Any]] = []
    for record in candidate_records:
        if record.get("status") != "answered":
            continue
        condition = str(record["condition"])
        resource_cells.append({
            "lane": record["lane"],
            "matter_id": record["matter_id"],
            "repetition": record["repetition"],
            "condition": condition,
            **resource_row(condition, record, candidate_state[str(record["lane"])]),
        })
    resources: dict[str, dict[str, dict[str, float | None]]] = {}
    for lane in LANES:
        resources[lane] = {}
        for condition in ("A", "B", "C", "D"):
            selected = [
                row for row in resource_cells
                if row["lane"] == lane and row["condition"] == condition
            ]
            resources[lane][condition] = {
                name: mean(row[name] for row in selected)
                for name in (
                    "calls", "tokens", "input_tokens", "output_tokens",
                    "latency_ms", "cost_usd", "answer_words",
                )
            }

    d_a = combined.get("D-A", {})
    d_b = combined.get("D-B", {})
    d_c = combined.get("D-C", {})
    matter_positive = sum(
        (by_matter["combined"][matter]["D-A"]["aggregate"] or 0) > 0
        for matter in frozen["matters"]
    )
    model_positive = sum(
        (by_lane[lane]["D-A"]["aggregate"] or 0) > 0 for lane in LANES
    )
    quantitative_screen = {
        "d_minus_a_aggregate_at_least_3": at_least(d_a.get("aggregate"), 3),
        "d_minus_a_coverage_at_least_5": at_least(d_a.get("material_issue_coverage"), 5),
        "d_minus_b_aggregate_at_least_2": at_least(d_b.get("aggregate"), 2),
        "d_minus_b_coverage_at_least_3": at_least(d_b.get("material_issue_coverage"), 3),
        "d_minus_c_aggregate_positive": greater_than(d_c.get("aggregate"), 0),
        "d_minus_c_accuracy_nonnegative": at_least(d_c.get("legal_accuracy"), 0),
        "d_minus_a_positive_at_least_3_of_4_matters": matter_positive >= 3,
        "d_minus_a_positive_at_least_2_of_3_models": model_positive >= 2,
        "d_minus_a_communication_at_least_minus_1": at_least(
            d_a.get("communication_quality"), -1
        ),
    }

    repeated_findings = Counter()
    for row in judge_rows:
        for condition, findings in row["findings"].items():
            for finding in findings:
                normalized = " ".join(str(finding).casefold().split())
                if normalized:
                    repeated_findings[(condition, normalized)] += 1
    common_findings = [
        {"condition": condition, "finding": finding, "count": count}
        for (condition, finding), count in repeated_findings.most_common(30)
        if count > 1
    ]

    output = {
        "version": PREFIX,
        "expected_candidate_calls": 96,
        "expected_judge_calls": 120,
        "candidate_terminal_records": len(candidate_records),
        "judge_terminal_records": sum(judge_statuses.values()),
        "paired_judgments": len(judge_rows),
        "candidate_statuses": dict(candidate_statuses),
        "judge_statuses": dict(judge_statuses),
        "validation_errors": validation_errors,
        "summary": {
            "by_model": by_lane,
            "combined_equal_model": combined,
            "by_matter": by_matter,
            "interaction": interactions,
        },
        "quantitative_screen": quantitative_screen,
        "quantitative_screen_pass": bool(quantitative_screen) and all(quantitative_screen.values()),
        "manual_screen_status": "pending manual answer review",
        "resources": resources,
        "common_judge_findings": common_findings,
        "pairs": judge_rows,
        "resource_cells": resource_cells,
    }
    ANALYSIS_PATH.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Joint-Credit Full-Packet Experiment, Version 1",
        "",
        "Status: automated run and paired analysis complete; manual legal review pending",
        "",
        "## Completion",
        "",
        f"- Candidate terminal records: `{len(candidate_records)}/96`.",
        f"- Paired Sol judgments: `{len(judge_rows)}/120`.",
        f"- Candidate statuses: `{json.dumps(dict(candidate_statuses), sort_keys=True)}`.",
        f"- Judge statuses: `{json.dumps(dict(judge_statuses), sort_keys=True)}`.",
        f"- Validation errors: `{len(validation_errors)}`.",
        "",
        "All deltas below are numerator minus denominator from the same fresh blinded pair.",
        "",
    ]
    for lane, title in (
        ("luna", "Luna"),
        ("gemini", "Gemini"),
        ("deepseek", "DeepSeek"),
    ):
        lines.extend(contrast_table(title, by_lane[lane]))
    lines.extend(contrast_table("Combined equal-model result", combined))
    lines.extend((
        "## Interaction",
        "",
        "The interaction is `(D − C) − (B − A)`.",
        "",
        "| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ))
    for lane, title in (
        ("luna", "Luna"),
        ("gemini", "Gemini"),
        ("deepseek", "DeepSeek"),
        ("combined", "Combined"),
    ):
        row = interactions[lane]
        lines.append(
            "| " + " | ".join((title, *(fmt(row[metric]) for metric in METRICS))) + " |"
        )
    lines.extend(("", "## Quantitative advancement screen", ""))
    for name, passed in quantitative_screen.items():
        lines.append(f"- `{'PASS' if passed else 'FAIL'}` — {name}.")
    lines.extend((
        "",
        "The repeated-error, private-checklist, and proportional-review-burden gates require manual review.",
        "",
        "## Mean candidate resources per answer path",
        "",
        "| Model | Condition | Calls | Tokens | Latency ms | Answer words | Cost USD |",
        "|---|---|---:|---:|---:|---:|---:|",
    ))
    for lane in LANES:
        for condition in ("A", "B", "C", "D"):
            row = resources[lane][condition]
            lines.append(
                "| " + " | ".join((
                    lane,
                    condition,
                    fmt(row["calls"]),
                    fmt(row["tokens"]),
                    fmt(row["latency_ms"]),
                    fmt(row["answer_words"]),
                    fmt(row["cost_usd"]),
                )) + " |"
            )
    lines.extend((
        "",
        "## Integrity boundary",
        "",
        "The automated result does not replace lawyer review. It does not establish complete Regulation B, FCRA, Regulation V, privacy, state-law, or circuit-law coverage.",
        "",
    ))
    RESULTS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "candidate_records": len(candidate_records),
        "paired_judgments": len(judge_rows),
        "validation_errors": len(validation_errors),
        "quantitative_screen_pass": output["quantitative_screen_pass"],
        "analysis": str(ANALYSIS_PATH.relative_to(ROOT)),
        "results": str(RESULTS_PATH.relative_to(ROOT)),
    }, indent=2))
    if validation_errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
