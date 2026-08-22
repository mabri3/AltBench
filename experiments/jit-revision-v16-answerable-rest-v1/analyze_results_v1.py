"""Compute validated machine-readable results for JIT v16 transfer."""
from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
from statistics import mean
from typing import Any

import run_experiment_v1 as runner

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def rows(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def aggregate(profile: dict[str, Any]) -> float:
    return round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in runner.WEIGHTS.items()), 3)


def profile_values(profile: dict[str, Any]) -> dict[str, float]:
    return {name: float(profile["dimensions"][name]["score"]) for name in runner.WEIGHTS}


def main() -> None:
    frozen = runner.load_frozen()
    candidate_rows = {
        lane: rows(HERE / f"candidate-manifest-{lane}-v1.jsonl") for lane in runner.LANES
    }
    latest_candidates = {
        lane: runner.latest(HERE / f"candidate-manifest-{lane}-v1.jsonl") for lane in runner.LANES
    }
    judges = runner.latest(HERE / "judge-manifest-sol-v1.jsonl")
    complete = [judges.get(f"sol:{qid}:judge", {}) for qid in runner.QUESTIONS]
    if any(row.get("status") != "complete" for row in complete):
        raise RuntimeError("judge run incomplete")
    for lane in runner.LANES:
        for qid in runner.QUESTIONS:
            if latest_candidates[lane].get(f"{lane}:{qid}:map", {}).get("status") not in {"compiled", "invalid_map"}:
                raise RuntimeError(f"map incomplete: {lane} {qid}")
            if latest_candidates[lane].get(f"{lane}:{qid}:revision", {}).get("status") != "answered":
                raise RuntimeError(f"revision incomplete: {lane} {qid}")

    per_matter: dict[str, Any] = {}
    for qid in runner.QUESTIONS:
        judgment = judges[f"sol:{qid}:judge"]
        scores: dict[str, float] = {}
        dimensions: dict[str, Any] = {}
        ranks = {arm: index + 1 for index, arm in enumerate(judgment["ranking"])}
        for arm in runner.ARMS:
            profile = judgment["profiles"][arm]
            scores[arm] = aggregate(profile)
            if scores[arm] != float(profile["aggregate"]):
                raise RuntimeError(f"aggregate mismatch: {qid} {arm}")
            dimensions[arm] = profile_values(profile)
        per_matter[qid] = {
            "scores": scores, "dimensions": dimensions, "ranks": ranks,
            "preference": judgment["preference"],
            "gemini_minus_luna": {
                "aggregate": round(scores["gemini_jit"] - scores["luna_jit"], 3),
                **{name: round(dimensions["gemini_jit"][name] - dimensions["luna_jit"][name], 3) for name in runner.WEIGHTS},
            },
            "luna_minus_control": round(scores["luna_jit"] - scores["prior_control"], 3),
            "luna_minus_isolated": round(scores["luna_jit"] - scores["prior_isolated"], 3),
        }

    absolute: dict[str, Any] = {}
    for arm in runner.ARMS:
        absolute[arm] = {
            "n": 4,
            "aggregate": round(mean(per_matter[qid]["scores"][arm] for qid in runner.QUESTIONS), 3),
            "dimensions": {
                name: round(mean(per_matter[qid]["dimensions"][arm][name] for qid in runner.QUESTIONS), 3)
                for name in runner.WEIGHTS
            },
            "mean_rank": round(mean(per_matter[qid]["ranks"][arm] for qid in runner.QUESTIONS), 3),
        }
        absolute[arm]["headroom"] = round(100 - absolute[arm]["aggregate"], 3)

    model_delta = {
        "aggregate": round(absolute["gemini_jit"]["aggregate"] - absolute["luna_jit"]["aggregate"], 3),
        **{
            name: round(absolute["gemini_jit"]["dimensions"][name] - absolute["luna_jit"]["dimensions"][name], 3)
            for name in runner.WEIGHTS
        },
    }
    slices: dict[str, Any] = {}
    for slice_name, members in {
        "combined_law": runner.QUESTIONS[:2], "single_law": runner.QUESTIONS[2:]
    }.items():
        slices[slice_name] = {}
        for arm in runner.ARMS:
            slices[slice_name][arm] = {
                "aggregate": round(mean(per_matter[qid]["scores"][arm] for qid in members), 3),
                "dimensions": {
                    name: round(mean(per_matter[qid]["dimensions"][arm][name] for qid in members), 3)
                    for name in runner.WEIGHTS
                },
            }
        slices[slice_name]["jit_model_leader"] = max(
            ("luna_jit", "gemini_jit"),
            key=lambda arm: slices[slice_name][arm]["aggregate"],
        )

    item_counts = {arm: Counter() for arm in runner.ARMS}
    guard_counts = {arm: Counter() for arm in runner.ARMS}
    model_item_differences: list[dict[str, Any]] = []
    material_findings: list[dict[str, Any]] = []
    for qid in runner.QUESTIONS:
        profiles = judges[f"sol:{qid}:judge"]["profiles"]
        for arm in runner.ARMS:
            item_counts[arm].update(row["status"] for row in profiles[arm]["required_items"])
            guard_counts[arm].update(row["status"] for row in profiles[arm]["critical_guards"])
            for kind in ("material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts"):
                for finding in profiles[arm][kind]:
                    material_findings.append({"question": qid, "arm": arm, "type": kind, "finding": finding})
        for luna, gemini in zip(profiles["luna_jit"]["required_items"], profiles["gemini_jit"]["required_items"]):
            if luna["status"] != gemini["status"]:
                model_item_differences.append({
                    "question": qid, "index": luna["index"],
                    "luna": luna["status"], "gemini": gemini["status"],
                    "luna_explanation": luna["explanation"],
                    "gemini_explanation": gemini["explanation"],
                })

    resources: dict[str, Any] = {}
    total_candidate_successes = 0
    for lane in runner.LANES:
        successes = [row for row in candidate_rows[lane] if row["status"] in {"compiled", "invalid_map", "answered"}]
        total_candidate_successes += len(successes)
        revisions = [row for row in successes if row.get("stage") == "revision"]
        metrics = [row.get("metrics", {}) for row in successes]
        resources[lane] = {
            "successful_calls": len(successes),
            "map_calls": sum(row.get("stage") == "map" for row in successes),
            "revision_calls": len(revisions),
            "latency_ms": round(sum(float(row.get("latency_ms", 0)) for row in successes), 3),
            "answer_words": sum(int(row.get("words", 0)) for row in revisions),
            "reported_metrics": metrics,
            "reported_cost": "not reported unless present in metrics",
            "wrapper_issues": sum(bool(row.get("parse_errors")) for row in revisions),
        }
    judge_latency = round(sum(float(row.get("latency_ms", 0)) for row in complete), 3)
    result = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "complete",
        "integrity": {
            "valid": True,
            "candidate_successes": total_candidate_successes,
            "judge_successes": len(complete),
            "total_successes": total_candidate_successes + len(complete),
            "scheduled_account_calls": 0,
            "protocol_deviations": 0,
        },
        "absolute_quality": absolute,
        "observed_quality_leader": max(runner.ARMS, key=lambda arm: absolute[arm]["aggregate"]),
        "observed_jit_model_leader": max(("luna_jit", "gemini_jit"), key=lambda arm: absolute[arm]["aggregate"]),
        "per_matter": per_matter,
        "gemini_minus_luna_jit": model_delta,
        "luna_jit_minus_control_mean": round(mean(per_matter[qid]["luna_minus_control"] for qid in runner.QUESTIONS), 3),
        "luna_jit_minus_isolated_mean": round(mean(per_matter[qid]["luna_minus_isolated"] for qid in runner.QUESTIONS), 3),
        "slices": slices,
        "required_item_counts": {arm: dict(item_counts[arm]) for arm in runner.ARMS},
        "critical_guard_counts": {arm: dict(guard_counts[arm]) for arm in runner.ARMS},
        "model_required_item_differences": model_item_differences,
        "material_findings": material_findings,
        "resources": {**resources, "judge_calls": 4, "judge_latency_ms": judge_latency},
        "historical_account": frozen["historical_account"],
        "limitations": [
            "one sample per model and matter",
            "shared stored Luna draft; not complete model-owned workflows",
            "prior comparison answers are Luna-only historical outputs",
            "stored account result is Luna-only and excluded from model comparison",
        ],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
