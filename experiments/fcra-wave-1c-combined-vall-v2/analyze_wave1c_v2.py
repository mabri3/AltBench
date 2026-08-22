"""Analyze Wave 1C v2 run manifests without model calls."""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def latest() -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    path = HERE / "run-manifest-v1.jsonl"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                result[item["cell_key"]] = item
    return result


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    records = latest()
    profiles: list[dict[str, Any]] = []
    item_counts: Counter[str] = Counter()
    guard_counts: Counter[str] = Counter()
    for question_id in frozen["questions"]:
        judgment = records.get(f"{frozen['experiment_id']}:{question_id}:judge", {})
        if judgment.get("status") != "complete":
            continue
        value = judgment["judgment"]
        item_counts.update(item["status"] for item in value["required_items"])
        guard_counts.update(item["status"] for item in value["critical_guards"])
        profiles.append({
            "question_id": question_id,
            "aggregate": judgment["aggregate"],
            "scores": judgment["scores"],
            "required_items": value["required_items"],
            "critical_guards": value["critical_guards"],
            "material_legal_errors": value["material_legal_errors"],
            "material_omissions": value["material_omissions"],
            "citation_findings": value["citation_findings"],
            "invented_or_changed_facts": value["invented_or_changed_facts"],
            "most_important_uncertainty": value["most_important_uncertainty"],
            "judge_uncertainty": value["judge_uncertainty"],
        })
    stages = {}
    for stage in ("draft", "verifier", "revision"):
        items = [records.get(f"{frozen['experiment_id']}:{qid}:{stage}", {}) for qid in frozen["questions"]]
        stages[stage] = {"answered": sum(x.get("status") == "answered" for x in items), "schema_valid": sum(bool(x.get("schema_valid")) for x in items), "latency_ms": round(sum(float(x.get("latency_ms", 0)) for x in items), 3), "input_characters": sum(int(x.get("input_characters", 0)) for x in items), "output_words": sum(int(x.get("output_words", 0)) for x in items)}
    candidate_attempts = sum(1 for line in (HERE / "run-manifest-v1.jsonl").read_text().splitlines() if line.strip() and json.loads(line).get("kind") == "candidate" and json.loads(line).get("status") != "started")
    judge_attempts = sum(1 for line in (HERE / "run-manifest-v1.jsonl").read_text().splitlines() if line.strip() and json.loads(line).get("kind") == "judge" and json.loads(line).get("status") != "started")
    dimensions = {}
    if profiles:
        for name in frozen["weights"]:
            dimensions[name] = round(mean(profile["scores"][name] for profile in profiles), 3)
    integrity_errors = []
    if stages.get("revision", {}).get("answered") != 3:
        integrity_errors.append("not all three revisions are usable")
    if len(profiles) != 3:
        integrity_errors.append("not all three judgments are complete")
    analysis = {
        "schema_version": 1,
        "experiment_id": frozen["experiment_id"],
        "status": "complete" if not integrity_errors else "incomplete",
        "primary_result": round(mean(p["aggregate"] for p in profiles), 3) if profiles else None,
        "quality_selection": {"target_population": "three frozen combined Regulation B and FCRA issue families; one default-model sample each", "absolute_rankings": sorted(({"question_id": p["question_id"], "aggregate": p["aggregate"]} for p in profiles), key=lambda x: x["aggregate"], reverse=True), "dimension_profiles": profiles, "observed_leader": "single VALL condition", "consistent_leader": "ready only if all cells are usable and no systematic corpus error invalidates routing"},
        "integrity": {"valid": not integrity_errors, "errors": integrity_errors, "expected_successful_calls": 12, "completed_candidate_stages": sum(stages[s]["answered"] for s in stages), "completed_judgments": len(profiles), "candidate_attempts": candidate_attempts, "judge_attempts": judge_attempts},
        "aggregate_dimension_means": dimensions,
        "required_item_states": dict(item_counts),
        "critical_guard_states": dict(guard_counts),
        "profiles": profiles,
        "source_selection": {qid: {"required_source_recall": "complete by frozen reference-packet construction", "fcra_packet_ids": frozen["combined_packets"][qid]["fcra_packet_ids"], "fcra_authority_unit_ids": frozen["combined_packets"][qid]["fcra_authority_unit_ids"], "unnecessary_packets": [], "packet_characters": frozen["combined_packets"][qid]["characters"], "estimated_tokens": frozen["combined_packets"][qid]["estimated_tokens"]} for qid in frozen["questions"]},
        "verifier_to_final_state": {qid: "manual review required" for qid in frozen["questions"]},
        "resource_use": {"stages": stages, "candidate_attempts": candidate_attempts, "judge_attempts": judge_attempts, "judge_latency_ms": round(sum(float(records.get(f"{frozen['experiment_id']}:{qid}:judge", {}).get("latency_ms", 0)) for qid in frozen["questions"]), 3), "reported_cost": "provider metrics preserved per call; no common monetary field assumed"},
        "hypothesis_disposition": [],
        "manifest_sha256": sha256((HERE / "run-manifest-v1.jsonl").read_bytes()).hexdigest(),
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": analysis["status"], "aggregate": analysis["primary_result"], "dimensions": dimensions, "items": dict(item_counts), "guards": dict(guard_counts), "integrity": analysis["integrity"]}, indent=2))


if __name__ == "__main__":
    main()
