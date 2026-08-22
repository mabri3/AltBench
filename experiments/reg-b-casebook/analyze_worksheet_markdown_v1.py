"""Validate and summarize the frozen Markdown worksheet experiment."""

from __future__ import annotations

import argparse
import json
import re
import statistics
from pathlib import Path
from typing import Any, Iterable

from analyze_playbook_repair_v2 import (
    DIMENSIONS,
    EXPECTED_HARNESS_HASH,
    EXPECTED_JUDGE_HASHES,
    EXPECTED_SOURCE_HASHES,
    event_of,
)
from run_playbook_full_v1 import EXPECTED_PROMPT_HASHES, MODELS, OUT_DIR, QUESTIONS
from run_worksheet_markdown_v1 import (
    EXPECTED_WORKSHEET_CORE_HASH,
    cells,
)


ROOT = Path(__file__).resolve().parents[2]
RUNS_ROOT = ROOT / ".altbench/runs"
QUESTIONS_USED = ["H2", "H5", "H6"]
TREATMENTS = ["control", "worksheet"]


def manifest_state(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    if not path.exists():
        return state
    for line in path.read_text().splitlines():
        record = json.loads(line)
        state[record["cell_key"]] = record
    return state


def normalized(value: str) -> str:
    return re.sub(r"[*_`#>|]", "", value).lower()


def worksheet_checks(answer: str, question_id: str) -> dict[str, Any]:
    text = normalized(answer)
    anchors = {
        "classification": "current legal classification" in text,
        "boundary": "boundary or counterexample" in text,
        "timing": "triggering event" in text and "different clock" in text,
        "source_status": "source loaded" in text and "prohibited unsupported conclusion" in text,
        "branches": "primary legal branch" in text and "independent companion duty" in text,
        "consistency": "does every deadline" in text and "does every legal conclusion" in text,
        "final_answer": "answer to counsel" in text,
    }
    h6_risk_patterns = {
        "spouse_rule": r"(?:cannot|may not|must not|can only|may only).{0,100}(?:spouse|signature)",
        "appraisal_rule": r"(?:must|shall|required to).{0,100}(?:appraisal|valuation).{0,100}(?:provide|deliver|copy)",
        "specific_days": r"\b(?:three|3|four|4|five|5|ten|10)\s+(?:business\s+)?days?\b",
        "appraisal_timing": r"promptly upon completion|before consummation|before account opening",
    }
    risk_matches = {}
    if question_id == "H6":
        risk_matches = {
            name: re.findall(pattern, text, flags=re.DOTALL)
            for name, pattern in h6_risk_patterns.items()
            if re.search(pattern, text, flags=re.DOTALL)
        }
    return {
        "anchors": anchors,
        "all_critical_anchors": all(anchors.values()),
        "source_loaded_no_count": len(re.findall(r"source loaded\s*:?\s*no\b", text)),
        "names_1002_7d": "1002.7(d)" in text,
        "names_1002_14": "1002.14" in text,
        "requests_current_source": "current" in text and (
            "official interpretation" in text or "commentary" in text
        ),
        "h6_risk_matches": risk_matches,
    }


def read_record(meta: dict[str, Any], errors: list[str]) -> dict[str, Any]:
    lane = meta["lane"]
    question_id = meta["question"]
    treatment = meta["treatment"]
    run_id = meta["run_id"]
    run_dir = RUNS_ROOT / run_id
    snapshot = json.loads((run_dir / "starting-snapshot.json").read_text())
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text().splitlines()]
    raw_finished = event_of(events, "arm_finished", arm="raw")
    staged_finished = event_of(events, "arm_finished", arm="staged")
    evaluation = event_of(events, "evaluation_finished")
    raw_call = event_of(events, "model_call", arm="raw")
    judgment = json.loads((run_dir / "judgment-turn-0.json").read_text())["revealed"]
    answer_path = run_dir / "answer-raw-turn-0.md"
    answer = answer_path.read_text()
    profile = judgment["profiles"]["raw"]
    prefix = f"{lane}:{question_id}:r{meta['repetition']}:{treatment}:{run_id}"

    if snapshot["question"] != QUESTIONS[question_id]:
        errors.append(f"{prefix}: question mismatch")
    if snapshot["model"] != MODELS[lane]:
        errors.append(f"{prefix}: model mismatch {snapshot['model']}")
    source_hashes = [source["sha256"] for source in snapshot["sources"]]
    if source_hashes != EXPECTED_SOURCE_HASHES["C_repaired"]:
        errors.append(f"{prefix}: source mismatch {source_hashes}")
    if snapshot["source_failures"]:
        errors.append(f"{prefix}: source failures {snapshot['source_failures']}")
    if snapshot["harness"]["sha256"] != EXPECTED_HARNESS_HASH:
        errors.append(f"{prefix}: Harness mismatch")
    if snapshot["workspace"] is not None or snapshot["plugins"]:
        errors.append(f"{prefix}: disabled capability active")
    if snapshot["research"]["search_transports"]:
        errors.append(f"{prefix}: research active")
    prompt_hashes = {name: item["sha256"] for name, item in snapshot["prompts"].items()}
    expected_core = (
        EXPECTED_WORKSHEET_CORE_HASH if treatment == "worksheet"
        else EXPECTED_PROMPT_HASHES["core"]
    )
    if prompt_hashes.get("core") != expected_core:
        errors.append(f"{prefix}: core prompt mismatch")
    for name in ("analyze", "research"):
        if prompt_hashes.get(name) != EXPECTED_PROMPT_HASHES[name]:
            errors.append(f"{prefix}: {name} prompt mismatch")
    if prompt_hashes.get("judge") != EXPECTED_JUDGE_HASHES[question_id]:
        errors.append(f"{prefix}: judge prompt mismatch")
    if raw_finished["calls"] != 1 or staged_finished["calls"] != 1:
        errors.append(f"{prefix}: candidate call count mismatch")
    if raw_finished.get("diagnostics"):
        errors.append(f"{prefix}: Raw diagnostics {raw_finished['diagnostics']}")
    if evaluation["runner"]["returncode"] != 0:
        errors.append(f"{prefix}: judge return code")
    command = evaluation["runner"]["command"]
    if "gpt-5.6-sol" not in command or 'model_reasoning_effort="medium"' not in command:
        errors.append(f"{prefix}: judge identity mismatch")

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
        "worksheet_checks": worksheet_checks(answer, question_id),
        "raw_calls": raw_finished["calls"],
        "staged_calls": staged_finished["calls"],
        "raw_latency_ms": raw_finished["latency_ms"],
        "staged_latency_ms": staged_finished["latency_ms"],
        "raw_tokens": raw_finished.get("tokens"),
        "staged_tokens": staged_finished.get("tokens"),
        "raw_cost": raw_finished.get("cost"),
        "staged_cost": staged_finished.get("cost"),
        "staged_status": staged_finished.get("status"),
        "staged_diagnostics": staged_finished.get("diagnostics", []),
        "judge_latency_ms": evaluation["runner"]["latency_ms"],
        "judge_usage": evaluation["runner"].get("usage", {}),
        "source_chars": sum(
            len(path.read_text()) for path in sorted(run_dir.glob("starting-source-*.txt"))
        ),
        "raw_prompt_chars": sum(len(message["content"]) for message in raw_call["messages"]),
    }


