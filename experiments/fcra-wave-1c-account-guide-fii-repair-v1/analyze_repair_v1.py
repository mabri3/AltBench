"""Compute the one-account repaired-guide result."""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
QID = "W1C-ACCOUNT"
CONDITIONS = ("control", "old_guide", "repaired_guide")
WEIGHTS = {"legal_accuracy": 0.30, "material_issue_coverage": 0.25, "practical_usefulness_actionability": 0.20, "source_support_traceability": 0.15, "communication_quality": 0.10}


def rows(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def main() -> None:
    candidates = [x for x in rows(HERE / "candidate-manifest-luna-v1.jsonl") if x["status"] == "answered"]
    judges = {x["cell_key"]: x for x in rows(HERE / "judge-manifest-luna-v1.jsonl")}
    judge = judges[f"luna:{QID}:judge"]
    if len(candidates) != 2 or judge.get("status") != "complete":
        raise RuntimeError("incomplete run")
    if any(x["attempt"] != 1 for x in [*candidates, judge]):
        raise RuntimeError("unexpected retry")
    absolute = {}
    for condition in CONDITIONS:
        profile = judge["profiles"][condition]
        aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
        if aggregate != profile["aggregate"]:
            raise RuntimeError("aggregate mismatch")
        absolute[condition] = {"aggregate": aggregate, "headroom": round(100 - aggregate, 3), "dimensions": {name: float(profile["dimensions"][name]["score"]) for name in WEIGHTS}, "required_item_counts": {status: sum(x["status"] == status for x in profile["required_items"]) for status in ("correct", "partial", "incorrect", "not_addressed")}, "guard_breaches": sum(x["status"] == "breached" for x in profile["critical_guards"]), "material_legal_errors": profile["material_legal_errors"], "material_omissions": profile["material_omissions"]}
    repaired = absolute["repaired_guide"]["aggregate"]
    result = {"schema_version": 1, "experiment_id": HERE.name, "status": "complete", "integrity": {"valid": True, "candidate_successes": 2, "judge_successes": 1, "total_successes": 3, "candidate_retries": 0, "judge_retries": 0, "protocol_deviations": 0}, "absolute_quality": absolute, "observed_quality_leader": max(CONDITIONS, key=lambda c: absolute[c]["aggregate"]), "contrasts": {"repaired_minus_old_guide": round(repaired - absolute["old_guide"]["aggregate"], 3), "repaired_minus_control": round(repaired - absolute["control"]["aggregate"], 3)}, "preference": judge["preference"], "ranking": judge["ranking"], "comparison": judge["comparison"], "resources": {"candidate_calls": 2, "judge_calls": 1, "candidate_latency_ms": round(sum(float(x.get("latency_ms", 0)) for x in candidates), 3), "judge_latency_ms": float(judge.get("latency_ms", 0)), "reported_tokens": "not reported", "monetary_cost": "not reported", "repaired_final_words": next(x["words"] for x in candidates if x["stage"] == "revision")}}
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
