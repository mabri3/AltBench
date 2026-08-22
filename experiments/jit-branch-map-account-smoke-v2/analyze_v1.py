"""Compute the frozen four-way scores and resource record."""
from __future__ import annotations

import json
from pathlib import Path

from run_comparison_v1 import CONDITIONS, HERE, WEIGHTS, latest


def main() -> None:
    candidates = latest(HERE / "candidate-manifest-luna-v1.jsonl")
    judges = latest(HERE / "judge-manifest-sol-v1.jsonl")
    map_row = candidates.get("luna:W1C-ACCOUNT:jit_branch_map")
    revision = candidates.get("luna:W1C-ACCOUNT:exact:jit:revision")
    judge = judges.get("sol:W1C-ACCOUNT:four_way_judge")
    if not map_row or map_row.get("status") != "compiled" or not revision or revision.get("status") != "answered" or not judge or judge.get("status") != "complete":
        raise RuntimeError("run is incomplete")
    absolute = {}
    for condition in CONDITIONS:
        profile = judge["profiles"][condition]
        aggregate = round(sum(float(profile["dimensions"][name]["score"]) * weight for name, weight in WEIGHTS.items()), 3)
        if aggregate != profile["aggregate"]:
            raise RuntimeError("aggregate mismatch")
        absolute[condition] = {
            "aggregate": aggregate, "headroom": round(100 - aggregate, 3),
            "dimensions": {name: float(profile["dimensions"][name]["score"]) for name in WEIGHTS},
            "required_items": profile["required_items"], "critical_guards": profile["critical_guards"],
            "material_legal_errors": profile["material_legal_errors"], "material_omissions": profile["material_omissions"],
            "citation_findings": profile["citation_findings"], "invented_or_changed_facts": profile["invented_or_changed_facts"],
        }
    jit_score = absolute["jit"]["aggregate"]
    result = {
        "schema_version": 1, "experiment_id": HERE.name, "status": "judged_pending_manual_review",
        "primary_result": {"observed_leader": max(CONDITIONS, key=lambda x: absolute[x]["aggregate"]), "ranking": judge["ranking"], "preference": judge["preference"]},
        "four_way_scores": absolute,
        "jit_contrasts": {f"jit_minus_{name}": round(jit_score - absolute[name]["aggregate"], 3) for name in ("control", "old_guide", "repaired_guide")},
        "map_review": {"valid": map_row["map_valid"], "validation_errors": map_row["validation_errors"], "manual_items": "pending", "manual_guards": "pending"},
        "map_to_final_trace": [],
        "integrity": {"valid": True, "luna_successes": 2, "sol_successes": 1,
                      "map_attempt": map_row["attempt"], "revision_attempt": revision["attempt"], "judge_attempt": judge["attempt"], "protocol_deviations": 0},
        "resource_use": {"map_latency_ms": map_row["latency_ms"], "revision_latency_ms": revision["latency_ms"], "judge_latency_ms": judge["latency_ms"],
                         "returned_usage": {"map": map_row.get("metrics", {}), "revision": revision.get("metrics", {})},
                         "map_size_bytes": (HERE / "run-v1/luna/W1C-ACCOUNT/map" / f"attempt-{map_row['attempt']}" / "branch-map.json").stat().st_size,
                         "answer_words": revision["words"], "manual_review_burden": "pending"},
        "hypothesis_disposition": [], "judge_comparison": judge["comparison"]
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
