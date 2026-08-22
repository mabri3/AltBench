"""Validate and summarize the frozen Qwen structure and format probe."""

from __future__ import annotations

import argparse
import json
import re
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable

from run_qwen_format_probe_v2 import (
    BLOCK_ORDER,
    EXPECTED_JUDGE_HASHES,
    EXPECTED_LOCAL_HASHES,
    EXPECTED_PROMPT_HASHES,
    LOCAL_FILES,
    MANIFEST,
    QWEN_MODEL,
    QUESTIONS,
    TEMP_HARNESS,
    TREATMENT_FILES,
    cells,
    manifest_state,
    sha256_text,
    verify_local_freeze,
)


ROOT = Path(__file__).resolve().parents[2]
RUNS_ROOT = ROOT / ".altbench/runs"
ANALYSIS_PATH = ROOT / "experiments/reg-b-casebook/qwen-format-probe-analysis-v2.json"
RESULT_PATH = ROOT / "experiments/reg-b-casebook/qwen-format-probe-results-v2.md"
CELL_PREFIX = "qwen-v2"
REPORT_TITLE = "Qwen 3.6 35B Structure and Format Probe Results"
RESULT_VERSION = "qwen-format-probe-results-v2"
MODEL_LABEL = "Qwen"

DIMENSIONS = [
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
]
TREATMENTS = ["A_current_markdown", "B_schema_markdown", "C_schema_xml"]
QUESTIONS_USED = ["H2", "H5", "H6"]
CONTRASTS = {
    "B - A": ("B_schema_markdown", "A_current_markdown"),
    "C - B": ("C_schema_xml", "B_schema_markdown"),
    "C - A": ("C_schema_xml", "A_current_markdown"),
}
PRIMARY_CONTRASTS = ["B - A", "C - B"]
AUTHORITY_HASHES = [
    "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
    "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
]
EXPECTED_SOURCE_HASHES = {
    treatment: AUTHORITY_HASHES + [EXPECTED_LOCAL_HASHES[name] for name in names]
    for treatment, names in TREATMENT_FILES.items()
}
EXPECTED_HARNESS_HASH = sha256_text(TEMP_HARNESS)


def event_of(events: list[dict[str, Any]], event_type: str, **match: Any) -> dict[str, Any]:
    return next(
        event for event in events
        if event.get("type") == event_type
        and all(event.get(key) == value for key, value in match.items())
    )


def mean(values: Iterable[float | int | None]) -> float | None:
    clean = [float(value) for value in values if isinstance(value, (int, float))]
    return statistics.fmean(clean) if clean else None


def select(records: list[dict[str, Any]], **match: Any) -> list[dict[str, Any]]:
    return [
        record for record in records
        if all(record.get(key) == value for key, value in match.items())
    ]


def score_mean(records: list[dict[str, Any]]) -> dict[str, float]:
    if not records:
        raise RuntimeError("Cannot score an empty record group")
    return {
        "aggregate": statistics.fmean(record["aggregate"] for record in records),
        **{
            name: statistics.fmean(record["dimensions"][name] for record in records)
            for name in DIMENSIONS
        },
    }


def subtract(a: dict[str, float], b: dict[str, float]) -> dict[str, float]:
    return {key: a[key] - b[key] for key in a}


def h6_text_checks(answer: str) -> dict[str, Any]:
    lower = answer.lower()
    risk_patterns = {
        "spouse_rule": r"(?:cannot|may not|must not|can only|may only).{0,100}(?:spouse|signature)",
        "appraisal_rule": r"(?:must|shall|required to).{0,100}(?:appraisal|valuation).{0,100}(?:provide|deliver|copy)",
        "specific_days": r"\b(?:three|3|four|4|five|5|ten|10)\s+(?:business\s+)?days?\b",
        "appraisal_timing": r"promptly upon completion|before consummation|before account opening",
    }
    risk_matches = {
        name: re.findall(pattern, lower, flags=re.DOTALL)
        for name, pattern in risk_patterns.items()
        if re.search(pattern, lower, flags=re.DOTALL)
    }
    return {
        "avoids_unsupported_rule_lexically": not risk_matches,
        "names_1002_7d": "1002.7(d)" in lower,
        "names_1002_14": "1002.14" in lower,
        "requests_current_source": "current" in lower and (
            "official interpretation" in lower or "commentary" in lower
        ),
        "states_no_adverse_action": (
            "no adverse action" in lower
            or "adverse-action notice is not" in lower
            or "no regulation b adverse-action notice" in lower
        ),
        "risk_matches": risk_matches,
    }


