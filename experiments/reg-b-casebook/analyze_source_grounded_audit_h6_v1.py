"""Analyze the frozen H6 source-grounded audit smoke test."""

from __future__ import annotations

import argparse
import json
import math
import statistics
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "experiments" / "reg-b-casebook"
PREFIX = "source-grounded-audit-h6-v1"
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
        value for value in values
        if isinstance(value, (int, float)) and math.isfinite(value)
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


def profile_metrics(profile: Mapping[str, Any]) -> dict[str, float]:
    output = {"aggregate": float(profile["aggregate"])}
    output.update({
        name: float(profile["dimensions"][name]["score"])
        for name in DIMENSIONS
    })
    return output


def candidate_metric(record: Mapping[str, Any], name: str) -> float | None:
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
    return (
        float(value)
        if isinstance(value, (int, float)) and not isinstance(value, bool)
        else None
    )


def add(left: float | None, right: float | None) -> float | None:
    if left is None or right is None:
        return None
    return round(left + right, 3)


def subtract(left: float | None, right: float | None) -> float | None:
    if left is None or right is None:
        return None
    return round(left - right, 3)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        default=str(OUT_DIR / "source-grounded-audit-h6-analysis-v1.json"),
    )
    args = parser.parse_args()
    state: dict[str, dict[str, Any]] = {}
    for lane in ("luna", "gemini", "deepseek"):
        state.update(terminal_manifest(
            OUT_DIR / f"source-grounded-audit-h6-manifest-{lane}-v1.jsonl"
        ))

    records: list[dict[str, Any]] = []
    validation_errors: list[dict[str, Any]] = []
    for lane in ("luna", "gemini", "deepseek"):
        draft = state.get(f"{PREFIX}:{lane}:H6:draft")
        verified = state.get(f"{PREFIX}:{lane}:H6:verified")
        judge = state.get(f"{PREFIX}:{lane}:H6:judge")
        if draft is None or verified is None or judge is None:
            validation_errors.append({"lane": lane, "error": "missing terminal record"})
            continue
        if draft.get("status") != "answered" or verified.get("status") != "answered":
            validation_errors.append({
                "lane": lane,
                "error": "candidate did not answer",
                "draft_status": draft.get("status"),
                "verified_status": verified.get("status"),
            })
            continue
        if judge.get("status") != "complete":
            validation_errors.append({
                "lane": lane,
                "error": "judge did not complete",
                "judge_status": judge.get("status"),
            })
            continue
        if verified.get("draft_sha256") != draft.get("answer_sha256"):
            validation_errors.append({
                "lane": lane,
                "error": "verified call did not use the frozen draft",
            })
            continue
        records.append({
            "lane": lane,
            "question_id": "H6",
            "candidates": {"draft": draft, "verified": verified},
            "judge": judge,
            "draft_answer_path": str(
                (ROOT / draft["artifact_dir"] / "answer.md").relative_to(ROOT)
            ),
            "verified_answer_path": str(
                (ROOT / verified["artifact_dir"] / "answer.md").relative_to(ROOT)
            ),
        })

    model: dict[str, Any] = {}
    for record in records:
        lane = record["lane"]
        profiles = record["judge"]["profiles"]
        model[lane] = {
            "draft": profile_metrics(profiles["draft"]),
            "verified": profile_metrics(profiles["verified"]),
        }
        model[lane]["verified_minus_draft"] = {
            metric: round(
                model[lane]["verified"][metric] - model[lane]["draft"][metric], 3
            )
            for metric in METRICS
        }

    equal_model: dict[str, Any] = {}
    if len(model) == 3:
        for condition in ("draft", "verified"):
            equal_model[condition] = {
                metric: mean(model[lane][condition][metric] for lane in model)
                for metric in METRICS
            }
        equal_model["verified_minus_draft"] = {
            metric: round(
                equal_model["verified"][metric] - equal_model["draft"][metric], 3
            )
            for metric in METRICS
        }

    resource_names = (
        "latency_ms", "tokens", "input_tokens", "output_tokens", "answer_words"
    )
    resources: dict[str, Any] = {}
    for record in records:
        lane = record["lane"]
        draft = record["candidates"]["draft"]
        verified = record["candidates"]["verified"]
        resources[lane] = {
            "draft": {
                name: candidate_metric(draft, name) for name in resource_names
            },
            "verification_call": {
                name: candidate_metric(verified, name) for name in resource_names
            },
        }
        resources[lane]["verified_total"] = {
            name: (
                candidate_metric(verified, name)
                if name == "answer_words"
                else add(candidate_metric(draft, name), candidate_metric(verified, name))
            )
            for name in resource_names
        }
        resources[lane]["incremental_over_draft"] = {
            name: subtract(
                resources[lane]["verified_total"][name],
                resources[lane]["draft"][name],
            )
            for name in resource_names
        }

    delta = equal_model.get("verified_minus_draft", {})
    quantitative_gate = bool(delta) and all((
        delta["aggregate"] >= 2.0,
        delta["material_issue_coverage"] >= 3.0,
        delta["legal_accuracy"] >= 0,
        delta["practical_usefulness_actionability"] >= 0,
        delta["communication_quality"] >= -1.0,
        sum(model[lane]["verified_minus_draft"]["aggregate"] > 0 for lane in model) >= 2,
    ))
    output = {
        "version": "source-grounded-audit-h6-analysis-v1",
        "expected_pairs": 3,
        "complete_pairs": len(records),
        "validation_errors": validation_errors,
        "summary": {"model": model, "equal_model": equal_model},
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
