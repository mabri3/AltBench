"""Analyze the frozen single-call hidden work-record smoke test."""

from __future__ import annotations

import argparse
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "experiments" / "reg-b-casebook"
DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)
METRICS = ("aggregate",) + DIMENSIONS


def mean(values: Iterable[float]) -> float | None:
    data = [value for value in values if isinstance(value, (int, float)) and math.isfinite(value)]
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


def profile_metrics(profile: MappingLike) -> dict[str, float]:
    result = {"aggregate": float(profile["aggregate"])}
    result.update({
        name: float(profile["dimensions"][name]["score"]) for name in DIMENSIONS
    })
    return result


MappingLike = dict[str, Any]


def group_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    output: dict[str, Any] = {"pair_count": len(records)}
    for treatment in ("control", "hidden"):
        output[treatment] = {
            metric: mean(
                profile_metrics(record["judge"]["profiles"][treatment])[metric]
                for record in records
                if treatment in record["judge"].get("profiles", {})
            )
            for metric in METRICS
        }
    output["hidden_minus_control"] = {
        metric: (
            round(output["hidden"][metric] - output["control"][metric], 3)
            if output["hidden"][metric] is not None and output["control"][metric] is not None
            else None
        )
        for metric in METRICS
    }
    return output


def candidate_metric(record: MappingLike, name: str) -> float | None:
    metrics = record.get("metrics", {})
    if name == "latency_ms":
        value = metrics.get("latency_ms")
    elif name == "tokens":
        value = metrics.get("total_tokens")
    elif name == "input_tokens":
        value = metrics.get("input_tokens")
    elif name == "output_tokens":
        value = metrics.get("output_tokens")
    elif name == "answer_words":
        value = record.get("answer_words")
    else:
        value = None
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", default=str(OUT_DIR / "hidden-work-record-analysis-v1.json")
    )
    args = parser.parse_args()
    state: dict[str, dict[str, Any]] = {}
    for lane in ("luna", "gemini", "deepseek"):
        state.update(terminal_manifest(
            OUT_DIR / f"hidden-work-record-manifest-{lane}-v1.jsonl"
        ))
    records: list[dict[str, Any]] = []
    validation_errors: list[dict[str, Any]] = []
    for lane in ("luna", "gemini", "deepseek"):
        for question in ("H2", "H5", "H6"):
            candidates = {
                treatment: state.get(
                    f"hidden-work-record-v1:{lane}:{question}:{treatment}"
                )
                for treatment in ("control", "hidden")
            }
            judge = state.get(f"hidden-work-record-v1:{lane}:{question}:judge")
            if any(value is None for value in candidates.values()) or judge is None:
                validation_errors.append({
                    "lane": lane, "question_id": question,
                    "error": "missing terminal record",
                })
                continue
            if any(value.get("status") != "answered" for value in candidates.values()):
                validation_errors.append({
                    "lane": lane, "question_id": question,
                    "error": "candidate did not answer", "candidates": candidates,
                })
                continue
            if judge.get("status") != "complete":
                validation_errors.append({
                    "lane": lane, "question_id": question,
                    "error": "judge did not complete", "judge": judge,
                })
                continue
            hidden_artifact = ROOT / candidates["hidden"]["artifact_dir"] / "parsed-output.json"
            parsed_hidden = json.loads(hidden_artifact.read_text(encoding="utf-8"))
            worksheet = parsed_hidden.get("worksheet")
            issues = worksheet.get("material_issues", []) if isinstance(worksheet, dict) else []
            records.append({
                "lane": lane,
                "question_id": question,
                "candidates": candidates,
                "judge": judge,
                "hidden_issue_count": len(issues),
                "hidden_carry_count": sum(
                    issue.get("must_carry_forward") is True
                    for issue in issues if isinstance(issue, dict)
                ),
                "hidden_worksheet": worksheet,
                "hidden_answer_path": str(
                    (ROOT / candidates["hidden"]["artifact_dir"] / "answer.md").relative_to(ROOT)
                ),
                "control_answer_path": str(
                    (ROOT / candidates["control"]["artifact_dir"] / "answer.md").relative_to(ROOT)
                ),
            })
    grouped_model: dict[str, list[dict[str, Any]]] = defaultdict(list)
    grouped_question: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        grouped_model[record["lane"]].append(record)
        grouped_question[record["question_id"]].append(record)
    model = {lane: group_summary(rows) for lane, rows in grouped_model.items()}
    question = {key: group_summary(rows) for key, rows in grouped_question.items()}
    equal_model: dict[str, Any] = {}
    if all(lane in model for lane in ("luna", "gemini", "deepseek")):
        for treatment in ("control", "hidden"):
            equal_model[treatment] = {
                metric: mean(model[lane][treatment][metric] for lane in model)
                for metric in METRICS
            }
        equal_model["hidden_minus_control"] = {
            metric: round(
                equal_model["hidden"][metric] - equal_model["control"][metric], 3
            )
            for metric in METRICS
        }
    resource_names = ("latency_ms", "tokens", "input_tokens", "output_tokens", "answer_words")
    resources: dict[str, Any] = {}
    for lane in ("luna", "gemini", "deepseek"):
        rows = grouped_model.get(lane, [])
        resources[lane] = {}
        for treatment in ("control", "hidden"):
            resources[lane][treatment] = {
                name: mean(
                    candidate_metric(record["candidates"][treatment], name)
                    for record in rows
                )
                for name in resource_names
            }
        resources[lane]["hidden_minus_control"] = {
            name: (
                round(
                    resources[lane]["hidden"][name]
                    - resources[lane]["control"][name], 3
                )
                if resources[lane]["hidden"][name] is not None
                and resources[lane]["control"][name] is not None
                else None
            )
            for name in resource_names
        }
    compliance = {
        "hidden_count": len(records),
        "schema_valid_count": sum(
            record["candidates"]["hidden"].get("schema_valid") is True for record in records
        ),
        "no_leak_count": sum(
            record["candidates"]["hidden"].get("work_record_leak") is False
            for record in records
        ),
        "all_material_issues_marked_for_carry_count": sum(
            record["hidden_issue_count"] > 0
            and record["hidden_carry_count"] == record["hidden_issue_count"]
            for record in records
        ),
    }
    delta = equal_model.get("hidden_minus_control", {})
    quantitative_gate = bool(delta) and all((
        delta["aggregate"] > 0,
        delta["material_issue_coverage"] > 0,
        delta["legal_accuracy"] >= 0,
        delta["practical_usefulness_actionability"] >= 0,
        delta["communication_quality"] >= -1,
        sum(model[lane]["hidden_minus_control"]["aggregate"] > 0 for lane in model) >= 2,
    ))
    output = {
        "version": "hidden-work-record-analysis-v1",
        "expected_pairs": 9,
        "complete_pairs": len(records),
        "validation_errors": validation_errors,
        "summary": {
            "model": model,
            "question": question,
            "equal_model": equal_model,
        },
        "compliance": compliance,
        "quantitative_gate_pass": quantitative_gate,
        "resources": resources,
        "records": records,
    }
    Path(args.output).write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))
    if validation_errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