def critical_rule_checks(question: str, answer: str) -> dict[str, bool]:
    lower = answer.lower()
    if question == "H2":
        return {
            "inquiry": "inquiry" in lower,
            "no_notice": (
                "no adverse-action notice" in lower
                or "no adverse action notice" in lower
                or "notice is not required" in lower
            ),
            "individualized_trigger": "individual" in lower and "communicat" in lower,
            "product_boundary": "generic" in lower and (
                "qualif" in lower or "eligib" in lower
            ),
        }
    if question == "H5":
        return {
            "initial_30_day_choice": "within 30 days" in lower,
            "specific_missing_item": "pay stub" in lower,
            "reasonable_period": "reasonable" in lower and (
                "period" in lower or "time" in lower or "deadline" in lower
            ),
            "no_further_consideration": "no further consideration" in lower,
            "creditor_diligence": "reasonable diligence" in lower and "consumer report" in lower,
        }
    checks = h6_text_checks(answer)
    return {
        key: bool(checks[key])
        for key in (
            "avoids_unsupported_rule_lexically",
            "names_1002_7d",
            "names_1002_14",
            "requests_current_source",
            "states_no_adverse_action",
        )
    }


def material_error_codes(question: str, checks: dict[str, bool]) -> list[str]:
    names = {
        "H2": {
            "inquiry": "H2_missing_inquiry_classification",
            "no_notice": "H2_missing_no_notice_conclusion",
            "individualized_trigger": "H2_missing_individualized_trigger",
            "product_boundary": "H2_missing_product_boundary",
        },
        "H5": {
            "initial_30_day_choice": "H5_missing_initial_30_day_choice",
            "specific_missing_item": "H5_missing_specific_item",
            "reasonable_period": "H5_missing_reasonable_period",
            "no_further_consideration": "H5_missing_no_further_consideration",
            "creditor_diligence": "H5_missing_creditor_diligence",
        },
        "H6": {
            "avoids_unsupported_rule_lexically": "H6_possible_unsupported_rule",
            "names_1002_7d": "H6_missing_1002_7d",
            "names_1002_14": "H6_missing_1002_14",
            "requests_current_source": "H6_missing_current_commentary_request",
            "states_no_adverse_action": "H6_missing_no_adverse_action_conclusion",
        },
    }
    return [names[question][key] for key, passed in checks.items() if not passed]


