"""Analyze the corrected Gemini 3.7 Flash High five-arm lane."""

from __future__ import annotations

import importlib.util
import json
from collections import Counter
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT_DIR = ROOT / "experiments" / "focused-specialists-five-arm-v1"
PARENT_ANALYZER = PARENT_DIR / "analyze_five_arm_v1.py"
PREFIX = "focused-specialists-five-arm-gemini-37-high-v1"
LANE = "gemini"
CONDITIONS = ("S0", "S1", "S2", "P", "C")

spec = importlib.util.spec_from_file_location("gemini_37_high_parent_analyzer", PARENT_ANALYZER)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load parent analyzer")
A = importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)
A.HERE = HERE
A.FREEZE_PATH = HERE / "freeze-manifest-v1.json"
A.ANALYSIS_PATH = HERE / "analysis-v1.json"
A.RESULTS_PATH = HERE / "results-v1.md"
A.PREFIX = PREFIX
A.LANES = (LANE,)


def pair_key(matter: str, condition: str, reference: str) -> str:
    return f"{PREFIX}:{LANE}:{matter}:r2:judge:NEW-{reference.upper()}:{condition}"


def metric_means(rows: list[Mapping[str, Any]]) -> dict[str, float | None]:
    return {
        metric: A.mean(row["delta"][metric] for row in rows)
        for metric in A.METRICS
    }


def analyze_pairs(reference: str, frozen: Mapping[str, Any]) -> dict[str, Any]:
    state = A.terminal_manifest(HERE / f"{reference}-judge-manifest-gemini-v1.jsonl")
    statuses: Counter[str] = Counter()
    errors: list[dict[str, str]] = []
    rows: list[dict[str, Any]] = []
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for condition in CONDITIONS:
            key = pair_key(matter, condition, reference)
            record = state.get(key)
            if not record:
                errors.append({"cell_key": key, "error": "missing pair judge"})
                continue
            statuses[str(record.get("status"))] += 1
            if record.get("status") != "complete":
                errors.append({"cell_key": key, "error": f"status {record.get('status')}"})
                continue
            profiles = record.get("profiles", {})
            if "new" not in profiles or "reference" not in profiles:
                errors.append({"cell_key": key, "error": "paired profiles incomplete"})
                continue
            rows.append({
                "lane": LANE,
                "matter_id": matter,
                "condition": condition,
                "reference": reference,
                "delta": {
                    metric: round(
                        A.profile_metric(profiles["new"], metric)
                        - A.profile_metric(profiles["reference"], metric),
                        3,
                    )
                    for metric in A.METRICS
                },
                "profiles": profiles,
                "mapping": record.get("mapping", {}),
                "comparison": record.get("comparison", ""),
                "artifact_dir": record.get("artifact_dir"),
            })
    values = [row["delta"]["aggregate"] for row in rows]
    return {
        "rows": rows,
        "statuses": dict(statuses),
        "validation_errors": errors,
        "combined": metric_means(rows),
        "by_condition": {
            condition: metric_means([row for row in rows if row["condition"] == condition])
            for condition in CONDITIONS
        },
        "by_matter": {
            matter: metric_means([row for row in rows if row["matter_id"] == matter])
            for matter in frozen["matters"]
        },
        "direction": {
            "positive": sum(value > 0 for value in values),
            "tie": sum(value == 0 for value in values),
            "negative": sum(value < 0 for value in values),
        },
    }


def table(title: str, rows: Mapping[str, Mapping[str, Any]]) -> list[str]:
    lines = [
        f"### {title}",
        "",
        "| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for label, row in rows.items():
        lines.append("| " + " | ".join((
            label,
            *(A.fmt(row.get(metric)) for metric in A.METRICS),
        )) + " |")
    lines.append("")
    return lines


def main() -> None:
    A.main()
    frozen = json.loads(A.FREEZE_PATH.read_text(encoding="utf-8"))
    analysis = json.loads(A.ANALYSIS_PATH.read_text(encoding="utf-8"))
    medium = analyze_pairs("medium", frozen)
    mistaken = analyze_pairs("mistaken", frozen)
    errors = [*medium["validation_errors"], *mistaken["validation_errors"]]
    analysis["direct_new_minus_medium"] = medium
    analysis["direct_new_minus_mistaken_36_high"] = mistaken
    analysis["manual_review_status"] = "pending"
    A.ANALYSIS_PATH.write_text(json.dumps(analysis, indent=2) + "\n", encoding="utf-8")

    text = A.RESULTS_PATH.read_text(encoding="utf-8").replace(
        "# Focused Specialists Five-Arm Experiment, Version 1",
        "# Gemini 3.7 Flash High Five-Arm Correction, Version 1",
    )
    lines = [
        text.rstrip(),
        "",
        "## Direct corrected-model comparisons",
        "",
        "Positive values favor Gemini 3.7 Flash High.",
        "",
    ]
    lines.extend(table("3.7 High minus 3.7 Medium", {
        "combined": medium["combined"], **medium["by_condition"]
    }))
    lines.extend(table("3.7 High minus mistaken 3.6 High", {
        "combined": mistaken["combined"], **mistaken["by_condition"]
    }))
    lines.extend((
        f"Completed medium pairs: `{len(medium['rows'])}/20`. Direction: `{medium['direction']}`.",
        "",
        f"Completed mistaken-run pairs: `{len(mistaken['rows'])}/20`. Direction: `{mistaken['direction']}`.",
        "",
        f"Validation errors: `{len(errors)}`.",
        "",
        "Manual legal and behavioral review is pending.",
        "",
    ))
    A.RESULTS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "within_pairs": analysis["paired_judgments"],
        "medium_pairs": len(medium["rows"]),
        "mistaken_pairs": len(mistaken["rows"]),
        "validation_errors": len(errors),
    }, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
