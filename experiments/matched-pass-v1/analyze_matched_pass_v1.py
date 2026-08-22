"""Validate and summarize the matched-budget pass-count probe."""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
OUT = HERE / "analysis-v1.json"
REPORT = HERE / "results-v1.md"
PREFIX = "matched-pass-v1"
LANES = ("luna", "gemini", "deepseek")
METRICS = ("aggregate", "legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality")


def mean(values: Iterable[float]) -> float | None:
    data = [float(value) for value in values if isinstance(value, (int, float)) and math.isfinite(float(value))]
    return round(statistics.mean(data), 3) if data else None


def state(path: Path) -> dict[str, dict[str, Any]]:
    result = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                record = json.loads(line)
                result[record["cell_key"]] = record
    return result


def final_key(lane: str, matter: str, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:{condition}"


def judge_key(lane: str, matter: str, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r1:judge:{contrast}"


def score(profile: Mapping[str, Any], metric: str) -> float:
    return float(profile["aggregate"] if metric == "aggregate" else profile["dimensions"][metric]["score"])


def metrics(rows: list[Mapping[str, Any]]) -> dict[str, float | None]:
    return {metric: mean(row["delta"][metric] for row in rows) for metric in METRICS}


def table(title: str, values: Mapping[str, Mapping[str, Any]]) -> list[str]:
    lines = [f"### {title}", "", "| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |", "|---|---:|---:|---:|---:|---:|---:|"]
    for label, row in values.items():
        rendered = [f"{float(row[m]):.3f}" if isinstance(row.get(m), (int, float)) else "n/a" for m in METRICS]
        lines.append("| " + " | ".join([label, *rendered]) + " |")
    lines.append("")
    return lines


def main() -> None:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    candidates = {lane: state(HERE / f"candidate-manifest-{lane}-v1.jsonl") for lane in LANES}
    judges = {lane: state(HERE / f"judge-manifest-{lane}-v1.jsonl") for lane in LANES}
    errors, rows, finals = [], [], []
    candidate_statuses, judge_statuses = Counter(), Counter()
    for lane in LANES:
        for block in frozen["schedule"]["blocks"]:
            matter = block["matter_id"]
            for condition in frozen["conditions"]:
                record = candidates[lane].get(final_key(lane, matter, condition))
                if not record:
                    errors.append({"cell": f"{lane}:{matter}:{condition}", "error": "missing"})
                else:
                    finals.append(record)
                    candidate_statuses[record.get("status", "unknown")] += 1
                    if record.get("status") != "answered":
                        errors.append({"cell": record["cell_key"], "error": record.get("status")})
            for contrast in frozen["contrasts"]:
                record = judges[lane].get(judge_key(lane, matter, contrast["id"]))
                if not record:
                    errors.append({"cell": f"{lane}:{matter}:{contrast['id']}", "error": "missing judge"})
                    continue
                judge_statuses[record.get("status", "unknown")] += 1
                if record.get("status") != "complete":
                    errors.append({"cell": record["cell_key"], "error": record.get("status")})
                    continue
                n, d = contrast["numerator"], contrast["denominator"]
                profiles = record["profiles"]
                rows.append({"lane": lane, "matter_id": matter, "contrast": contrast["id"], "numerator": n, "denominator": d, "delta": {metric: round(score(profiles[n], metric) - score(profiles[d], metric), 3) for metric in METRICS}, "profiles": profiles, "comparison": record.get("comparison", ""), "artifact_dir": record.get("artifact_dir")})
    contrast_ids = [item["id"] for item in frozen["contrasts"]]
    combined = {cid: metrics([row for row in rows if row["contrast"] == cid]) for cid in contrast_ids}
    by_model = {lane: {cid: metrics([row for row in rows if row["lane"] == lane and row["contrast"] == cid]) for cid in contrast_ids} for lane in LANES}
    by_matter = {matter: {cid: metrics([row for row in rows if row["matter_id"] == matter and row["contrast"] == cid]) for cid in contrast_ids} for matter in frozen["matters"]}
    win_loss = {cid: {"positive": sum(row["delta"]["aggregate"] > 0 for row in rows if row["contrast"] == cid), "tie": sum(row["delta"]["aggregate"] == 0 for row in rows if row["contrast"] == cid), "negative": sum(row["delta"]["aggregate"] < 0 for row in rows if row["contrast"] == cid)} for cid in contrast_ids}
    primary = [row["delta"]["aggregate"] for row in rows if row["contrast"] == "R-I"]
    interval = {"n": len(primary), "mean": mean(primary), "low": None, "high": None}
    if len(primary) > 1:
        margin = 1.796 * statistics.stdev(primary) / math.sqrt(len(primary))
        interval.update({"low": round(statistics.mean(primary) - margin, 3), "high": round(statistics.mean(primary) + margin, 3)})
    result = {"version": PREFIX, "candidate_records": len(finals), "paired_judgments": len(rows), "candidate_statuses": dict(candidate_statuses), "judge_statuses": dict(judge_statuses), "validation_errors": errors, "word_limit_violations": sum(r.get("status") == "answered" and not r.get("word_limit_compliant") for r in finals), "degenerate_outputs": sum(bool(r.get("degenerate_output")) for r in finals), "summary": {"combined": combined, "by_model": by_model, "by_matter": by_matter, "win_loss_tie": win_loss}, "primary_90_percent_descriptive_interval": interval, "manual_review_status": "pending", "rows": rows, "final_details": finals}
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = ["# Matched-Budget Pass Test, Version 1", "", "Status: automated run complete; manual review pending", "", "## Completion", "", f"- Candidate records: `{len(finals)}/36`.", f"- Fresh paired judgments: `{len(rows)}/36`.", f"- Validation errors: `{len(errors)}`.", ""]
    lines.extend(table("Combined paired effects", combined))
    for lane in LANES:
        lines.extend(table(f"{lane.title()} paired effects", by_model[lane]))
    lines.extend(table("Primary R-I by matter", {matter: values["R-I"] for matter, values in by_matter.items()}))
    lines.extend(["## Primary interval", "", f"The descriptive 90% t interval for R-I is `{interval['low']}` to `{interval['high']}` over `{interval['n']}` cells.", "", f"Win/loss/tie: `{json.dumps(win_loss['R-I'], sort_keys=True)}`.", "", "## Integrity boundary", "", "This probe tests neutral revision versus independent resampling at a matched two-call conceptual budget. It does not test an audit checklist, casebook, playbook, Workspace, routing, research, or application behavior.", ""])
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"candidates": len(finals), "judgments": len(rows), "validation_errors": len(errors), "analysis": str(OUT.relative_to(ROOT)), "results": str(REPORT.relative_to(ROOT))}, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