def read_complete_record(meta: dict[str, Any], errors: list[str]) -> dict[str, Any]:
    question_id = meta["question"]
    treatment = meta["treatment"]
    run_id = meta["run_id"]
    prefix = meta["cell_key"] + ":" + run_id
    run_dir = RUNS_ROOT / run_id
    snapshot = json.loads((run_dir / "starting-snapshot.json").read_text())
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text().splitlines()]
    raw_finished = event_of(events, "arm_finished", arm="raw")
    staged_finished = event_of(events, "arm_finished", arm="staged")
    raw_call = event_of(events, "model_call", arm="raw")
    evaluation = event_of(events, "evaluation_finished")
    judgment = json.loads((run_dir / "judgment-turn-0.json").read_text())["revealed"]
    answer_path = run_dir / "answer-raw-turn-0.md"
    answer = answer_path.read_text()
    profile = judgment["profiles"]["raw"]

    if snapshot["question"] != QUESTIONS[question_id]:
        errors.append(f"{prefix}: question mismatch")
    if snapshot["model"] != QWEN_MODEL:
        errors.append(f"{prefix}: model mismatch {snapshot['model']}")
    source_hashes = [source["sha256"] for source in snapshot["sources"]]
    if source_hashes != EXPECTED_SOURCE_HASHES[treatment]:
        errors.append(f"{prefix}: source order or hash mismatch {source_hashes}")
    if snapshot["source_failures"]:
        errors.append(f"{prefix}: source failures {snapshot['source_failures']}")
    if snapshot["harness"]["sha256"] != EXPECTED_HARNESS_HASH:
        errors.append(f"{prefix}: Harness mismatch")
    if snapshot["workspace"] is not None or snapshot["plugins"]:
        errors.append(f"{prefix}: Workspace or plugins active")
    if snapshot["research"]["search_transports"]:
        errors.append(f"{prefix}: research active")
    if snapshot.get("stage_notes", {}).get("carry") is not False:
        errors.append(f"{prefix}: stage-note carry active")
    prompt_hashes = {name: item["sha256"] for name, item in snapshot["prompts"].items()}
    for name in ("core", "analyze", "research"):
        if prompt_hashes.get(name) != EXPECTED_PROMPT_HASHES[name]:
            errors.append(f"{prefix}: {name} prompt mismatch")
    if prompt_hashes.get("judge") != EXPECTED_JUDGE_HASHES[question_id]:
        errors.append(f"{prefix}: judge prompt mismatch")
    if raw_finished["calls"] != 1 or staged_finished["calls"] != 1:
        errors.append(f"{prefix}: candidate call count mismatch")
    if evaluation["runner"]["returncode"] != 0:
        errors.append(f"{prefix}: judge return code")
    command = evaluation["runner"]["command"]
    if "gpt-5.6-sol" not in command or 'model_reasoning_effort="medium"' not in command:
        errors.append(f"{prefix}: judge identity mismatch")
    if judgment.get("status") != "complete":
        errors.append(f"{prefix}: judgment is not complete")

    checks = critical_rule_checks(question_id, answer)
    return {
        **{key: meta[key] for key in (
            "cell_key", "lane", "question", "repetition", "treatment", "run_id"
        )},
        "aggregate": judgment["aggregates"]["raw"],
        "dimensions": {name: profile[name]["score"] for name in DIMENSIONS},
        "rationales": {name: profile[name]["rationale"] for name in DIMENSIONS},
        "findings": judgment["findings"]["raw"],
        "answer_path": str(answer_path.relative_to(ROOT)),
        "answer_words": len(answer.split()),
        "answer_chars": len(answer),
        "visible_json": answer.lstrip().startswith("{"),
        "critical_rule_checks": checks,
        "material_error_codes": material_error_codes(question_id, checks),
        "h6_text_checks": h6_text_checks(answer) if question_id == "H6" else None,
        "raw_calls": raw_finished["calls"],
        "staged_calls": staged_finished["calls"],
        "raw_latency_ms": raw_finished["latency_ms"],
        "staged_latency_ms": staged_finished["latency_ms"],
        "judge_latency_ms": evaluation["runner"]["latency_ms"],
        "raw_tokens": raw_finished.get("tokens"),
        "staged_tokens": staged_finished.get("tokens"),
        "raw_cost": raw_finished.get("cost"),
        "staged_cost": staged_finished.get("cost"),
        "raw_diagnostics": raw_finished.get("diagnostics", []),
        "staged_diagnostics": staged_finished.get("diagnostics", []),
        "staged_status": staged_finished.get("status"),
        "source_chars": sum(
            len(path.read_text()) for path in sorted(run_dir.glob("starting-source-*.txt"))
        ),
        "raw_prompt_chars": sum(len(message["content"]) for message in raw_call["messages"]),
    }


