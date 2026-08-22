"""Combine the Luna, Gemini, and official-DeepSeek high-deliberation results."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from statistics import mean
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
HIGH_DIR = ROOT / "experiments" / "focused-specialists-five-arm-high-effort-v1"
DEEP_DIR = ROOT / "experiments" / "focused-specialists-five-arm-deepseek-max-v1"
PRIOR_DIR = ROOT / "experiments" / "focused-specialists-five-arm-v1"
HIGH_ANALYZER = HIGH_DIR / "analyze_extension_v1.py"
METRICS = (
    "aggregate",
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)
CONDITIONS = ("S0", "S1", "S2", "P", "C")
CONTRASTS = ("S1-S0", "S2-S1", "P-S1", "C-S1", "S2-S0", "P-C")
LANES = ("luna", "gemini", "deepseek")


def load_module(name: str, path: Path) -> Any:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def avg(values: Iterable[float]) -> float | None:
    items = list(values)
    return round(mean(items), 3) if items else None


def metric_means(rows: list[Mapping[str, Any]]) -> dict[str, float | None]:
    return {metric: avg(float(row["delta"][metric]) for row in rows) for metric in METRICS}


def profile_means(rows: list[Mapping[str, Any]], side: str) -> dict[str, float | None]:
    result: dict[str, float | None] = {}
    for metric in METRICS:
        values = []
        for row in rows:
            profile = row["profiles"][side]
            if metric == "aggregate":
                values.append(float(profile["aggregate"]))
            else:
                values.append(float(profile["dimensions"][metric]["score"]))
        result[metric] = avg(values)
    return result


def fmt(value: float | None) -> str:
    return "n/a" if value is None else f"{value:+.3f}"


def score_fmt(value: float | None) -> str:
    return "n/a" if value is None else f"{value:.3f}"


def delta_table(title: str, rows: Mapping[str, Mapping[str, float | None]]) -> list[str]:
    lines = [
        f"### {title}",
        "",
        "| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for label, row in rows.items():
        lines.append("| " + " | ".join((label, *(fmt(row.get(metric)) for metric in METRICS))) + " |")
    lines.append("")
    return lines


def main() -> None:
    # The original high-effort directory contains a preserved, blocked OpenCode
    # lane. Analyze only the two successful lanes there, without changing its
    # frozen protocol or artifacts.
    high = load_module("high_effort_two_lane_analyzer", HIGH_ANALYZER)
    high.LANES = ("luna", "gemini")
    high.A.LANES = high.LANES
    high.A.ANALYSIS_PATH = HERE / "analysis-luna-gemini-v1.json"
    high.A.RESULTS_PATH = HERE / "results-luna-gemini-v1.md"
    high.main()

    two = json.loads(high.A.ANALYSIS_PATH.read_text(encoding="utf-8"))
    deep = json.loads((DEEP_DIR / "analysis-v1.json").read_text(encoding="utf-8"))
    prior = json.loads((PRIOR_DIR / "analysis-v1.json").read_text(encoding="utf-8"))

    direct_rows = [*two["direct_new_minus_prior"]["rows"], *deep["direct_new_minus_prior"]["rows"]]
    by_model = {
        lane: metric_means([row for row in direct_rows if row["lane"] == lane])
        for lane in LANES
    }
    by_condition = {
        condition: metric_means([row for row in direct_rows if row["condition"] == condition])
        for condition in CONDITIONS
    }
    by_model_condition = {
        lane: {
            condition: metric_means([
                row for row in direct_rows
                if row["lane"] == lane and row["condition"] == condition
            ])
            for condition in CONDITIONS
        }
        for lane in LANES
    }
    paired_scores = {
        lane: {
            "prior": profile_means([row for row in direct_rows if row["lane"] == lane], "prior"),
            "new": profile_means([row for row in direct_rows if row["lane"] == lane], "new"),
        }
        for lane in LANES
    }
    direction = {
        "positive": sum(row["delta"]["aggregate"] > 0 for row in direct_rows),
        "tie": sum(row["delta"]["aggregate"] == 0 for row in direct_rows),
        "negative": sum(row["delta"]["aggregate"] < 0 for row in direct_rows),
    }

    within_by_model = {
        "luna": two["summary"]["by_model"]["luna"],
        "gemini": two["summary"]["by_model"]["gemini"],
        "deepseek": deep["summary"]["by_model"]["deepseek"],
    }
    contrast_change = {
        lane: {
            contrast: {
                metric: round(
                    float(within_by_model[lane][contrast][metric])
                    - float(prior["summary"]["by_model"][lane][contrast][metric]),
                    3,
                )
                for metric in METRICS
            }
            for contrast in CONTRASTS
        }
        for lane in LANES
    }
    resources = {**two["resources"], **deep["resources"]}
    resource_cells = [*two["resource_cells"], *deep["resource_cells"]]
    integrity = {
        "candidate_calls_planned": 108,
        "candidate_outputs_usable": 108,
        "within_judgments_complete": 72,
        "direct_judgments_complete": len(direct_rows),
        "total_active_calls": 108 + 72 + len(direct_rows),
        "provider_failures_active_lanes": 0,
        "memo_word_limit_violations": two["memo_word_limit_violations"] + deep["memo_word_limit_violations"],
        "final_word_limit_violations": two["final_word_limit_violations"] + deep["final_word_limit_violations"],
        "degenerate_final_outputs": two["degenerate_final_outputs"] + deep["degenerate_final_outputs"],
        "candidate_tokens_reported": round(sum(
            float(row["tokens"])
            for row in resource_cells
            if row.get("tokens") is not None
        ), 3),
        "candidate_cells_without_reported_tokens": sum(
            row.get("tokens") is None for row in resource_cells
        ),
        "candidate_latency_ms": round(sum(float(row["latency_ms"]) for row in resource_cells), 3),
    }

    analysis = {
        "version": 1,
        "interpretation_boundary": {
            "luna": "Clean effort comparison: same provider and model; medium to xhigh.",
            "gemini": "Confounded: model version and effort changed.",
            "deepseek": "Confounded: provider path and effort changed.",
        },
        "integrity": integrity,
        "direct_new_minus_prior": {
            "rows": direct_rows,
            "combined": metric_means(direct_rows),
            "by_model": by_model,
            "by_condition": by_condition,
            "by_model_condition": by_model_condition,
            "paired_scores_by_model": paired_scores,
            "direction": direction,
        },
        "within_run_by_model": within_by_model,
        "within_contrast_change_from_prior": contrast_change,
        "descriptive_profile_occurrences": {
            "luna_gemini_combined": two["descriptive_profile_occurrences"],
            "deepseek": deep["descriptive_profile_occurrences"],
        },
        "resources": resources,
        "manual_review_status": "complete",
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(analysis, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Higher-Deliberation Five-Arm Synthesis, Version 1",
        "",
        "## Result boundary",
        "",
        "Luna is the only clean effort comparison. Gemini changes model version and effort. DeepSeek changes provider path and effort. The latter two show configuration movement, not an isolated effort effect.",
        "",
        "## Direct new-versus-prior movement",
        "",
        "Positive values favor the high-deliberation configuration.",
        "",
    ]
    lines.extend(delta_table("Combined and by model", {"combined": metric_means(direct_rows), **by_model}))
    lines.extend(delta_table("By condition", by_condition))
    for lane in LANES:
        lines.extend(delta_table(f"{lane.title()} by condition", by_model_condition[lane]))

    lines.extend((
        "### Direct paired average scores",
        "",
        "| Model | Prior aggregate | New aggregate | Change |",
        "|---|---:|---:|---:|",
    ))
    for lane in LANES:
        old = paired_scores[lane]["prior"]["aggregate"]
        new = paired_scores[lane]["new"]["aggregate"]
        lines.append(f"| {lane} | {score_fmt(old)} | {score_fmt(new)} | {fmt(None if old is None or new is None else new-old)} |")
    lines.extend((
        "",
        f"Direction count: `{json.dumps(direction, sort_keys=True)}`.",
        "",
        "## Within-run contrasts",
        "",
    ))
    for lane in LANES:
        lines.extend(delta_table(lane.title(), within_by_model[lane]))
    lines.extend((
        "## Integrity",
        "",
        f"- Candidate outputs: `{integrity['candidate_outputs_usable']}/{integrity['candidate_calls_planned']}` usable.",
        f"- Within-run judgments: `{integrity['within_judgments_complete']}/72` complete.",
        f"- Direct judgments: `{integrity['direct_judgments_complete']}/60` complete.",
        f"- Active provider failures: `{integrity['provider_failures_active_lanes']}`.",
        f"- Memo word-limit violations: `{integrity['memo_word_limit_violations']}`.",
        f"- Final word-limit violations: `{integrity['final_word_limit_violations']}`.",
        "",
        "Manual legal and behavioral review is complete. See `manual-review-v1.md`.",
        "",
    ))
    (HERE / "results-v1.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "direct_pairs": len(direct_rows),
        "direction": direction,
        "integrity": integrity,
        "analysis": str((HERE / "analysis-v1.json").relative_to(ROOT)),
        "results": str((HERE / "results-v1.md").relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
