"""Analyze the frozen Luna/Gemini oracle V versus VALL Wave 1C run."""

from __future__ import annotations

from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean, stdev
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
LANES = ("luna", "gemini")
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT")
CONDITIONS = ("oracle:V", "oracle:VALL")
DIMENSIONS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)


def records(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def latest(path: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for item in records(path):
        result[item["cell_key"]] = item
    return result


def average(values: Iterable[float]) -> float:
    data = list(values)
    return round(mean(data), 3) if data else 0.0


def profile(rows: list[dict[str, Any]]) -> dict[str, Any]:
    aggregate = average(row["aggregate"] for row in rows)
    return {
        "n": len(rows),
        "aggregate": aggregate,
        "headroom": round(100 - aggregate, 3),
        "dimensions": {
            name: average(row["dimensions"][name]["score"] for row in rows)
            for name in DIMENSIONS
        },
    }


def ranked(values: Mapping[str, dict[str, Any]]) -> list[dict[str, Any]]:
    order = sorted(values, key=lambda key: (-values[key]["aggregate"], key))
    return [
        {"rank": index, "configuration": key, **values[key]}
        for index, key in enumerate(order, 1)
    ]


def contrast(deltas: list[float]) -> dict[str, Any]:
    center = mean(deltas) if deltas else 0.0
    deviation = stdev(deltas) if len(deltas) > 1 else 0.0
    return {
        "n": len(deltas),
        "mean_delta": round(center, 3),
        "positive": sum(value > 0 for value in deltas),
        "negative": sum(value < 0 for value in deltas),
        "ties": sum(value == 0 for value in deltas),
        "minimum": round(min(deltas), 3) if deltas else None,
        "maximum": round(max(deltas), 3) if deltas else None,
        "sample_sd": round(deviation, 3),
        "effect_size_dz": round(center / deviation, 3) if deviation else None,
        "deltas": [round(value, 3) for value in deltas],
    }


def metric(metrics: Mapping[str, Any], *names: str) -> float:
    for name in names:
        value = metrics.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
    return 0.0


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    judgments: dict[tuple[str, str], dict[str, Any]] = {}
    candidate_latest: dict[str, dict[str, dict[str, Any]]] = {}
    for lane in LANES:
        candidate_latest[lane] = latest(HERE / f"candidate-manifest-{lane}-v1.jsonl")
        state = latest(HERE / f"judge-manifest-{lane}-v1.jsonl")
        for question in QUESTIONS:
            item = state.get(f"{lane}:{question}:judge")
            if item and item.get("status") == "complete":
                judgments[(lane, question)] = item

    rows_by_configuration: dict[str, list[dict[str, Any]]] = defaultdict(list)
    rows_by_lane_condition: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    rows_by_question_configuration: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    item_counts: dict[str, Counter[str]] = defaultdict(Counter)
    guard_counts: dict[str, Counter[str]] = defaultdict(Counter)
    transitions: dict[str, Counter[str]] = {lane: Counter() for lane in LANES}
    material_findings: list[dict[str, Any]] = []
    pair_preferences: Counter[str] = Counter()

    for (lane, question), judgment in judgments.items():
        pair_preferences[judgment["preference"]] += 1
        before = judgment["profiles"]["oracle:V"]["required_items"]
        after = judgment["profiles"]["oracle:VALL"]["required_items"]
        for left, right in zip(before, after, strict=True):
            transitions[lane][f"{left['status']}->{right['status']}"] += 1
        for condition in CONDITIONS:
            value = judgment["profiles"][condition]
            configuration = f"{lane}:{condition}"
            row = {"lane": lane, "question": question, "condition": condition, **value}
            rows_by_configuration[configuration].append(row)
            rows_by_lane_condition[(lane, condition)].append(row)
            rows_by_question_configuration[(question, configuration)].append(row)
            item_counts[configuration].update(item["status"] for item in value["required_items"])
            guard_counts[configuration].update(item["status"] for item in value["critical_guards"])
            for finding in value["material_legal_errors"] + value["material_omissions"]:
                material_findings.append(
                    {
                        "lane": lane,
                        "question": question,
                        "condition": condition,
                        "finding": finding,
                    }
                )

    configurations = tuple(
        f"{lane}:{condition}" for lane in LANES for condition in CONDITIONS
    )
    absolute = ranked(
        {name: profile(rows_by_configuration[name]) for name in configurations}
    ) if judgments else []
    by_model = {
        lane: ranked(
            {
                condition: profile(rows_by_lane_condition[(lane, condition)])
                for condition in CONDITIONS
            }
        )
        for lane in LANES
    } if judgments else {}
    by_matter = {
        question: ranked(
            {
                configuration: profile(rows_by_question_configuration[(question, configuration)])
                for configuration in configurations
            }
        )
        for question in QUESTIONS
    } if judgments else {}
    deltas_by_lane = {
        lane: [
            judgments[(lane, question)]["profiles"]["oracle:VALL"]["aggregate"]
            - judgments[(lane, question)]["profiles"]["oracle:V"]["aggregate"]
            for question in QUESTIONS
            if (lane, question) in judgments
        ]
        for lane in LANES
    }
    pooled_deltas = [value for lane in LANES for value in deltas_by_lane[lane]]

    resources: dict[str, Any] = {}
    completed_candidates = 0
    for lane in LANES:
        lane_rows = [
            item
            for item in candidate_latest[lane].values()
            if item.get("status") == "answered"
        ]
        completed_candidates += len(lane_rows)
        resources[lane] = {
            "answered_candidate_stages": len(lane_rows),
            "latency_ms": round(sum(float(item.get("latency_ms", 0)) for item in lane_rows), 3),
            "input_tokens": sum(
                metric(item.get("metrics", {}), "input_tokens", "prompt_tokens")
                for item in lane_rows
            ),
            "output_tokens": sum(
                metric(item.get("metrics", {}), "output_tokens", "completion_tokens")
                for item in lane_rows
            ),
            "final_words": sum(
                int(item.get("words", 0))
                for item in lane_rows
                if item.get("stage") == "revision"
            ),
            "candidate_attempt_records": sum(
                item.get("status") not in {"started", "technical_exhausted"}
                for item in records(HERE / f"candidate-manifest-{lane}-v1.jsonl")
            ),
            "judge_attempt_records": sum(
                item.get("status") not in {"started", "technical_exhausted"}
                for item in records(HERE / f"judge-manifest-{lane}-v1.jsonl")
            ),
        }

    integrity_errors: list[str] = []
    if completed_candidates != frozen["expected_calls"]["candidate_successes"]:
        integrity_errors.append(
            f"expected {frozen['expected_calls']['candidate_successes']} candidate answers; found {completed_candidates}"
        )
    if len(judgments) != frozen["expected_calls"]["judge_successes"]:
        integrity_errors.append(
            f"expected {frozen['expected_calls']['judge_successes']} judgments; found {len(judgments)}"
        )
    analysis = {
        "schema_version": 1,
        "experiment_id": frozen["experiment_id"],
        "status": "complete" if not integrity_errors else "incomplete",
        "integrity": {
            "valid": not integrity_errors,
            "errors": integrity_errors,
            "completed_candidate_stages": completed_candidates,
            "completed_judgments": len(judgments),
            "expected_successful_calls": frozen["expected_calls"],
        },
        "absolute_ranking": absolute,
        "by_model": by_model,
        "by_matter": by_matter,
        "paired_vall_minus_v": {
            "pooled": contrast(pooled_deltas),
            **{lane: contrast(deltas_by_lane[lane]) for lane in LANES},
        },
        "required_item_counts": {key: dict(value) for key, value in item_counts.items()},
        "critical_guard_counts": {key: dict(value) for key, value in guard_counts.items()},
        "required_item_transitions_v_to_vall": {
            lane: dict(value) for lane, value in transitions.items()
        },
        "pair_preferences": dict(pair_preferences),
        "material_findings": material_findings,
        "verifier_to_final_state": {
            f"{lane}:{question}:{condition}": "manual review required"
            for lane in LANES
            for question in QUESTIONS
            for condition in CONDITIONS
        },
        "resource_use": resources,
        "source_selection": {
            question: {
                "V": frozen["arm_packets"][question]["V"],
                "VALL": frozen["arm_packets"][question]["VALL"],
                "required_source_recall": "complete by frozen reference construction",
            }
            for question in QUESTIONS
        },
        "manifest_hashes": {
            path.name: sha256(path.read_bytes()).hexdigest()
            for path in [
                *(HERE / f"candidate-manifest-{lane}-v1.jsonl" for lane in LANES),
                *(HERE / f"judge-manifest-{lane}-v1.jsonl" for lane in LANES),
            ]
            if path.exists()
        },
    }
    (HERE / "analysis-v1.json").write_text(
        json.dumps(analysis, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "status": analysis["status"],
                "leader": absolute[0] if absolute else None,
                "paired_vall_minus_v": analysis["paired_vall_minus_v"],
                "integrity": analysis["integrity"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
