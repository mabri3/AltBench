"""Analyze the frozen hidden-worksheet judge-only replay."""

from __future__ import annotations

import argparse
import json
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "experiments" / "reg-b-casebook"
INPUT_PATH = OUT_DIR / "worksheet-hidden-inputs-v1.json"
DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)


def terminal_manifest(path: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    if not path.exists():
        return result
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            result[row["cell_key"]] = row
    return result


def mean(values: Iterable[float]) -> float:
    data = list(values)
    return round(statistics.mean(data), 3) if data else float("nan")


def metrics(profile: dict[str, Any]) -> dict[str, float]:
    result = {"aggregate": float(profile["aggregate"])}
    result.update({name: float(profile["dimensions"][name]["score"]) for name in DIMENSIONS})
    return result


def summarize(records: list[dict[str, Any]]) -> dict[str, Any]:
    names = ("aggregate",) + DIMENSIONS
    grouped_model: dict[str, list[dict[str, Any]]] = defaultdict(list)
    grouped_question: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in records:
        grouped_model[row["lane"]].append(row)
        grouped_question[row["question_id"]].append(row)

    def group_summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
        output: dict[str, Any] = {"pair_count": len(rows)}
        for treatment in ("control", "hidden"):
            output[treatment] = {
                name: mean(metrics(row["profiles"][treatment])[name] for row in rows)
                for name in names
            }
        output["hidden_minus_control"] = {
            name: round(output["hidden"][name] - output["control"][name], 3)
            for name in names
        }
        return output

    model = {key: group_summary(rows) for key, rows in grouped_model.items()}
    question_observation_weighted = {
        key: group_summary(rows) for key, rows in grouped_question.items()
    }
    equal_model: dict[str, Any] = {}
    for treatment in ("control", "hidden"):
        equal_model[treatment] = {
            name: mean(model[lane][treatment][name] for lane in ("luna", "gemini", "deepseek"))
            for name in names
        }
    equal_model["hidden_minus_control"] = {
        name: round(equal_model["hidden"][name] - equal_model["control"][name], 3)
        for name in names
    }
    question_equal_model: dict[str, Any] = {}
    for question in ("H2", "H5", "H6"):
        lane_groups = []
        for lane in ("luna", "gemini", "deepseek"):
            rows = [
                row for row in records
                if row["lane"] == lane and row["question_id"] == question
            ]
            if rows:
                lane_groups.append(group_summary(rows))
        q: dict[str, Any] = {"model_count": len(lane_groups)}
        for treatment in ("control", "hidden"):
            q[treatment] = {
                name: mean(group[treatment][name] for group in lane_groups)
                for name in names
            }
        q["hidden_minus_control"] = {
            name: round(q["hidden"][name] - q["control"][name], 3)
            for name in names
        }
        question_equal_model[question] = q
    return {
        "model": model,
        "equal_model": equal_model,
        "question_equal_model": question_equal_model,
        "question_observation_weighted": question_observation_weighted,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", default=str(OUT_DIR / "worksheet-hidden-analysis-v1.json")
    )
    args = parser.parse_args()
    inputs = json.loads(INPUT_PATH.read_text(encoding="utf-8"))
    manifests: dict[str, dict[str, Any]] = {}
    for lane in ("luna", "gemini", "deepseek"):
        manifests.update(terminal_manifest(
            OUT_DIR / f"worksheet-hidden-manifest-{lane}-v1.jsonl"
        ))
    errors = []
    records = []
    for cell in inputs["cells"]:
        result = manifests.get(cell["cell_key"])
        if not result or result.get("status") != "complete":
            errors.append({"cell_key": cell["cell_key"], "result": result})
            continue
        records.append({
            **result,
            "worksheet_full_words": cell["worksheet_full_words"],
            "hidden_words": cell["hidden_words"],
            "removed_words": cell["worksheet_full_words"] - cell["hidden_words"],
            "extraction": cell["extraction"],
        })
    output = {
        "version": "worksheet-hidden-analysis-v1",
        "expected_pairs": inputs["cell_count"],
        "complete_pairs": len(records),
        "errors": errors,
        "summary": summarize(records) if records else {},
        "resources": {
            "mean_judge_latency_ms": mean(
                row["judge_latency_ms"] for row in records
                if isinstance(row.get("judge_latency_ms"), (int, float))
            ),
            "total_judge_latency_ms": round(sum(
                row["judge_latency_ms"] for row in records
                if isinstance(row.get("judge_latency_ms"), (int, float))
            ), 3),
            "mean_removed_words_all": mean(row["removed_words"] for row in records),
            "mean_removed_words_luna": mean(
                row["removed_words"] for row in records if row["lane"] == "luna"
            ),
            "mean_removed_words_gemini": mean(
                row["removed_words"] for row in records if row["lane"] == "gemini"
            ),
            "mean_removed_words_deepseek": mean(
                row["removed_words"] for row in records if row["lane"] == "deepseek"
            ),
        },
        "records": records,
    }
    Path(args.output).write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