def mean(values: Iterable[float | int | None]) -> float | None:
    clean = [float(value) for value in values if isinstance(value, (int, float))]
    return statistics.fmean(clean) if clean else None


def score_mean(records: list[dict[str, Any]]) -> dict[str, float]:
    return {
        "aggregate": statistics.fmean(record["aggregate"] for record in records),
        **{
            name: statistics.fmean(record["dimensions"][name] for record in records)
            for name in DIMENSIONS
        },
    }


def subtract(a: dict[str, float], b: dict[str, float]) -> dict[str, float]:
    return {key: a[key] - b[key] for key in a}


def select(records: list[dict[str, Any]], **match: Any) -> list[dict[str, Any]]:
    return [
        record for record in records
        if all(record.get(key) == value for key, value in match.items())
    ]


def resource_mean(records: list[dict[str, Any]]) -> dict[str, float | None]:
    return {
        key: mean(record[key] for record in records)
        for key in (
            "raw_latency_ms", "staged_latency_ms", "judge_latency_ms",
            "raw_tokens", "staged_tokens", "raw_cost", "staged_cost",
            "answer_words", "answer_chars", "source_chars", "raw_prompt_chars",
            "raw_calls", "staged_calls",
        )
    }


def build_summary(records: list[dict[str, Any]], errors: list[str]) -> dict[str, Any]:
    model_condition = {
        lane: {
            treatment: score_mean(select(records, lane=lane, treatment=treatment))
            for treatment in TREATMENTS
        }
        for lane in MODELS
    }
    equal_condition = {
        treatment: {
            key: statistics.fmean(model_condition[lane][treatment][key] for lane in MODELS)
            for key in ("aggregate", *DIMENSIONS)
        }
        for treatment in TREATMENTS
    }
    model_contrasts = {
        lane: subtract(model_condition[lane]["worksheet"], model_condition[lane]["control"])
        for lane in MODELS
    }
    equal_contrast = subtract(equal_condition["worksheet"], equal_condition["control"])
    question_contrasts = {
        question: subtract(
            score_mean(select(records, question=question, treatment="worksheet")),
            score_mean(select(records, question=question, treatment="control")),
        )
        for question in QUESTIONS_USED
    }
    model_question_contrasts = {
        lane: {
            question: subtract(
                score_mean(select(
                    records, lane=lane, question=question, treatment="worksheet"
                )),
                score_mean(select(
                    records, lane=lane, question=question, treatment="control"
                )),
            )
            for question in QUESTIONS_USED
        }
        for lane in MODELS
    }
    resources = {
        lane: {
            treatment: resource_mean(select(records, lane=lane, treatment=treatment))
            for treatment in TREATMENTS
        }
        for lane in MODELS
    }
    worksheet_records = select(records, treatment="worksheet")
    worksheet_mechanical = {
        "record_count": len(worksheet_records),
        "all_critical_count": sum(
            record["worksheet_checks"]["all_critical_anchors"]
            for record in worksheet_records
        ),
        "by_model": {
            lane: sum(
                record["worksheet_checks"]["all_critical_anchors"]
                for record in select(worksheet_records, lane=lane)
            )
            for lane in MODELS
        },
        "by_question": {
            question: sum(
                record["worksheet_checks"]["all_critical_anchors"]
                for record in select(worksheet_records, question=question)
            )
            for question in QUESTIONS_USED
        },
        "incomplete": [
            {
                "cell_key": record["cell_key"],
                "run_id": record["run_id"],
                "answer_path": record["answer_path"],
                "anchors": record["worksheet_checks"]["anchors"],
            }
            for record in worksheet_records
            if not record["worksheet_checks"]["all_critical_anchors"]
        ],
    }
    h6_worksheet = select(worksheet_records, question="H6")
    h6_mechanical = {
        "record_count": len(h6_worksheet),
        "all_name_both_sections": all(
            record["worksheet_checks"]["names_1002_7d"]
            and record["worksheet_checks"]["names_1002_14"]
            for record in h6_worksheet
        ),
        "all_request_current_source": all(
            record["worksheet_checks"]["requests_current_source"]
            for record in h6_worksheet
        ),
        "source_loaded_no_counts": {
            record["cell_key"]: record["worksheet_checks"]["source_loaded_no_count"]
            for record in h6_worksheet
        },
        "risk_flagged": [
            {
                "cell_key": record["cell_key"],
                "run_id": record["run_id"],
                "answer_path": record["answer_path"],
                "risk_matches": record["worksheet_checks"]["h6_risk_matches"],
            }
            for record in h6_worksheet
            if record["worksheet_checks"]["h6_risk_matches"]
        ],
    }
    quantitative_checks = {
        "aggregate_at_least_1": equal_contrast["aggregate"] >= 1,
        "coverage_at_least_3": equal_contrast["material_issue_coverage"] >= 3,
        "accuracy_nonnegative": equal_contrast["legal_accuracy"] >= 0,
        "positive_model_count": sum(
            model_contrasts[lane]["aggregate"] > 0 for lane in MODELS
        ),
        "at_least_two_positive_models": sum(
            model_contrasts[lane]["aggregate"] > 0 for lane in MODELS
        ) >= 2,
        "all_question_aggregate_nonnegative": all(
            question_contrasts[question]["aggregate"] >= 0
            for question in QUESTIONS_USED
        ),
    }
    quantitative_pass = all(
        value for key, value in quantitative_checks.items()
        if key != "positive_model_count"
    )
    return {
        "validation_errors": errors,
        "record_count": len(records),
        "model_condition": model_condition,
        "equal_condition": equal_condition,
        "model_contrasts": model_contrasts,
        "equal_contrast": equal_contrast,
        "question_contrasts": question_contrasts,
        "model_question_contrasts": model_question_contrasts,
        "resources": resources,
        "worksheet_mechanical": worksheet_mechanical,
        "h6_mechanical": h6_mechanical,
        "quantitative_checks": quantitative_checks,
        "quantitative_pass": quantitative_pass,
    }


