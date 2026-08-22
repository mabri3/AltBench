"""Compute validated quality, prompt deltas, item findings, and resources."""
from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
from statistics import mean
from typing import Any

import run_experiment_v1 as runner

HERE = Path(__file__).resolve().parent


def rows(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def aggregate(profile: dict[str, Any]) -> float:
    return round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in runner.WEIGHTS.items()), 3)


def main() -> None:
    frozen = runner.load_frozen()
    candidates = {lane: runner.latest(HERE / f"candidate-manifest-{lane}-v1.jsonl") for lane in runner.LANES}
    judges = runner.latest(HERE / "judge-manifest-sol-v1.jsonl")
    complete = [judges.get(f"sol:{qid}:judge", {}) for qid in runner.QUESTIONS]
    if any(row.get("status") != "complete" for row in complete):
        raise RuntimeError("judge run incomplete")
    for lane in runner.LANES:
        for qid in runner.QUESTIONS:
            if candidates[lane].get(f"{lane}:{qid}:map", {}).get("status") not in {"compiled", "invalid_map"}:
                raise RuntimeError(f"map incomplete: {lane} {qid}")
            if candidates[lane].get(f"{lane}:{qid}:revision", {}).get("status") != "answered":
                raise RuntimeError(f"revision incomplete: {lane} {qid}")

    per_matter: dict[str, Any] = {}
    items = {arm: Counter() for arm in runner.ARMS}
    guards = {arm: Counter() for arm in runner.ARMS}
    findings = {arm: {"errors": [], "omissions": [], "citations": [], "facts": []} for arm in runner.ARMS}
    for qid in runner.QUESTIONS:
        judgment = judges[f"sol:{qid}:judge"]
        scores, dimensions = {}, {}
        for arm in runner.ARMS:
            profile = judgment["profiles"][arm]
            scores[arm] = aggregate(profile)
            dimensions[arm] = {name: float(profile["dimensions"][name]["score"]) for name in runner.WEIGHTS}
            items[arm].update(x["status"] for x in profile["required_items"])
            guards[arm].update(x["status"] for x in profile["critical_guards"])
            findings[arm]["errors"].extend(f"{qid}: {x}" for x in profile["material_legal_errors"])
            findings[arm]["omissions"].extend(f"{qid}: {x}" for x in profile["material_omissions"])
            findings[arm]["citations"].extend(f"{qid}: {x}" for x in profile["citation_findings"])
            findings[arm]["facts"].extend(f"{qid}: {x}" for x in profile["invented_or_changed_facts"])
        per_matter[qid] = {
            "scores": scores, "dimensions": dimensions,
            "ranking": judgment["ranking"], "preference": judgment["preference"],
            "prompt_deltas": {
                "luna": round(scores["new_luna_jit"] - scores["old_luna_jit"], 3),
                "gemini": round(scores["new_gemini_jit"] - scores["old_gemini_jit"], 3),
            },
        }

    absolute = {}
    for arm in runner.ARMS:
        absolute[arm] = {
            "aggregate": round(mean(per_matter[qid]["scores"][arm] for qid in runner.QUESTIONS), 3),
            "remaining_headroom": round(100 - mean(per_matter[qid]["scores"][arm] for qid in runner.QUESTIONS), 3),
            "dimensions": {name: round(mean(per_matter[qid]["dimensions"][arm][name] for qid in runner.QUESTIONS), 3) for name in runner.WEIGHTS},
        }
    prompt_effect = {}
    for lane in ("luna", "gemini"):
        new, old = f"new_{lane}_jit", f"old_{lane}_jit"
        deltas = [per_matter[qid]["scores"][new] - per_matter[qid]["scores"][old] for qid in runner.QUESTIONS]
        prompt_effect[lane] = {
            "aggregate": round(absolute[new]["aggregate"] - absolute[old]["aggregate"], 3),
            "dimensions": {name: round(absolute[new]["dimensions"][name] - absolute[old]["dimensions"][name], 3) for name in runner.WEIGHTS},
            "positive_cells": sum(x > 0 for x in deltas), "negative_cells": sum(x < 0 for x in deltas),
            "zero_cells": sum(x == 0 for x in deltas),
        }
    slices = {}
    for name, qids in {"combined_law": runner.QUESTIONS[:2], "single_law": runner.QUESTIONS[2:]}.items():
        slices[name] = {arm: round(mean(per_matter[qid]["scores"][arm] for qid in qids), 3) for arm in runner.ARMS}

    resources = {}
    candidate_successes = 0
    for lane in runner.LANES:
        manifest_rows = rows(HERE / f"candidate-manifest-{lane}-v1.jsonl")
        done = [row for row in runner.latest(HERE / f"candidate-manifest-{lane}-v1.jsonl").values() if row.get("status") in {"compiled", "invalid_map", "answered"}]
        candidate_successes += len(done)
        revisions = [row for row in done if row.get("stage") == "revision"]
        resources[lane] = {
            "logical_calls": len(done), "attempt_records": sum(row.get("status") == "started" for row in manifest_rows),
            "latency_ms": round(sum(float(row.get("latency_ms", 0)) for row in done), 3),
            "answer_words": sum(int(row.get("words", 0)) for row in revisions),
            "wrapper_issues": sum(bool(row.get("parse_errors")) for row in revisions),
            "reported_metrics": [row.get("metrics", {}) for row in done],
        }
    prior_analysis = json.loads((runner.ROOT / frozen["prior_experiment"]["path"]).read_text())
    result = {
        "schema_version": 1, "experiment_id": HERE.name, "status": "complete",
        "integrity": {"valid": True, "candidate_successes": candidate_successes,
                      "judge_successes": len(complete), "total_successes": candidate_successes + len(complete),
                      "protocol_deviations": 0},
        "absolute_quality": absolute,
        "observed_quality_leader": max(runner.ARMS, key=lambda arm: absolute[arm]["aggregate"]),
        "prompt_effect_updated_minus_old_same_judge": prompt_effect,
        "updated_gemini_minus_updated_luna": {
            "aggregate": round(absolute["new_gemini_jit"]["aggregate"] - absolute["new_luna_jit"]["aggregate"], 3),
            "dimensions": {name: round(absolute["new_gemini_jit"]["dimensions"][name] - absolute["new_luna_jit"]["dimensions"][name], 3) for name in runner.WEIGHTS},
        },
        "per_matter": per_matter, "slices": slices,
        "required_item_counts": {arm: dict(items[arm]) for arm in runner.ARMS},
        "critical_guard_counts": {arm: dict(guards[arm]) for arm in runner.ARMS},
        "material_findings": findings, "resources": {**resources, "judge_calls": 4},
        "historical_prior_run_absolute_quality": prior_analysis["absolute_quality"],
        "limitations": ["one sample per model and matter", "shared stored Luna draft", "six-answer judge context differs from the prior four-answer judge context", "previous and anchor answers are immutable stored outputs"],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
