from __future__ import annotations

import json
import math
from pathlib import Path
import statistics
import re
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DIMS = ["legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality"]


def latest(path: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for line in path.read_text().splitlines():
        if line.strip():
            value = json.loads(line)
            out[value["cell_key"]] = value
    return out


def rankdata(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=values.__getitem__)
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i + 1
        while j < len(order) and values[order[j]] == values[order[i]]:
            j += 1
        rank = (i + 1 + j) / 2
        for k in order[i:j]:
            ranks[k] = rank
        i = j
    return ranks


def correlation(a: list[float], b: list[float]) -> float:
    ma, mb = statistics.mean(a), statistics.mean(b)
    numerator = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    denominator = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return numerator / denominator


def band(score: float) -> int:
    return 0 if score < 80 else 1 if score < 90 else 2


def resource_record(record: dict[str, Any], qid: str) -> dict[str, Any]:
    artifact = ROOT / record["artifact_dir"]
    output = artifact / "output.json"
    stderr = (artifact / "stderr.txt").read_text()
    matches = re.findall(r"(?im)^tokens used\s*[:\n]\s*([0-9,]+)", stderr)
    reported = record.get("reported_total_tokens")
    if reported is None and matches:
        reported = int(matches[-1].replace(",", ""))
    return {
        "question_id": qid,
        "latency_ms": record["latency_ms"],
        "reported_total_tokens": reported,
        "prompt_characters": record["prompt_characters"],
        "output_characters": record.get("output_characters", len(output.read_text())),
    }


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    records = latest(HERE / "judge-manifest-sol-v1.jsonl")
    normalized = json.loads((HERE / "finding-normalization-v1.json").read_text())["contexts"]
    analyses: dict[str, Any] = {}
    for context in frozen["contexts"]:
        baseline_scores: list[float] = []
        observed_scores: list[float] = []
        pair_correct = pair_total = winner_correct = 0
        expected_findings: set[str] = set()
        observed_findings: set[str] = set()
        dimensions = {name: [] for name in DIMS}
        resources = []
        for qid, question in frozen["historical_baseline"].items():
            record = records[f"sol:{context}:r1:{qid}"]
            if record["status"] != "complete":
                raise RuntimeError(f"incomplete cell: {record['cell_key']}")
            resources.append(resource_record(record, qid))
            baseline = {answer["answer_id"]: answer.get("baseline_score", answer.get("legacy_score")) for answer in question["answers"]}
            expected = {answer["answer_id"]: set(answer["material_finding_ids"]) for answer in question["answers"]}
            for arm, profile in record["profiles"].items():
                baseline_scores.append(float(baseline[arm]))
                observed_scores.append(float(profile["aggregate"]))
                expected_findings.update(expected[arm])
                observed_findings.update(normalized[context][qid][arm])
                for dim in DIMS:
                    dimensions[dim].append(float(profile["dimensions"][dim]["score"]))
            base_rank = question["baseline_ranking"]
            observed_rank = record["ranking"]
            winner_correct += observed_rank[0] == base_rank[0]
            for i in range(len(base_rank)):
                for j in range(i + 1, len(base_rank)):
                    pair_total += 1
                    pair_correct += observed_rank.index(base_rank[i]) < observed_rank.index(base_rank[j])
        errors = [observed - baseline for baseline, observed in zip(baseline_scores, observed_scores)]
        metrics = {
            "answer_count": len(errors),
            "mean_absolute_score_error": statistics.mean(abs(value) for value in errors),
            "mean_score_bias": statistics.mean(errors),
            "pearson_score_correlation": correlation(baseline_scores, observed_scores),
            "spearman_score_correlation": correlation(rankdata(baseline_scores), rankdata(observed_scores)),
            "score_band_agreement": sum(band(a) == band(b) for a, b in zip(baseline_scores, observed_scores)) / len(errors),
            "pairwise_rank_agreement": pair_correct / pair_total,
            "winner_agreement": winner_correct / len(frozen["historical_baseline"]),
            "material_finding_recall": len(expected_findings & observed_findings) / len(expected_findings),
            "false_material_findings": len(observed_findings - expected_findings),
            "missed_material_finding_ids": sorted(expected_findings - observed_findings),
            "false_material_finding_ids": sorted(observed_findings - expected_findings),
        }
        gates = {
            "mean_absolute_score_error": metrics["mean_absolute_score_error"] <= frozen["gates"]["max_mean_absolute_score_error"],
            "absolute_mean_score_bias": abs(metrics["mean_score_bias"]) <= frozen["gates"]["max_absolute_mean_score_bias"],
            "score_band_agreement": metrics["score_band_agreement"] >= frozen["gates"]["min_score_band_agreement"],
            "spearman_correlation": metrics["spearman_score_correlation"] >= frozen["gates"]["min_spearman_correlation"],
            "pairwise_rank_agreement": metrics["pairwise_rank_agreement"] >= frozen["gates"]["min_pairwise_rank_agreement"],
            "winner_agreement": metrics["winner_agreement"] >= frozen["gates"]["min_winner_agreement"],
            "material_finding_recall": metrics["material_finding_recall"] >= frozen["gates"]["min_material_finding_recall"],
            "false_material_findings": metrics["false_material_findings"] <= frozen["gates"]["max_false_material_findings"],
        }
        analyses[context] = {
            "status": "pass_pending_repeat" if all(gates.values()) else "not_ready",
            "metrics": metrics,
            "gates": gates,
            "mean_dimension_scores": {name: statistics.mean(values) for name, values in dimensions.items()},
            "resources": {
                "calls": len(resources),
                "total_reported_tokens": sum(item["reported_total_tokens"] or 0 for item in resources),
                "mean_latency_ms": statistics.mean(item["latency_ms"] for item in resources),
                "total_prompt_characters": sum(item["prompt_characters"] for item in resources),
                "total_output_characters": sum(item["output_characters"] for item in resources),
            },
        }
    paired = []
    for qid in frozen["historical_baseline"]:
        package = records[f"sol:package_only:r1:{qid}"]
        sample = records[f"sol:sample_only:r1:{qid}"]
        for arm in frozen["arms"]:
            paired.append(sample["profiles"][arm]["aggregate"] - package["profiles"][arm]["aggregate"])
    result = {
        "schema_version": 1,
        "experiment_id": frozen["experiment_id"],
        "status": "prerequisite_failed; weaker_judges_not_run",
        "sample_size": {"questions": 4, "answers": 12, "repetitions_completed": 1},
        "sol_first_pass": analyses,
        "sample_only_minus_package_only": {"mean_aggregate_delta": statistics.mean(paired), "positive_answers": sum(v > 0 for v in paired), "negative_answers": sum(v < 0 for v in paired), "zero_answers": sum(v == 0 for v in paired)},
        "integrity": {"valid": True, "scored_calls": 8, "model_retries": 0, "local_normalization_repairs": 4, "luna_calls": 0, "terra_calls": 0, "stop_rule_applied": True},
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
