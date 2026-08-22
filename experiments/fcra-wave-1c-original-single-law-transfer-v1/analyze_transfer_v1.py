"""Create the machine-readable analysis for the frozen transfer run."""
from __future__ import annotations

import json
from pathlib import Path
from statistics import mean
from typing import Any


HERE = Path(__file__).resolve().parent
QUESTIONS = ("W1C-DENIAL", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")
LANES = ("luna", "gemini")
DIMS = (
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
)


def profile(question: str, lane: str) -> dict[str, Any]:
    path = HERE / "run-v1" / "judge" / question / "attempt-1" / "normalized.json"
    return json.loads(path.read_text(encoding="utf-8"))["profiles"][lane]


def candidate_metrics(lane: str) -> dict[str, Any]:
    path = HERE / f"candidate-manifest-{lane}-v1.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    answered = [row for row in rows if row.get("status") == "answered"]
    token_fields = ("input_tokens", "output_tokens", "reasoning_output_tokens", "total_tokens", "cached_input_tokens")
    tokens = {
        field: sum((row.get("metrics") or {}).get(field, 0) or 0 for row in answered)
        for field in token_fields
    }
    return {
        "answered_calls": len(answered),
        "technical_retries": sum(row.get("attempt", 1) > 1 for row in answered),
        "summed_call_latency_ms": round(sum(row["latency_ms"] for row in answered), 3),
        "provider_reported_tokens": tokens if any(tokens.values()) else None,
    }


def averages(lane: str, questions: tuple[str, ...]) -> dict[str, Any]:
    return {
        "aggregate": round(mean(profile(q, lane)["aggregate"] for q in questions), 3),
        "dimensions": {
            dim: round(mean(profile(q, lane)["dimensions"][dim]["score"] for q in questions), 3)
            for dim in DIMS
        },
    }


def main() -> None:
    cells: dict[str, Any] = {}
    for question in QUESTIONS:
        cells[question] = {}
        for lane in LANES:
            value = profile(question, lane)
            gate = json.loads((HERE / "run-v1" / lane / question / "final" / "field-gate.json").read_text(encoding="utf-8"))
            cells[question][lane] = {
                "aggregate": value["aggregate"],
                "dimensions": {dim: value["dimensions"][dim]["score"] for dim in DIMS},
                "required_items": {
                    status: sum(item["status"] == status for item in value["required_items"])
                    for status in ("correct", "partial", "incorrect", "not_addressed")
                },
                "guards_passed": sum(item["status"] == "passed" for item in value["critical_guards"]),
                "guards_total": len(value["critical_guards"]),
                "field_gate_passed": gate["passed"],
                "field_gate_errors": gate["errors"],
                "final_words": gate["words"],
                "material_legal_errors": value["material_legal_errors"],
                "material_omissions": value["material_omissions"],
            }

    result = {
        "schema_version": 1,
        "experiment_id": "fcra-wave-1c-original-single-law-transfer-v1",
        "status": "complete",
        "sample_warning": "One run per model-question cell. Directional evidence only.",
        "cells": cells,
        "means": {
            lane: {
                "all_questions": averages(lane, QUESTIONS),
                "multi_law": averages(lane, QUESTIONS[:2]),
                "single_law": averages(lane, QUESTIONS[2:]),
            }
            for lane in LANES
        },
        "quality_leader": {
            "lane": "luna",
            "mean_aggregate": averages("luna", QUESTIONS)["aggregate"],
            "question_wins": 3,
            "opponent_mean_aggregate": averages("gemini", QUESTIONS)["aggregate"],
            "opponent_question_wins": 1,
        },
        "required_item_summary": {
            lane: {
                "correct": sum(cells[q][lane]["required_items"]["correct"] for q in QUESTIONS),
                "partial": sum(cells[q][lane]["required_items"]["partial"] for q in QUESTIONS),
                "incorrect": sum(cells[q][lane]["required_items"]["incorrect"] for q in QUESTIONS),
                "not_addressed": sum(cells[q][lane]["required_items"]["not_addressed"] for q in QUESTIONS),
                "total": sum(sum(cells[q][lane]["required_items"].values()) for q in QUESTIONS),
            }
            for lane in LANES
        },
        "critical_guard_summary": {
            lane: {
                "passed": sum(cells[q][lane]["guards_passed"] for q in QUESTIONS),
                "total": sum(cells[q][lane]["guards_total"] for q in QUESTIONS),
            }
            for lane in LANES
        },
        "candidate_metrics": {lane: candidate_metrics(lane) for lane in LANES},
        "judge_calls": 4,
        "findings": [
            "Luna leads the four-question directional mean and wins three questions; Gemini wins W1C-DENIAL.",
            "Both models pass every critical guard. Luna has more fully correct required items (27/30 versus 22/30).",
            "Both models are stronger on the FCRA-only control than on the Regulation B-only control.",
            "The data do not show a general Gemini multi-law collapse: Gemini's multi-law mean exceeds its single-law mean in this unmatched set.",
            "Luna's W1C-DENIAL loss begins in integration, where it converts fixed facts into unresolved facts and fails to resolve the supported combined-document rule.",
            "Gemini's RB-02 loss includes fact drift and foreign-law expansion despite a single-law boundary.",
            "The Regulation B candidate packets include section 1002.12 material that is absent from the judge authority packet. Judge penalties for using that supplied retention rule are a setup/evaluator-alignment limitation, not candidate hallucination.",
            "Luna's W1C-ACCOUNT field gate fails because two evidence quotes contain ellipsis or citation text not present verbatim in the final prose; the legal prose itself was judged strong.",
        ],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