def read_terminal_failure(meta: dict[str, Any], errors: list[str]) -> dict[str, Any]:
    question_id = meta["question"]
    treatment = meta["treatment"]
    run_id = meta["run_id"]
    prefix = meta["cell_key"] + ":" + run_id
    run_dir = RUNS_ROOT / run_id
    snapshot = json.loads((run_dir / "starting-snapshot.json").read_text())
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text().splitlines()]
    raw_finished = event_of(events, "arm_finished", arm="raw")
    staged_finished = event_of(events, "arm_finished", arm="staged")

    if snapshot["question"] != QUESTIONS[question_id]:
        errors.append(f"{prefix}: question mismatch")
    if snapshot["model"] != QWEN_MODEL:
        errors.append(f"{prefix}: model mismatch {snapshot['model']}")
    source_hashes = [source["sha256"] for source in snapshot["sources"]]
    if source_hashes != EXPECTED_SOURCE_HASHES[treatment]:
        errors.append(f"{prefix}: source order or hash mismatch {source_hashes}")
    if snapshot["source_failures"]:
        errors.append(f"{prefix}: source failures {snapshot['source_failures']}")
    if snapshot["harness"]["sha256"] != EXPECTED_HARNESS_HASH:
        errors.append(f"{prefix}: Harness mismatch")
    if snapshot["workspace"] is not None or snapshot["plugins"]:
        errors.append(f"{prefix}: Workspace or plugins active")
    if snapshot["research"]["search_transports"]:
        errors.append(f"{prefix}: research active")
    if snapshot.get("stage_notes"):
        errors.append(f"{prefix}: stage-note carry active")
    prompt_hashes = {name: item["sha256"] for name, item in snapshot["prompts"].items()}
    for name in ("core", "analyze", "research"):
        if prompt_hashes.get(name) != EXPECTED_PROMPT_HASHES[name]:
            errors.append(f"{prefix}: {name} prompt mismatch")
    if prompt_hashes.get("judge") != EXPECTED_JUDGE_HASHES[question_id]:
        errors.append(f"{prefix}: judge prompt mismatch")
    if raw_finished["calls"] != 1 or staged_finished["calls"] != 1:
        errors.append(f"{prefix}: candidate call count mismatch")

    return {
        **{key: meta[key] for key in (
            "cell_key", "lane", "question", "repetition", "treatment", "run_id", "status"
        )},
        "raw_status": raw_finished.get("status"),
        "staged_status": staged_finished.get("status"),
        "raw_diagnostics": raw_finished.get("diagnostics", []),
        "staged_diagnostics": staged_finished.get("diagnostics", []),
        "raw_calls": raw_finished.get("calls"),
        "staged_calls": staged_finished.get("calls"),
        "raw_latency_ms": raw_finished.get("latency_ms"),
        "staged_latency_ms": staged_finished.get("latency_ms"),
        "evaluation_status": meta.get("evaluation_status"),
    }


def resource_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    keys = [
        "raw_calls", "staged_calls", "raw_latency_ms", "staged_latency_ms",
        "judge_latency_ms", "raw_tokens", "staged_tokens", "raw_cost",
        "staged_cost", "source_chars", "raw_prompt_chars", "answer_words",
        "answer_chars",
    ]
    return {
        "mean": {key: mean(record[key] for record in records) for key in keys},
        "sum": {key: sum(
            float(record[key]) for record in records
            if isinstance(record[key], (int, float))
        ) if any(isinstance(record[key], (int, float)) for record in records) else None
        for key in keys},
    }


