"""Analyze the official-DeepSeek max five-arm extension."""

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
PREFIX = "focused-specialists-five-arm-deepseek-max-v1"
LANE = "deepseek"
CONDITIONS = ("S0", "S1", "S2", "P", "C")

spec = importlib.util.spec_from_file_location("deepseek_max_parent_analyzer", PARENT_ANALYZER)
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


def effort_key(matter: str, condition: str) -> str:
    return f"{PREFIX}:{LANE}:{matter}:r2:judge:NEW-PRIOR:{condition}"


def metric_means(rows: list[Mapping[str, Any]]) -> dict[str, float | None]:
    return {
        metric: A.mean(row["delta"][metric] for row in rows)
        for metric in A.METRICS
    }


def main() -> None:
    A.main()
    frozen = json.loads(A.FREEZE_PATH.read_text(encoding="utf-8"))
    analysis = json.loads(A.ANALYSIS_PATH.read_text(encoding="utf-8"))
    state = A.terminal_manifest(HERE / "effort-judge-manifest-deepseek-v1.jsonl")
    statuses: Counter[str] = Counter()
    errors: list[dict[str, str]] = []
    rows: list[dict[str, Any]] = []
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for condition in CONDITIONS:
            key = effort_key(matter, condition)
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
                "lane": LANE,
                "matter_id": matter,
                "condition": condition,
                "delta": {
                    metric: round(
                        A.profile_metric(profiles["new"], metric)
                        - A.profile_metric(profiles["prior"], metric),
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
    direct = {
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
    analysis["direct_new_minus_prior"] = direct
    analysis["manual_review_status"] = "pending"
    A.ANALYSIS_PATH.write_text(json.dumps(analysis, indent=2) + "\n", encoding="utf-8")
    text = A.RESULTS_PATH.read_text(encoding="utf-8").replace(
        "# Focused Specialists Five-Arm Experiment, Version 1",
        "# Focused Specialists DeepSeek Max Extension, Version 1",
    )
    lines = [
        text.rstrip(),
        "",
        "## Direct new-versus-prior movement",
        "",
        "| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for label, row in {"combined": direct["combined"], **direct["by_condition"]}.items():
        lines.append("| " + " | ".join((
            label,
            *(A.fmt(row.get(metric)) for metric in A.METRICS),
        )) + " |")
    lines.extend((
        "",
        f"Completed direct pairs: `{len(rows)}/20`. Statuses: `{json.dumps(dict(statuses), sort_keys=True)}`. Validation errors: `{len(errors)}`.",
        "",
        "Provider and effort both changed. Do not attribute movement to effort alone.",
        "",
    ))
    A.RESULTS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "within_pairs": analysis["paired_judgments"],
        "direct_pairs": len(rows),
        "direct_validation_errors": len(errors),
    }, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
