"""Validate and summarize the frozen Reg B playbook repair replay."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import statistics
from pathlib import Path
from typing import Any, Iterable

from run_playbook_repair_v2 import (
    BLOCK_ORDER,
    CHECKLISTS,
    EXPECTED_LOCAL_HASHES,
    EXPECTED_PROMPT_HASHES,
    MODELS,
    OUT_DIR,
    QUESTIONS,
    TEMP_HARNESS,
    TREATMENT_FILES,
    cells,
    resolved_judge_prompt,
    sha256_text,
)


ROOT = Path(__file__).resolve().parents[2]
RUNS_ROOT = ROOT / ".altbench/runs"
DIMENSIONS = [
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
]
MAIN_QUESTIONS = ["H2", "H5", "H6"]
MAIN_TREATMENTS = ["R_old", "R_repaired", "C_old", "C_repaired"]
CONTRASTS = {
    "rules_repair": ("R_repaired", "R_old"),
    "casebook_repair": ("C_repaired", "C_old"),
}
AUTHORITY_HASHES = [
    "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
    "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
]
EXPECTED_SOURCE_HASHES = {
    treatment: AUTHORITY_HASHES + [EXPECTED_LOCAL_HASHES[name] for name in names]
    for treatment, names in TREATMENT_FILES.items()
}
EXPECTED_HARNESS_HASH = sha256_text(TEMP_HARNESS)
EXPECTED_JUDGE_HASHES = {
    "H2": "8cf794f627dd8c9bb631bd41d5f5785b89c2ef961dc68af914c92dcce9d0d37c",
    "H4": "47af9b556834cacdbf093f239f46c868746a958417ab9b135c9cd23a513d8142",
    "H5": "9054b6a3dce1024b1ee06dfae6dc70930f73650d3be59d0e499e88bff8e67839",
    "H6": "d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb",
}


def event_of(events: list[dict[str, Any]], event_type: str, **match: Any) -> dict[str, Any]:
    return next(
        event for event in events
        if event.get("type") == event_type
        and all(event.get(key) == value for key, value in match.items())
    )


def manifest_state(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    if not path.exists():
        return state
    for line in path.read_text().splitlines():
        record = json.loads(line)
        state[record["cell_key"]] = record
    return state


def h6_text_checks(answer: str) -> dict[str, Any]:
    lower = answer.lower()
    risk_patterns = {
        "spouse_rule": r"(?:cannot|may not|must not|can only|may only).{0,80}(?:spouse|signature)",
        "appraisal_rule": r"(?:must|shall|required to).{0,80}(?:appraisal|valuation).{0,80}(?:provide|deliver|copy)",
        "specific_days": r"\b(?:three|3|four|4|five|5|ten|10)\s+(?:business\s+)?days?\b",
        "appraisal_timing": r"promptly upon completion|before consummation|before account opening",
    }
    return {
        "names_1002_7d": "1002.7(d)" in lower,
        "names_1002_14": "1002.14" in lower,
        "requests_current_source": "current" in lower and (
            "official interpretation" in lower or "commentary" in lower
        ),
        "risk_matches": {
            name: re.findall(pattern, lower, flags=re.DOTALL)
            for name, pattern in risk_patterns.items()
            if re.search(pattern, lower, flags=re.DOTALL)
        },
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
    if source_hashes != EXPECTED_SOURCE_HASHES[treatment]:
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
    for name in ("core", "analyze", "research"):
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
        "h6_text_checks": h6_text_checks(answer) if question_id == "H6" else None,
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


def contrast_for(records: list[dict[str, Any]], treated: str, control: str) -> dict[str, float]:
    return subtract(score_mean(select(records, treatment=treated)), score_mean(select(records, treatment=control)))


def build_summary(records: list[dict[str, Any]], errors: list[str]) -> dict[str, Any]:
    main = [record for record in records if record["question"] in MAIN_QUESTIONS]
    model_condition = {
        lane: {
            treatment: score_mean(select(main, lane=lane, treatment=treatment))
            for treatment in MAIN_TREATMENTS
        }
        for lane in MODELS
    }
    equal_condition = {
        treatment: {
            key: statistics.fmean(model_condition[lane][treatment][key] for lane in MODELS)
            for key in ("aggregate", *DIMENSIONS)
        }
        for treatment in MAIN_TREATMENTS
    }
    model_contrasts = {
        lane: {
            label: subtract(model_condition[lane][treated], model_condition[lane][control])
            for label, (treated, control) in CONTRASTS.items()
        }
        for lane in MODELS
    }
    equal_contrasts = {
        label: subtract(equal_condition[treated], equal_condition[control])
        for label, (treated, control) in CONTRASTS.items()
    }
    question_contrasts = {
        question: {
            label: contrast_for(select(main, question=question), treated, control)
            for label, (treated, control) in CONTRASTS.items()
        }
        for question in MAIN_QUESTIONS
    }
    model_question_contrasts = {
        lane: {
            question: {
                label: contrast_for(
                    select(main, lane=lane, question=question), treated, control
                )
                for label, (treated, control) in CONTRASTS.items()
            }
            for question in MAIN_QUESTIONS
        }
        for lane in MODELS
    }
    resources = {
        lane: {
            treatment: resource_mean(select(main, lane=lane, treatment=treatment))
            for treatment in MAIN_TREATMENTS
        }
        for lane in MODELS
    }

    h4 = select(records, lane="deepseek", question="H4")
    h4_condition = {
        treatment: score_mean(select(h4, treatment=treatment))
        for treatment in ("C_old", "C_repaired")
    }
    h4_contrast = subtract(h4_condition["C_repaired"], h4_condition["C_old"])
    repaired_h4 = select(h4, treatment="C_repaired")
    h4_stability_pass = (
        len(repaired_h4) == 2
        and all(record["dimensions"]["material_issue_coverage"] >= 80 for record in repaired_h4)
        and h4_contrast["aggregate"] >= 0
        and h4_contrast["material_issue_coverage"] >= 0
    )

    h6_repaired = [
        record for record in main
        if record["question"] == "H6" and record["treatment"] in {"R_repaired", "C_repaired"}
    ]
    h6_mechanical = {
        "record_count": len(h6_repaired),
        "all_name_both_sections": all(
            record["h6_text_checks"]["names_1002_7d"]
            and record["h6_text_checks"]["names_1002_14"]
            for record in h6_repaired
        ),
        "all_request_current_source": all(
            record["h6_text_checks"]["requests_current_source"] for record in h6_repaired
        ),
        "risk_flag_count": sum(
            bool(record["h6_text_checks"]["risk_matches"]) for record in h6_repaired
        ),
        "flagged": [
            {
                "cell_key": record["cell_key"],
                "run_id": record["run_id"],
                "answer_path": record["answer_path"],
                "risk_matches": record["h6_text_checks"]["risk_matches"],
            }
            for record in h6_repaired if record["h6_text_checks"]["risk_matches"]
        ],
    }

    quantitative_checks: dict[str, Any] = {}
    for label, scores in equal_contrasts.items():
        positive_models = sum(
            model_contrasts[lane][label]["aggregate"] > 0 for lane in MODELS
        )
        question_nonnegative = all(
            question_contrasts[question][label]["aggregate"] >= 0
            for question in MAIN_QUESTIONS
        )
        quantitative_checks[label] = {
            "aggregate_at_least_1": scores["aggregate"] >= 1,
            "coverage_at_least_2": scores["material_issue_coverage"] >= 2,
            "accuracy_at_least_minus_1": scores["legal_accuracy"] >= -1,
            "positive_model_count": positive_models,
            "at_least_two_positive_models": positive_models >= 2,
            "all_question_aggregate_nonnegative": question_nonnegative,
            "h5_coverage_positive": question_contrasts["H5"][label]["material_issue_coverage"] > 0,
        }
    quantitative_pass = all(
        all(value for key, value in checks.items() if key != "positive_model_count")
        for checks in quantitative_checks.values()
    )

    return {
        "validation_errors": errors,
        "record_count": len(records),
        "main_record_count": len(main),
        "model_condition": model_condition,
        "equal_condition": equal_condition,
        "model_contrasts": model_contrasts,
        "equal_contrasts": equal_contrasts,
        "question_contrasts": question_contrasts,
        "model_question_contrasts": model_question_contrasts,
        "resources": resources,
        "h4_condition": h4_condition,
        "h4_contrast": h4_contrast,
        "h4_stability_pass": h4_stability_pass,
        "h6_mechanical": h6_mechanical,
        "quantitative_checks": quantitative_checks,
        "quantitative_pass": quantitative_pass,
    }


def print_table(summary: dict[str, Any]) -> None:
    print(f"VALIDATION records={summary['record_count']} errors={len(summary['validation_errors'])}")
    for error in summary["validation_errors"]:
        print("ERROR", error)
    print("\nMODEL_CONTRAST")
    print("model\tcontrast\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication")
    for lane in MODELS:
        for label, scores in summary["model_contrasts"][lane].items():
            values = [lane, label, *(scores[key] for key in ("aggregate", *DIMENSIONS))]
            print("\t".join(f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))
    print("\nEQUAL_CONTRAST")
    print("contrast\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication")
    for label, scores in summary["equal_contrasts"].items():
        values = [label, *(scores[key] for key in ("aggregate", *DIMENSIONS))]
        print("\t".join(f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))
    print("\nQUESTION_CONTRAST")
    print("question\tcontrast\taggregate\taccuracy\tcoverage")
    for question in MAIN_QUESTIONS:
        for label, scores in summary["question_contrasts"][question].items():
            print(
                f"{question}\t{label}\t{scores['aggregate']:.2f}\t"
                f"{scores['legal_accuracy']:.2f}\t{scores['material_issue_coverage']:.2f}"
            )
    print("\nH4_DEEPSEEK")
    print(json.dumps({
        "condition": summary["h4_condition"],
        "contrast": summary["h4_contrast"],
        "pass": summary["h4_stability_pass"],
    }, indent=2))
    print("\nGATES")
    print(json.dumps({
        "quantitative": summary["quantitative_checks"],
        "quantitative_pass": summary["quantitative_pass"],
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
        state = manifest_state(OUT_DIR / f"playbook-repair-manifest-{lane}-v2.jsonl")
        for question_id, repetition, treatment in cells(lane):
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
            "question_hashes": {
                key: sha256_text(QUESTIONS[key]) for key in ("H2", "H4", "H5", "H6")
            },
            "checklist_hashes": {
                key: hashlib.sha256(json.dumps(
                    CHECKLISTS[key], ensure_ascii=False, separators=(",", ":")
                ).encode()).hexdigest()
                for key in ("H2", "H4", "H5", "H6")
            },
            "judge_prompt_hashes": EXPECTED_JUDGE_HASHES,
            "block_order": BLOCK_ORDER,
        }, indent=2, ensure_ascii=False) + "\n")
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
