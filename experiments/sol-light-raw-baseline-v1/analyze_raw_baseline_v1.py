"""Analyze the Sol Light raw-baseline ladder."""

from __future__ import annotations

import json
import math
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
RAW_MANIFEST = HERE / "raw-manifest-v1.jsonl"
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
    state: dict[str, dict[str, Any]] = {}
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


def mean_metrics(rows: list[Mapping[str, float]]) -> dict[str, float]:
    return {
        key: round(statistics.mean(float(row[key]) for row in rows), 3)
        for key in ("aggregate", *DIMS)
    }


def main() -> None:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    raw = terminal(RAW_MANIFEST)
    judges = terminal(JUDGE_MANIFEST)
    errors: list[dict[str, str]] = []
    raw_records = []
    pairs = []
    profiles: dict[str, list[dict[str, float]]] = defaultdict(list)
    by_contrast: dict[str, list[dict[str, float]]] = defaultdict(list)
    by_matter_raw: dict[str, list[dict[str, float]]] = defaultdict(list)

    for matter in frozen["matters"]:
        raw_key = f"{frozen['version']}:sol_light:{matter}:B0"
        raw_record = raw.get(raw_key)
        if not raw_record or raw_record.get("status") != "answered":
            errors.append({"cell_key": raw_key, "error": str(raw_record.get("status") if raw_record else "missing")})
        else:
            raw_records.append(raw_record)
        for contrast in frozen["contrasts"]:
            key = f"{frozen['version']}:sol_light:{matter}:judge:{contrast['id']}"
            record = judges.get(key)
            if not record or record.get("status") != "complete":
                errors.append({"cell_key": key, "error": str(record.get("status") if record else "missing")})
                continue
            numerator = contrast["numerator"]
            denominator = contrast["denominator"]
            n = metrics(record["profiles"][numerator])
            d = metrics(record["profiles"][denominator])
            delta = {name: round(n[name] - d[name], 3) for name in n}
            by_contrast[contrast["id"]].append(delta)
            profiles[numerator].append(n)
            profiles[denominator].append(d)
            by_matter_raw[matter].append(d)
            pairs.append({
                "matter_id": matter,
                "contrast": contrast["id"],
                "delta": delta,
                "profiles": record["profiles"],
                "comparison": record.get("comparison", ""),
                "mapping": record["mapping"],
                "artifact_dir": record["artifact_dir"],
            })

    summary = {contrast: mean_metrics(rows) for contrast, rows in by_contrast.items()}
    directions = {
        contrast: {
            "positive": sum(row["aggregate"] > 0 for row in rows),
            "tie": sum(row["aggregate"] == 0 for row in rows),
            "negative": sum(row["aggregate"] < 0 for row in rows),
        }
        for contrast, rows in by_contrast.items()
    }
    descriptive = {condition: mean_metrics(rows) for condition, rows in profiles.items()}
    raw_by_matter = {matter: mean_metrics(rows) for matter, rows in by_matter_raw.items()}

    analysis = {
        "version": frozen["version"],
        "raw_records": len(raw_records),
        "paired_judgments": len(pairs),
        "validation_errors": errors,
        "paired_effects": summary,
        "direction_counts": directions,
        "descriptive_profiles": descriptive,
        "raw_profile_by_matter": raw_by_matter,
        "mean_raw_words": round(statistics.mean(r["answer_words"] for r in raw_records), 3) if raw_records else None,
        "mean_raw_latency_ms": round(statistics.mean(r.get("metrics", {}).get("latency_ms", 0) for r in raw_records), 3) if raw_records else None,
        "pairs": pairs,
        "manual_review_status": "pending",
    }
    OUT_JSON.write_text(json.dumps(analysis, indent=2) + "\n", encoding="utf-8")

    headers = ("Aggregate", "Accuracy", "Coverage", "Usefulness", "Support", "Communication")
    keys = ("aggregate", *DIMS)
    lines = [
        "# Sol Light Raw-Baseline Results, Version 1",
        "",
        "Status: automated run complete; manual review pending",
        "",
        "## Completion",
        "",
        f"- Raw answers: `{len(raw_records)}/4`.",
        f"- Paired judgments: `{len(pairs)}/12`.",
        f"- Validation errors: `{len(errors)}`.",
        "",
        "## Paired lift over raw B0",
        "",
        "| Contrast | " + " | ".join(headers) + " | Wins | Ties | Losses |",
        "|---|" + "---:|" * 9,
    ]
    for contrast in ("A-B0", "S0-B0", "P-B0"):
        row = summary.get(contrast, {key: math.nan for key in keys})
        counts = directions.get(contrast, {"positive": 0, "tie": 0, "negative": 0})
        lines.append(
            f"| {contrast} | " + " | ".join(f"{row[key]:.3f}" for key in keys)
            + f" | {counts['positive']} | {counts['tie']} | {counts['negative']} |"
        )
    lines += [
        "",
        "## Descriptive condition profiles",
        "",
        "These scores come from different paired contexts and are descriptive only.",
        "",
        "| Condition | " + " | ".join(headers) + " |",
        "|---|" + "---:|" * 6,
    ]
    for condition in ("B0", "A", "S0", "P"):
        row = descriptive.get(condition)
        if row:
            lines.append(f"| {condition} | " + " | ".join(f"{row[key]:.3f}" for key in keys) + " |")
    lines += [
        "",
        "## Raw B0 by matter",
        "",
        "| Matter | Aggregate |",
        "|---|---:|",
    ]
    for matter, row in raw_by_matter.items():
        lines.append(f"| {matter} | {row['aggregate']:.3f} |")
    lines += [
        "",
        f"Mean B0 answer length: `{analysis['mean_raw_words']}` words.",
        "",
        "The paired comparisons control the treatment conclusions. The B0 mean is a base-level description, not proof of generalization beyond these four matters.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({
        "raw_answers": len(raw_records),
        "paired_judgments": len(pairs),
        "validation_errors": len(errors),
        "analysis": str(OUT_JSON.relative_to(ROOT)),
        "results": str(OUT_MD.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()