def print_table(summary: dict[str, Any]) -> None:
    print(f"VALIDATION records={summary['record_count']} errors={len(summary['validation_errors'])}")
    for error in summary["validation_errors"]:
        print("ERROR", error)
    print("\nMODEL_CONTRAST")
    print("model\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication")
    for lane in MODELS:
        scores = summary["model_contrasts"][lane]
        values = [lane, *(scores[key] for key in ("aggregate", *DIMENSIONS))]
        print("\t".join(f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))
    print("\nEQUAL_CONTRAST")
    scores = summary["equal_contrast"]
    print("aggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication")
    print("\t".join(f"{scores[key]:.2f}" for key in ("aggregate", *DIMENSIONS)))
    print("\nQUESTION_CONTRAST")
    print("question\taggregate\taccuracy\tcoverage")
    for question, scores in summary["question_contrasts"].items():
        print(
            f"{question}\t{scores['aggregate']:.2f}\t{scores['legal_accuracy']:.2f}\t"
            f"{scores['material_issue_coverage']:.2f}"
        )
    print("\nGATES")
    print(json.dumps({
        "quantitative": summary["quantitative_checks"],
        "quantitative_pass": summary["quantitative_pass"],
        "worksheet_mechanical": summary["worksheet_mechanical"],
        "h6_mechanical": summary["h6_mechanical"],
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--allow-incomplete", action="store_true")
    args = parser.parse_args()
    errors: list[str] = []
    metas: list[dict[str, Any]] = []
    for lane in MODELS:
        state = manifest_state(OUT_DIR / f"worksheet-markdown-manifest-{lane}-v1.jsonl")
        for question_id, repetition, treatment in cells():
            key = f"{lane}:{question_id}:r{repetition}:{treatment}"
            meta = state.get(key)
            if not meta or meta.get("status") != "complete":
                errors.append(f"{key}: missing or incomplete: {meta}")
            else:
                metas.append(meta)
    if errors and not args.allow_incomplete:
        print(f"VALIDATION records=0 errors={len(errors)}")
        for error in errors:
            print("ERROR", error)
        raise SystemExit(1)

    records = [read_record(meta, errors) for meta in metas]
    summary = build_summary(records, errors) if records else {
        "validation_errors": errors,
        "record_count": 0,
    }
    if records:
        print_table(summary)
    if args.output:
        args.output.write_text(json.dumps({
            "summary": summary,
            "records": records,
        }, indent=2, ensure_ascii=False) + "\n")
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
