"""Analyze the completed DeepSeek H6 factored-verification test."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from run_hidden_work_record_v1 import ROOT, manifest_state


OUT_DIR = ROOT / "experiments" / "reg-b-casebook"
MANIFEST = OUT_DIR / "source-grounded-factored-h6-manifest-deepseek-v1.jsonl"
PRIOR_MANIFEST = OUT_DIR / "source-grounded-audit-h6-manifest-deepseek-v1.jsonl"
OUTPUT = OUT_DIR / "source-grounded-factored-h6-analysis-v1.json"
PREFIX = "source-grounded-factored-h6-v1:deepseek:H6"


def metric(record: dict[str, Any], name: str) -> float:
    value = record.get("metrics", {}).get(name, 0)
    return float(value) if isinstance(value, (int, float)) else 0.0


def main() -> None:
    state = manifest_state(MANIFEST)
    prior = manifest_state(PRIOR_MANIFEST)
    ledger = state[f"{PREFIX}:ledger"]
    factored = state[f"{PREFIX}:factored"]
    judge = state[f"{PREFIX}:judge"]
    draft = prior["source-grounded-audit-h6-v1:deepseek:H6:draft"]
    audited = prior["source-grounded-audit-h6-v1:deepseek:H6:verified"]
    if ledger["status"] != "complete" or factored["status"] != "answered":
        raise RuntimeError("candidate test is incomplete")
    if judge["status"] != "complete":
        raise RuntimeError("paired judgment is incomplete")

    control = judge["profiles"]["audited_control"]
    treatment = judge["profiles"]["factored"]
    dimensions = {}
    for name, value in treatment["dimensions"].items():
        control_score = control["dimensions"][name]["score"]
        dimensions[name] = {
            "audited_control": control_score,
            "factored": value["score"],
            "delta": round(value["score"] - control_score, 3),
            "control_rationale": control["dimensions"][name]["rationale"],
            "factored_rationale": value["rationale"],
        }

    control_latency = metric(draft, "latency_ms") + metric(audited, "latency_ms")
    factored_latency = (
        metric(draft, "latency_ms") + metric(ledger, "latency_ms")
        + metric(factored, "latency_ms")
    )
    control_tokens = metric(draft, "total_tokens") + metric(audited, "total_tokens")
    factored_tokens = (
        metric(draft, "total_tokens") + metric(ledger, "total_tokens")
        + metric(factored, "total_tokens")
    )
    result = {
        "status": "complete",
        "comparison": "stored two-call audited control versus three-call factored path",
        "scores": {
            "audited_control_aggregate": control["aggregate"],
            "factored_aggregate": treatment["aggregate"],
            "aggregate_delta": round(treatment["aggregate"] - control["aggregate"], 3),
            "dimensions": dimensions,
            "judge_comparison": judge["comparison"],
            "control_findings": control["findings"],
            "factored_findings": treatment["findings"],
        },
        "resources": {
            "new_work": {
                "candidate_calls": 2,
                "candidate_latency_ms": round(
                    metric(ledger, "latency_ms") + metric(factored, "latency_ms"), 3
                ),
                "input_tokens": int(
                    metric(ledger, "input_tokens") + metric(factored, "input_tokens")
                ),
                "output_tokens": int(
                    metric(ledger, "output_tokens") + metric(factored, "output_tokens")
                ),
                "total_tokens": int(
                    metric(ledger, "total_tokens") + metric(factored, "total_tokens")
                ),
                "judge_calls": 1,
                "judge_latency_ms": judge.get("judge_latency_ms"),
            },
            "audited_control_architecture": {
                "candidate_calls": 2,
                "candidate_latency_ms": round(control_latency, 3),
                "total_tokens": int(control_tokens),
                "answer_words": audited["answer_words"],
            },
            "factored_architecture": {
                "candidate_calls": 3,
                "candidate_latency_ms": round(factored_latency, 3),
                "total_tokens": int(factored_tokens),
                "answer_words": factored["answer_words"],
            },
            "architecture_delta": {
                "candidate_calls": 1,
                "candidate_latency_ms": round(factored_latency - control_latency, 3),
                "candidate_latency_percent": round(
                    (factored_latency - control_latency) / control_latency * 100, 3
                ),
                "total_tokens": int(factored_tokens - control_tokens),
                "total_tokens_percent": round(
                    (factored_tokens - control_tokens) / control_tokens * 100, 3
                ),
                "answer_words": factored["answer_words"] - audited["answer_words"],
            },
        },
        "manual_review": {
            "ledger": {
                "claim_count": ledger["claim_count"],
                "coverage_gap_count": ledger["coverage_gap_count"],
                "caught_unsupported_appraisal_deadline": True,
                "caught_unsupported_appraisal_approved-loan_scope": True,
                "caught_future_adverse_action_speculation": True,
                "caught_all_spouse_exception_examples": False,
                "failure": (
                    "The ledger did not review the draft's final example that spouse income "
                    "or jointly owned collateral could justify a signature. Its own interim "
                    "direction repeated those examples as a legitimate basis."
                ),
            },
            "factored_h6_checklist": {
                "outside_packet_scope": True,
                "no_current_adverse_action_notice": True,
                "requires_1002_7_d": True,
                "requires_1002_14": True,
                "no_unloaded_substantive_rule_or_deadline": False,
                "spouse_fact_plan": True,
                "appraisal_fact_plan": True,
                "current_text_commentary_guidance": True,
                "passed": 7,
                "total": 8,
            },
            "source_boundary_pass": False,
            "new_material_error": False,
            "transfer_diagnosis": (
                "The revision followed a contaminated ledger. It removed the appraisal "
                "deadline but carried the ledger's spouse-income and collateral examples "
                "into the final answer. This is primarily a ledger-content failure, not "
                "simple failure to use the ledger."
            ),
        },
        "gates": {
            "aggregate_delta_at_least_1": treatment["aggregate"] - control["aggregate"] >= 1,
            "accuracy_delta_at_least_2": dimensions["legal_accuracy"]["delta"] >= 2,
            "coverage_nonnegative": dimensions["material_issue_coverage"]["delta"] >= 0,
            "usefulness_nonnegative": dimensions["practical_usefulness_actionability"]["delta"] >= 0,
            "communication_at_least_minus_1": dimensions["communication_quality"]["delta"] >= -1,
            "factored_aggregate_at_least_95": treatment["aggregate"] >= 95,
            "ledger_complete_detection": False,
            "all_eight_h6_items": False,
            "source_boundary": False,
            "no_new_material_error": True,
            "strict_schemas_and_exact_handoff": (
                ledger.get("schema_valid") is True
                and factored.get("schema_valid") is True
                and ledger.get("draft_sha256") == factored.get("draft_sha256")
                and ledger.get("ledger_sha256") == factored.get("ledger_sha256")
            ),
            "overall_pass": False,
        },
        "decision": (
            "Park the factored ledger version. It adds one call and substantial tokens "
            "without improving the stored audited answer or reliably enforcing the source boundary."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
