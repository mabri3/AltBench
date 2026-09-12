#!/usr/bin/env python3
"""Diagnose the historical score dimensions of the frozen selector replay."""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

from prepare_v1 import HERE, ROOT, SOURCES, latest

DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)


def historical_judgments() -> dict[tuple[str, str | None, str, str], dict]:
    index = {}
    for experiment_name, pattern, lanes in SOURCES:
        repeats = ("2", "3") if experiment_name == "oracle-packet-candidate-repeat-v1" else (None,)
        for repeat in repeats:
            for lane in lanes:
                manifest = ROOT / "experiments" / experiment_name / pattern.format(lane=lane, repeat=repeat)
                for cell_key, row in latest(manifest).items():
                    if row.get("status") == "complete":
                        index[(experiment_name, repeat, lane, cell_key)] = row
    return index


def mean_or_none(values: list[float]) -> float | None:
    return round(mean(values), 3) if values else None


def main() -> None:
    schedule = json.loads((HERE / "schedule-v1.json").read_text(encoding="utf-8"))["cells"]
    selections = {row["cell_id"]: row for row in json.loads((HERE / "selector-results-v1.json").read_text(encoding="utf-8"))}
    judgments = historical_judgments()
    rows = []
    for cell in schedule:
        old = judgments[(cell["experiment"], cell["repeat"], cell["lane"], cell["historical_judge_cell"])]
        profiles = old["profiles"]
        winner = cell["historical_winner"]
        challenger = cell["historical_challenger"]
        selected = selections[cell["cell_id"]]["selected_configuration"]
        if selected not in (winner, challenger):
            raise RuntimeError(f"unexpected selector answer: {cell['cell_id']}")
        dimensions = {}
        for dimension in DIMENSIONS:
            best = float(profiles[winner]["dimensions"][dimension]["score"])
            other = float(profiles[challenger]["dimensions"][dimension]["score"])
            picked = float(profiles[selected]["dimensions"][dimension]["score"])
            dimensions[dimension] = {
                "historical_winner": best,
                "historical_challenger": other,
                "selected": picked,
                "regret": round(best - picked, 3),
                "winner_dimension_lead": round(best - other, 3),
                "selected_dimension_leader": "tie" if best == other else picked == max(best, other),
            }
        rows.append({
            "cell_id": cell["cell_id"], "experiment": cell["experiment"], "lane": cell["lane"],
            "correct_aggregate_selection": selections[cell["cell_id"]]["correct"],
            "historical_winner": winner, "historical_challenger": challenger, "selected": selected,
            "aggregate_gap": cell["historical_gap"], "dimensions": dimensions,
        })

    summaries = {}
    for dimension in DIMENSIONS:
        values = [row["dimensions"][dimension] for row in rows]
        non_tied = [value for value in values if value["selected_dimension_leader"] != "tie"]
        summaries[dimension] = {
            "historical_winner_mean": mean_or_none([value["historical_winner"] for value in values]),
            "historical_challenger_mean": mean_or_none([value["historical_challenger"] for value in values]),
            "selected_mean": mean_or_none([value["selected"] for value in values]),
            "mean_regret": mean_or_none([value["regret"] for value in values]),
            "total_regret": round(sum(value["regret"] for value in values), 3),
            "historical_winner_higher": sum(value["winner_dimension_lead"] > 0 for value in values),
            "historical_challenger_higher": sum(value["winner_dimension_lead"] < 0 for value in values),
            "dimension_ties": sum(value["winner_dimension_lead"] == 0 for value in values),
            "selector_matches_dimension_leader": sum(value["selected_dimension_leader"] is True for value in non_tied),
            "dimension_leader_comparisons": len(non_tied),
            "dimension_leader_match_rate": round(sum(value["selected_dimension_leader"] is True for value in non_tied) / len(non_tied), 4) if non_tied else None,
        }

    errors = [row for row in rows if not row["correct_aggregate_selection"]]
    error_dimension_losses = {
        dimension: {
            "n": len(errors),
            "mean_loss": mean_or_none([row["dimensions"][dimension]["regret"] for row in errors]),
            "total_loss": round(sum(row["dimensions"][dimension]["regret"] for row in errors), 3),
            "historical_winner_higher": sum(row["dimensions"][dimension]["winner_dimension_lead"] > 0 for row in errors),
            "challenger_higher": sum(row["dimensions"][dimension]["winner_dimension_lead"] < 0 for row in errors),
            "ties": sum(row["dimensions"][dimension]["winner_dimension_lead"] == 0 for row in errors),
        }
        for dimension in DIMENSIONS
    }
    by_experiment = {}
    for experiment in sorted({row["experiment"] for row in rows}):
        subset = [row for row in rows if row["experiment"] == experiment]
        by_experiment[experiment] = {
            dimension: {
                "selected_mean": mean_or_none([row["dimensions"][dimension]["selected"] for row in subset]),
                "mean_regret": mean_or_none([row["dimensions"][dimension]["regret"] for row in subset]),
            }
            for dimension in DIMENSIONS
        }
    output = {
        "schema_version": 1,
        "scope": "56 frozen top-two primary-Sol-Medium pairs; no new model calls",
        "dimension_summary": summaries,
        "selection_error_dimension_losses": error_dimension_losses,
        "by_experiment": by_experiment,
        "rows": rows,
    }
    (HERE / "dimension-analysis-v1.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"dimension_summary": summaries, "selection_error_dimension_losses": error_dimension_losses}, indent=2))


if __name__ == "__main__":
    main()
