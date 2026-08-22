"""Analyze the higher-deliberation extension and its direct prior pairs."""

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
PREFIX = "focused-specialists-five-arm-high-effort-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("S0", "S1", "S2", "P", "C")

spec = importlib.util.spec_from_file_location("high_effort_parent_analyzer", PARENT_ANALYZER)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load parent analyzer")
A = importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)

A.HERE = HERE
A.FREEZE_PATH = HERE / "freeze-manifest-v1.json"
A.ANALYSIS_PATH = HERE / "analysis-v1.json"
A.RESULTS_PATH = HERE / "results-v1.md"
A.PREFIX = PREFIX
A.LANES = LANES


def effort_key(lane: str, matter: str, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r2:judge:NEW-PRIOR:{condition}"


def metric_delta(profiles: Mapping[str, Any]) -> dict[str, float]:
    return {
        metric: round(
            A.profile_metric(profiles["new"], metric)
            - A.profile_metric(profiles["prior"], metric),
            3,
        )
        for metric in A.METRICS
    }


def metric_means(rows: list[Mapping[str, Any]]) -> dict[str, float | None]:
    return {
        metric: A.mean(row["delta"][metric] for row in rows)
        for metric in A.METRICS
    }


def movement_table(title: str, rows: Mapping[str, Mapping[str, Any]]) -> list[str]:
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
    prior_analysis = json.loads((PARENT_DIR / "analysis-v1.json").read_text(encoding="utf-8"))
    errors: list[dict[str, str]] = []
    statuses: Counter[str] = Counter()
    rows: list[dict[str, Any]] = []

    for lane in LANES:
        state = A.terminal_manifest(HERE / f"effort-judge-manifest-{lane}-v1.jsonl")
        for block in frozen["schedule"]["blocks"]:
            matter = block["matter_id"]
            for condition in CONDITIONS:
                key = effort_key(lane, matter, condition)
                record = state.get(key)
                if not record:
                    errors.append({"cell_key": key, "error": "missing effort judge"})
                    continue
                statuses[str(record.get("status"))] += 1
                if record.get("status") != "complete":
                    errors.append({"cell_key": key, "error": f"status {record.get('status')}"})
                    continue
                profiles = record.get("profiles", {})
                if "new" not in profiles or "prior" not in profiles:
                    errors.append({"cell_key": key, "error": "paired profiles incomplete"})
                    continue
                rows.append({
                    "lane": lane,
                    "matter_id": matter,
                    "condition": condition,
                    "delta": metric_delta(profiles),
                    "profiles": profiles,
                    "mapping": record.get("mapping", {}),
                    "comparison": record.get("comparison", ""),
                    "artifact_dir": record.get("artifact_dir"),
                })

    by_model = {
        lane: metric_means([row for row in rows if row["lane"] == lane])
        for lane in LANES
    }
    by_condition = {
        condition: metric_means([row for row in rows if row["condition"] == condition])
        for condition in CONDITIONS
    }
    by_matter = {
        matter: metric_means([row for row in rows if row["matter_id"] == matter])
        for matter in frozen["matters"]
    }
    by_model_condition = {
        lane: {
            condition: metric_means([
                row for row in rows
                if row["lane"] == lane and row["condition"] == condition
            ])
            for condition in CONDITIONS
        }
        for lane in LANES
    }
    values = [row["delta"]["aggregate"] for row in rows]
    direct = {
        "rows": rows,
        "statuses": dict(statuses),
        "validation_errors": errors,
        "combined": metric_means(rows),
        "by_model": by_model,
        "by_condition": by_condition,
        "by_matter": by_matter,
        "by_model_condition": by_model_condition,
        "direction": {
            "positive": sum(value > 0 for value in values),
            "tie": sum(value == 0 for value in values),
            "negative": sum(value < 0 for value in values),
        },
    }

    contrast_movement: dict[str, dict[str, dict[str, float]]] = {}
    for lane in LANES:
        contrast_movement[lane] = {}
        for contrast in (item["id"] for item in frozen["contrasts"]):
            current = analysis["summary"]["by_model"][lane][contrast]
            prior = prior_analysis["summary"]["by_model"][lane][contrast]
            contrast_movement[lane][contrast] = {
                metric: round(float(current[metric]) - float(prior[metric]), 3)
                for metric in A.METRICS
                if current.get(metric) is not None and prior.get(metric) is not None
            }

    analysis["direct_new_minus_prior"] = direct
    analysis["within_contrast_change_from_prior"] = contrast_movement
    analysis["manual_review_status"] = "pending"
    A.ANALYSIS_PATH.write_text(json.dumps(analysis, indent=2) + "\n", encoding="utf-8")

    text = A.RESULTS_PATH.read_text(encoding="utf-8")
    text = text.replace(
        "# Focused Specialists Five-Arm Experiment, Version 1",
        "# Focused Specialists Five-Arm Higher-Deliberation Extension, Version 1",
    )
    lines = [
        text.rstrip(),
        "",
        "## Direct new-versus-prior movement",
        "",
        "These paired judgments compare each new answer with the exact prior answer. Positive values favor the new setting.",
        "",
        f"Completed direct pairs: `{len(rows)}/60`. Statuses: `{json.dumps(dict(statuses), sort_keys=True)}`. Validation errors: `{len(errors)}`.",
        "",
    ]
    lines.extend(movement_table("Combined", {"new-prior": direct["combined"]}))
    lines.extend(movement_table("By model", by_model))
    lines.extend(movement_table("By condition", by_condition))
    for lane in LANES:
        lines.extend(movement_table(f"{lane.title()} by condition", by_model_condition[lane]))
    lines.extend((
        "## Interpretation boundary",
        "",
        "Luna is the clean effort comparison. Gemini changes model version and effort. DeepSeek changes provider path and effort. Do not attribute Gemini or DeepSeek movement to effort alone.",
        "",
        f"Direct direction count: `{direct['direction']}`.",
        "",
    ))
    A.RESULTS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "within_pairs": analysis["paired_judgments"],
        "direct_pairs": len(rows),
        "direct_validation_errors": len(errors),
        "analysis": str(A.ANALYSIS_PATH.relative_to(ROOT)),
        "results": str(A.RESULTS_PATH.relative_to(ROOT)),
    }, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
