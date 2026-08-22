"""Analyze the Gemma 4 31B raw-baseline extension."""

from __future__ import annotations

import json
import math
import statistics
from pathlib import Path
from typing import Any, Mapping


HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
CANDIDATE_MANIFEST = HERE / "candidate-manifest-v1.jsonl"
JUDGE_MANIFEST = HERE / "judge-manifest-v1.jsonl"
OUT_JSON = HERE / "analysis-v1.json"
OUT_MD = HERE / "results-v1.md"
DIMS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)


def terminal(path: Path) -> dict[str, dict[str, Any]]:
    state = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            state[record["cell_key"]] = record
    return state


def metrics(profile: Mapping[str, Any]) -> dict[str, float]:
    return {
        "aggregate": float(profile["aggregate"]),
        **{dim: float(profile["dimensions"][dim]["score"]) for dim in DIMS},
    }


def means(rows: list[Mapping[str, float]]) -> dict[str, float]:
    return {
        key: round(statistics.mean(row[key] for row in rows), 3)
        for key in ("aggregate", *DIMS)
    }


def main() -> None:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    candidates = terminal(CANDIDATE_MANIFEST)
    judges = terminal(JUDGE_MANIFEST)
    errors = []
    candidate_rows = []
    gemma_profiles = []
    sol_profiles = []
    deltas = []
    pairs = []
    for matter in frozen["matters"]:
        ckey = f"{frozen['version']}:gemma:{matter}:G0"
        candidate = candidates.get(ckey)
        if not candidate or candidate.get("status") != "answered":
            errors.append({"cell_key": ckey, "error": str(candidate.get("status") if candidate else "missing")})
        else:
            candidate_rows.append(candidate)
        jkey = f"{frozen['version']}:gemma:{matter}:judge:G0-SOL-B0"
        judge = judges.get(jkey)
        if not judge or judge.get("status") != "complete":
            errors.append({"cell_key": jkey, "error": str(judge.get("status") if judge else "missing")})
            continue
        gemma = metrics(judge["profiles"]["G0"])
        sol = metrics(judge["profiles"]["SOL-B0"])
        delta = {key: round(gemma[key] - sol[key], 3) for key in gemma}
        gemma_profiles.append(gemma)
        sol_profiles.append(sol)
        deltas.append(delta)
        pairs.append({
            "matter_id": matter,
            "delta": delta,
            "profiles": judge["profiles"],
            "comparison": judge.get("comparison", ""),
            "mapping": judge["mapping"],
            "artifact_dir": judge["artifact_dir"],
        })

    paired = means(deltas) if deltas else {}
    directions = {
        "positive": sum(row["aggregate"] > 0 for row in deltas),
        "tie": sum(row["aggregate"] == 0 for row in deltas),
        "negative": sum(row["aggregate"] < 0 for row in deltas),
    }
    interval = None
    if len(deltas) > 1:
        values = [row["aggregate"] for row in deltas]
        mean = statistics.mean(values)
        half = 2.353 * statistics.stdev(values) / math.sqrt(len(values))
        interval = {"low": round(mean - half, 3), "high": round(mean + half, 3)}
    analysis = {
        "version": frozen["version"],
        "candidate_records": len(candidate_rows),
        "paired_judgments": len(pairs),
        "validation_errors": errors,
        "paired_effect_gemma_minus_sol": paired,
        "direction_counts": directions,
        "descriptive_90_percent_interval": interval,
        "descriptive_profiles": {
            "G0": means(gemma_profiles) if gemma_profiles else {},
            "SOL-B0": means(sol_profiles) if sol_profiles else {},
        },
        "mean_gemma_words": round(statistics.mean(row["answer_words"] for row in candidate_rows), 3) if candidate_rows else None,
        "mean_gemma_latency_ms": round(statistics.mean(row.get("metrics", {}).get("latency_ms", 0) for row in candidate_rows), 3) if candidate_rows else None,
        "pairs": pairs,
        "manual_review_status": "pending",
    }
    OUT_JSON.write_text(json.dumps(analysis, indent=2) + "\n", encoding="utf-8")

    keys = ("aggregate", *DIMS)
    labels = ("Aggregate", "Accuracy", "Coverage", "Usefulness", "Support", "Communication")
    lines = [
        "# Gemma 4 31B Raw-Baseline Results, Version 1",
        "",
        "Status: automated run complete; manual review pending",
        "",
        "## Completion",
        "",
        f"- Gemma answers: `{len(candidate_rows)}/4`.",
        f"- Paired judgments: `{len(pairs)}/4`.",
        f"- Validation errors: `{len(errors)}`.",
        "",
        "## Gemma minus Sol Light raw",
        "",
        "| " + " | ".join(labels) + " | Wins | Ties | Losses |",
        "|" + "---:|" * 9,
        "| " + " | ".join(f"{paired[key]:.3f}" for key in keys)
        + f" | {directions['positive']} | {directions['tie']} | {directions['negative']} |",
        "",
    ]
    if interval:
        lines.append(f"Descriptive 90% interval for aggregate difference: `{interval['low']:.3f}` to `{interval['high']:.3f}`.")
        lines.append("")
    lines += [
        "## Descriptive raw profiles",
        "",
        "| Model | " + " | ".join(labels) + " |",
        "|---|" + "---:|" * 6,
    ]
    for condition, name in (("G0", "Gemma 4 31B"), ("SOL-B0", "Sol Light")):
        row = analysis["descriptive_profiles"][condition]
        lines.append(f"| {name} | " + " | ".join(f"{row[key]:.3f}" for key in keys) + " |")
    lines += [
        "",
        "## By matter",
        "",
        "| Matter | Gemma | Sol Light | Delta |",
        "|---|---:|---:|---:|",
    ]
    for pair in pairs:
        lines.append(
            f"| {pair['matter_id']} | {pair['profiles']['G0']['aggregate']:.3f} | "
            f"{pair['profiles']['SOL-B0']['aggregate']:.3f} | {pair['delta']['aggregate']:.3f} |"
        )
    lines += [
        "",
        f"Mean Gemma answer length: `{analysis['mean_gemma_words']}` words.",
        "",
        "These results measure four raw answers in one legal family. They do not establish transfer or scaffold performance for Gemma.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({
        "candidate_answers": len(candidate_rows),
        "paired_judgments": len(pairs),
        "validation_errors": len(errors),
    }, indent=2))


if __name__ == "__main__":
    main()