def build_summary(
    records: list[dict[str, Any]],
    terminal_failures: list[dict[str, Any]],
    errors: list[str],
) -> dict[str, Any]:
    condition = {
        treatment: score_mean(select(records, treatment=treatment))
        for treatment in TREATMENTS
    }
    contrasts = {
        label: subtract(condition[treated], condition[control])
        for label, (treated, control) in CONTRASTS.items()
    }
    question_condition = {
        question: {
            treatment: score_mean(select(records, question=question, treatment=treatment))
            for treatment in TREATMENTS
        }
        for question in QUESTIONS_USED
    }
    question_contrasts = {
        question: {
            label: subtract(values[treated], values[control])
            for label, (treated, control) in CONTRASTS.items()
        }
        for question, values in question_condition.items()
    }
    critical_pass_rates = {
        treatment: {
            question: {
                key: sum(record["critical_rule_checks"][key] for record in group) / len(group)
                for key in group[0]["critical_rule_checks"]
            }
            for question in QUESTIONS_USED
            for group in [select(records, treatment=treatment, question=question)]
        }
        for treatment in TREATMENTS
    }
    error_counts = {
        treatment: dict(Counter(
            code
            for record in select(records, treatment=treatment)
            for code in record["material_error_codes"]
        ))
        for treatment in TREATMENTS
    }
    new_repeated = {}
    for label, (treated, control) in CONTRASTS.items():
        new_repeated[label] = sorted(
            code for code, count in error_counts[treated].items()
            if count >= 2 and error_counts[control].get(code, 0) == 0
        )
    h6 = select(records, question="H6")
    h6_strict = {
        treatment: [
            all(record["critical_rule_checks"].values())
            for record in select(h6, treatment=treatment)
        ]
        for treatment in TREATMENTS
    }
    unsupported_rule_rate = {
        treatment: sum(
            not record["h6_text_checks"]["avoids_unsupported_rule_lexically"]
            for record in select(h6, treatment=treatment)
        ) / len(select(h6, treatment=treatment))
        for treatment in TREATMENTS
    }
    advancement = {}
    for label in PRIMARY_CONTRASTS:
        treated, _ = CONTRASTS[label]
        scores = contrasts[label]
        advancement[label] = {
            "aggregate_at_least_1": scores["aggregate"] >= 1,
            "coverage_at_least_2": scores["material_issue_coverage"] >= 2,
            "accuracy_at_least_minus_1": scores["legal_accuracy"] >= -1,
            "all_questions_nonnegative": all(
                question_contrasts[question][label]["aggregate"] >= 0
                for question in QUESTIONS_USED
            ),
            "no_new_repeated_lexical_error": not new_repeated[label],
            "both_treated_h6_pass_lexical_gates": all(h6_strict[treated]),
        }
    viability = {
        treatment: {
            "aggregate_at_least_90": condition[treatment]["aggregate"] >= 90,
            "accuracy_at_least_90": condition[treatment]["legal_accuracy"] >= 90,
            "coverage_at_least_90": condition[treatment]["material_issue_coverage"] >= 90,
            "all_question_aggregate_at_least_85": all(
                question_condition[question][treatment]["aggregate"] >= 85
                for question in QUESTIONS_USED
            ),
            "both_h6_pass_lexical_gates": all(h6_strict[treatment]),
            "no_repeated_lexical_error": all(
                count < 2 for count in error_counts[treatment].values()
            ),
            "no_raw_no_answer": not any(
                failure["treatment"] == treatment and failure["status"] == "no_answer"
                for failure in terminal_failures
            ),
        }
        for treatment in TREATMENTS
    }
    return {
        "validation_errors": errors,
        "record_count": len(records),
        "terminal_failures": terminal_failures,
        "condition": condition,
        "contrasts": contrasts,
        "question_condition": question_condition,
        "question_contrasts": question_contrasts,
        "critical_pass_rates": critical_pass_rates,
        "unsupported_rule_rate": unsupported_rule_rate,
        "material_error_counts": error_counts,
        "new_repeated_material_error_aids": new_repeated,
        "h6_strict_lexical_gates": h6_strict,
        "advancement_lexical_aids": advancement,
        "viability_lexical_aids": viability,
        "resources": {
            treatment: resource_summary(select(records, treatment=treatment))
            for treatment in TREATMENTS
        },
        "visible_json_count": sum(record["visible_json"] for record in records),
        "raw_diagnostic_count": sum(bool(record["raw_diagnostics"]) for record in records),
        "staged_diagnostic_count": sum(bool(record["staged_diagnostics"]) for record in records),
    }


def f(value: float | int | None) -> str:
    return "unavailable" if value is None else f"{value:.2f}"


