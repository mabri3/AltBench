#!/usr/bin/env python3
"""Verify the completed direct-audit experiment and write a hash manifest."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
LANES = ("luna", "gemini", "deepseek")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def latest_by_cell(rows: list[dict]) -> dict[str, dict]:
    latest: dict[str, dict] = {}
    for row in rows:
        latest[row["cell_key"]] = row
    return latest


def main() -> int:
    errors: list[str] = []
    freeze = json.loads((ROOT / "freeze-manifest-v1.json").read_text())
    analysis = json.loads((ROOT / "analysis-v1.json").read_text())

    candidate_rows: list[dict] = []
    judge_rows: list[dict] = []
    for lane in LANES:
        candidate_rows.extend(read_jsonl(ROOT / f"candidate-manifest-{lane}-v1.jsonl"))
        judge_rows.extend(read_jsonl(ROOT / f"judge-manifest-{lane}-v1.jsonl"))

    candidates = latest_by_cell(candidate_rows)
    judgments = latest_by_cell(judge_rows)
    if len(candidates) != 90:
        errors.append(f"expected 90 candidate cells, found {len(candidates)}")
    if len(judgments) != 15:
        errors.append(f"expected 15 judgment cells, found {len(judgments)}")
    if any(row.get("status") != "answered" for row in candidates.values()):
        errors.append("one or more final candidate cells are not answered")
    if any(row.get("status") != "complete" for row in judgments.values()):
        errors.append("one or more final judgment cells are not complete")

    for row in candidates.values():
        answer = Path(row["artifact_dir"]) / "answer.md"
        if not answer.is_absolute():
            answer = ROOT.parent.parent / answer
        if not answer.is_file():
            errors.append(f"missing answer: {answer}")
        elif sha256(answer) != row.get("answer_sha256"):
            errors.append(f"answer hash mismatch: {answer}")

    for row in judgments.values():
        review = Path(row["artifact_dir"]) / "review-output.json"
        if not review.is_absolute():
            review = ROOT.parent.parent / review
        if not review.is_file():
            errors.append(f"missing judgment: {review}")
        else:
            parsed = json.loads(review.read_text())
            if len(parsed.get("ranking", [])) != 5:
                errors.append(f"invalid ranking: {review}")

    if analysis.get("validation_errors"):
        errors.extend(f"analysis: {item}" for item in analysis["validation_errors"])
    expected = freeze["expected_calls"]
    if expected != {
        "d0_candidates": 15,
        "audit_candidates": 75,
        "sol_judgments": 15,
        "total": 105,
        "opus": 0,
    }:
        errors.append("frozen expected-call record changed")
    if freeze["judge"] != {
        "provider": "chatgpt",
        "model": "gpt-5.6-sol",
        "effort": "medium",
    }:
        errors.append("frozen judge identity changed")

    critical_names = (
        "freeze-manifest-v1.json",
        "test-protocol-v1.md",
        "audit-instructions-v1.md",
        "run-experiment-prompt-v1.md",
        "freeze_oracle_direct_audit_aids_v1.py",
        "run_oracle_direct_audit_aids_v1.py",
        "run_oracle_direct_audit_judgments_repair_v1.py",
        "analyze_oracle_direct_audit_aids_v1.py",
        "analysis-v1.json",
        "analysis-v1.log",
        "manual-review-v1.md",
        "results-v1.md",
    )
    critical_hashes = {name: sha256(ROOT / name) for name in critical_names}
    report = {
        "version": "oracle-direct-audit-aids-verification-v1",
        "status": "pass" if not errors else "fail",
        "errors": errors,
        "final_counts": {
            "d0_candidates": sum(row.get("condition") == "D0" for row in candidates.values()),
            "audit_candidates": sum(row.get("condition") != "D0" for row in candidates.values()),
            "judgments": len(judgments),
            "legal_outputs": len(candidates) + len(judgments),
        },
        "attempt_diagnostics": {
            "candidate_provider_errors": sum(row.get("status") == "provider_error" for row in candidate_rows),
            "candidate_retries": analysis.get("retries", {}),
            "pre_inference_judge_schema_errors": sum(row.get("status") == "judge_error" for row in judge_rows),
        },
        "models": freeze["models"],
        "judge": freeze["judge"],
        "opus_calls": 0,
        "critical_sha256": critical_hashes,
    }
    (ROOT / "verification-v1.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    (ROOT / "verification-v1.log").write_text(
        f"status={report['status']}\n"
        f"candidate_cells={len(candidates)}\n"
        f"judgment_cells={len(judgments)}\n"
        f"legal_outputs={len(candidates) + len(judgments)}\n"
        f"candidate_provider_errors={report['attempt_diagnostics']['candidate_provider_errors']}\n"
        f"pre_inference_judge_schema_errors={report['attempt_diagnostics']['pre_inference_judge_schema_errors']}\n"
        "opus_calls=0\n"
        + "".join(f"error={error}\n" for error in errors)
    )
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