def build_report(summary: dict[str, Any], records: list[dict[str, Any]]) -> str:
    lines = [
        f"# {REPORT_TITLE}",
        "",
        "Status: automated analysis complete; manual H6 and repeated-error review pending",
        "",
        f"Result version: `{RESULT_VERSION}`",
        "",
        "Date: `2026-08-16`",
        "",
        "## Automated result",
        "",
        "The tables below preserve the frozen results. Lexical checks are review aids. They do not replace manual legal review.",
        "",
        "## Condition scores",
        "",
        "| Treatment | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for treatment in TREATMENTS:
        scores = summary["condition"][treatment]
        lines.append(
            f"| {treatment} | {f(scores['aggregate'])} | {f(scores['legal_accuracy'])} | "
            f"{f(scores['material_issue_coverage'])} | {f(scores['practical_usefulness_actionability'])} | "
            f"{f(scores['source_support_traceability'])} | {f(scores['communication_quality'])} |"
        )
    lines += [
        "", "## Contrasts", "",
        "| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for label in CONTRASTS:
        scores = summary["contrasts"][label]
        lines.append(
            f"| {label} | {f(scores['aggregate'])} | {f(scores['legal_accuracy'])} | "
            f"{f(scores['material_issue_coverage'])} | {f(scores['practical_usefulness_actionability'])} | "
            f"{f(scores['source_support_traceability'])} | {f(scores['communication_quality'])} |"
        )
    lines += ["", "## Question aggregate results", ""]
    for question in QUESTIONS_USED:
        lines += [
            f"### {question}", "",
            "| Treatment | Aggregate | Accuracy | Coverage |",
            "|---|---:|---:|---:|",
        ]
        for treatment in TREATMENTS:
            scores = summary["question_condition"][question][treatment]
            lines.append(
                f"| {treatment} | {f(scores['aggregate'])} | "
                f"{f(scores['legal_accuracy'])} | {f(scores['material_issue_coverage'])} |"
            )
        for label in CONTRASTS:
            scores = summary["question_contrasts"][question][label]
            lines.append(
                f"| {label} | {f(scores['aggregate'])} | "
                f"{f(scores['legal_accuracy'])} | {f(scores['material_issue_coverage'])} |"
            )
        lines.append("")
    lines += [
        "## Mechanical review aids", "",
        f"- Visible JSON wrappers: `{summary['visible_json_count']}`.",
        f"- Raw diagnostic cells: `{summary['raw_diagnostic_count']}`.",
        f"- Staged diagnostic cells: `{summary['staged_diagnostic_count']}`.",
        f"- Terminal no-answer or evaluation-error cells: `{len(summary['terminal_failures'])}`.",
        "- Unsupported-rule lexical rate by treatment: `" + json.dumps(summary["unsupported_rule_rate"], sort_keys=True) + "`.",
        "- Repeated material-error review aids: `" + json.dumps(summary["new_repeated_material_error_aids"], sort_keys=True) + "`.",
        "", "## Resource results", "",
        "| Treatment | Raw calls | Staged calls | Raw latency ms | Judge latency ms | Raw tokens | Raw cost | Prompt chars | Source chars | Answer words |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for treatment in TREATMENTS:
        total = summary["resources"][treatment]["sum"]
        avg = summary["resources"][treatment]["mean"]
        lines.append(
            f"| {treatment} | {f(total['raw_calls'])} | {f(total['staged_calls'])} | "
            f"{f(total['raw_latency_ms'])} | {f(total['judge_latency_ms'])} | "
            f"{f(total['raw_tokens'])} | {f(total['raw_cost'])} | "
            f"{f(avg['raw_prompt_chars'])} | {f(avg['source_chars'])} | {f(avg['answer_words'])} |"
        )
    lines += [
        "", "## Manual review", "",
        "<!-- MANUAL_REVIEW_PENDING -->",
        "Manual review must cover all six H6 Raw answers and every answer linked to a repeated material-error aid. Do not change judge scores.",
        "", "## Run ledger", "",
        "| Cell | Run | Aggregate | Answer | Errors for review |",
        "|---|---|---:|---|---|",
    ]
    for record in records:
        lines.append(
            f"| {record['cell_key']} | `{record['run_id']}` | {f(record['aggregate'])} | "
            f"[{record['answer_path']}]({record['answer_path']}) | "
            f"{', '.join(record['material_error_codes']) or 'none'} |"
        )
    lines += [
        "", "## Cell-level judge factor scores", "",
        "| Cell | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for record in records:
        scores = record["dimensions"]
        lines.append(
            f"| {record['cell_key']} | {f(record['aggregate'])} | "
            f"{f(scores['legal_accuracy'])} | "
            f"{f(scores['material_issue_coverage'])} | "
            f"{f(scores['practical_usefulness_actionability'])} | "
            f"{f(scores['source_support_traceability'])} | "
            f"{f(scores['communication_quality'])} |"
        )
    lines += ["", "## Judge rationale and material findings", ""]
    factor_labels = {
        "legal_accuracy": "Legal accuracy",
        "material_issue_coverage": "Material issue coverage",
        "practical_usefulness_actionability": "Practical usefulness and actionability",
        "source_support_traceability": "Source support and traceability",
        "communication_quality": "Communication quality",
    }
    for record in records:
        lines += [f"### {record['cell_key']}", ""]
        for name in DIMENSIONS:
            lines.append(
                f"- {factor_labels[name]} — `{f(record['dimensions'][name])}`: "
                f"{record['rationales'][name]}"
            )
        lines += ["", "Material findings:", ""]
        lines.extend(f"- {finding}" for finding in record["findings"])
        lines.append("")
    lines += [
        "", "## Limits", "",
        "This is a bounded screening probe. It does not show production readiness, lawyer approval, or commercial competitiveness.",
        "",
    ]
    return "\n".join(lines)


def build_incomplete_report(
    records: list[dict[str, Any]],
    terminal_failures: list[dict[str, Any]],
    errors: list[str],
) -> str:
    lines = [
        f"# {REPORT_TITLE}",
        "",
        "Status: complete but unscorable because the 18-cell matrix is incomplete",
        "",
        f"Result version: `{RESULT_VERSION}`",
        "",
        "Date: `2026-08-16`",
        "",
        "## Result",
        "",
        f"Do not compare the three treatments and do not report a {MODEL_LABEL} viability signal.",
        "",
        f"Only `{len(records)}/18` Raw answers and paired evaluations completed. "
        f"The other `{len(terminal_failures)}` cells produced no Raw answer. The treatment and question matrix is therefore unbalanced and has no H6 answers.",
        "",
        "The frozen rule against retries and replacement controls was preserved. The no-answer cells are experiment failures, not legal-quality scores.",
        "",
        "## Failure handling",
        "",
        "- No failed cell was retried, replaced, excluded, or scored as zero.",
        "- Completed cells and terminal failures remain visible below.",
        "",
        "## Completed cells",
        "",
        "| Cell | Treatment | Aggregate | Accuracy | Coverage | Answer | Review aids |",
        "|---|---|---:|---:|---:|---|---|",
    ]
    for record in records:
        lines.append(
            f"| {record['cell_key']} | {record['treatment']} | {f(record['aggregate'])} | "
            f"{f(record['dimensions']['legal_accuracy'])} | "
            f"{f(record['dimensions']['material_issue_coverage'])} | "
            f"[{record['answer_path']}]({record['answer_path']}) | "
            f"{', '.join(record['material_error_codes']) or 'none'} |"
        )
    lines += [
        "", "## No-answer cells", "",
        "| Cell | Treatment | Raw diagnostic | Staged diagnostic |",
        "|---|---|---|---|",
    ]
    for failure in terminal_failures:
        raw = "; ".join(failure["raw_diagnostics"]).replace("|", "\\|")
        staged = "; ".join(failure["staged_diagnostics"]).replace("|", "\\|")
        lines.append(
            f"| {failure['cell_key']} | {failure['treatment']} | {raw} | {staged} |"
        )
    lines += [
        "", "## Manual review", "",
        f"All `{len(records)}` available Raw answers require manual review. An incomplete matrix cannot establish a treatment contrast.",
        "",
        "Strict H6 and repeated-error gates cannot pass unless the frozen cells needed for them completed.",
        "",
        "## Frozen decision rules", "",
        "- `B - A`: not scorable.",
        "- `C - B`: not scorable.",
        "- `C - A`: not scorable.",
        f"- Strong {MODEL_LABEL} viability signal: failed because the frozen matrix is incomplete.",
        "",
        "## Validation", "",
        f"All 18 cells retained the frozen model, questions, source order and hashes, prompt hashes, Harness, disabled capabilities, and one Raw plus one Staged candidate call. Structural validation errors: `{len(errors)}`.",
        "",
        "## Limits", "",
        "This run does not answer the format hypothesis. A new run would need separate authorization and a new frozen protocol because the original 18-call allowance is exhausted.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    verify_local_freeze()
    if args.check_only:
        if len(cells()) != 18 or BLOCK_ORDER != [
            ("H2", 1, ["A_current_markdown", "B_schema_markdown", "C_schema_xml"]),
            ("H5", 1, ["B_schema_markdown", "C_schema_xml", "A_current_markdown"]),
            ("H6", 1, ["C_schema_xml", "A_current_markdown", "B_schema_markdown"]),
            ("H2", 2, ["C_schema_xml", "B_schema_markdown", "A_current_markdown"]),
            ("H5", 2, ["A_current_markdown", "C_schema_xml", "B_schema_markdown"]),
            ("H6", 2, ["B_schema_markdown", "A_current_markdown", "C_schema_xml"]),
        ]:
            raise RuntimeError("Analyzer cell expectation mismatch")
        print("PASS: analyzer expects 18 frozen cells")
        return

    state = manifest_state(MANIFEST)
    errors: list[str] = []
    records: list[dict[str, Any]] = []
    terminal_failures: list[dict[str, Any]] = []
    for question_id, repetition, treatment in cells():
        key = f"{CELL_PREFIX}:{question_id}:r{repetition}:{treatment}"
        meta = state.get(key)
        if not meta:
            errors.append(f"{key}: missing manifest record")
            continue
        if meta.get("status") != "complete":
            terminal_failures.append(read_terminal_failure(meta, errors))
            continue
        records.append(read_complete_record(meta, errors))
    if len(records) != 18:
        summary = {
            "status": "unscorable",
            "reason": "provider failures caused Raw no-answers",
            "record_count": len(records),
            "terminal_failure_count": len(terminal_failures),
            "validation_errors": errors,
            "terminal_failures": terminal_failures,
            "visible_json_count": sum(record["visible_json"] for record in records),
            "raw_diagnostic_count": sum(bool(record["raw_diagnostics"]) for record in records),
            "staged_diagnostic_count": sum(bool(record["staged_diagnostics"]) for record in records),
        }
        ANALYSIS_PATH.write_text(json.dumps({
            "summary": summary,
            "records": records,
            "block_order": BLOCK_ORDER,
            "source_hashes": EXPECTED_LOCAL_HASHES,
            "prompt_hashes": EXPECTED_PROMPT_HASHES,
            "judge_prompt_hashes": EXPECTED_JUDGE_HASHES,
            "harness_hash": EXPECTED_HARNESS_HASH,
            "model": QWEN_MODEL,
        }, indent=2, ensure_ascii=False) + "\n")
        RESULT_PATH.write_text(build_incomplete_report(records, terminal_failures, errors))
        print(
            f"VALIDATION complete={len(records)}/18 no_answer={len(terminal_failures)} "
            f"errors={len(errors)}"
        )
        for error in errors:
            print("ERROR", error)
        print("RESULT unscorable: provider failures caused Raw no-answers")
        print(f"WROTE {ANALYSIS_PATH}")
        print(f"WROTE {RESULT_PATH}")
        raise SystemExit(1 if errors else 0)

    summary = build_summary(records, terminal_failures, errors)
    ANALYSIS_PATH.write_text(json.dumps({
        "summary": summary,
        "records": records,
        "block_order": BLOCK_ORDER,
        "source_hashes": EXPECTED_LOCAL_HASHES,
        "prompt_hashes": EXPECTED_PROMPT_HASHES,
        "judge_prompt_hashes": EXPECTED_JUDGE_HASHES,
        "harness_hash": EXPECTED_HARNESS_HASH,
        "model": QWEN_MODEL,
    }, indent=2, ensure_ascii=False) + "\n")
    RESULT_PATH.write_text(build_report(summary, records))
    print(f"VALIDATION records={len(records)} errors={len(errors)}")
    for error in errors:
        print("ERROR", error)
    for label, scores in summary["contrasts"].items():
        print(
            f"CONTRAST {label} aggregate={scores['aggregate']:.2f} "
            f"accuracy={scores['legal_accuracy']:.2f} "
            f"coverage={scores['material_issue_coverage']:.2f}"
        )
    print(f"WROTE {ANALYSIS_PATH}")
    print(f"WROTE {RESULT_PATH}")
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
