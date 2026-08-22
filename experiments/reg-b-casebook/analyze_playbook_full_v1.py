"""Validate and summarize the frozen Reg B playbook full suite."""

from __future__ import annotations

import argparse
import hashlib
import json
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

from run_playbook_full_v1 import (
    CHECKLISTS,
    EXPECTED_LOCAL_HASHES,
    EXPECTED_PROMPT_HASHES,
    MODELS,
    OUT_DIR,
    QUESTIONS,
    TEMP_HARNESS,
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
TREATMENTS = [
    "A_rules", "B_rules_playbook", "C_rules_casebook", "D_partner_packet"
]
CONTRASTS = {
    "B_minus_A": ("B_rules_playbook", "A_rules"),
    "D_minus_C": ("D_partner_packet", "C_rules_casebook"),
    "C_minus_A": ("C_rules_casebook", "A_rules"),
    "D_minus_B": ("D_partner_packet", "B_rules_playbook"),
}
AUTHORITY_HASHES = [
    "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
    "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
]
EXPECTED_SOURCE_HASHES = {
    "A_rules": AUTHORITY_HASHES + [EXPECTED_LOCAL_HASHES["matched-rule-summary-v2.md"]],
    "B_rules_playbook": AUTHORITY_HASHES + [
        EXPECTED_LOCAL_HASHES["matched-rule-summary-v2.md"],
        EXPECTED_LOCAL_HASHES["adverse-action-playbook-v1.md"],
    ],
    "C_rules_casebook": AUTHORITY_HASHES + [
        EXPECTED_LOCAL_HASHES["matched-rule-summary-v2.md"],
        EXPECTED_LOCAL_HASHES["casebook-v2.md"],
    ],
    "D_partner_packet": AUTHORITY_HASHES + [
        EXPECTED_LOCAL_HASHES["matched-rule-summary-v2.md"],
        EXPECTED_LOCAL_HASHES["casebook-v2.md"],
        EXPECTED_LOCAL_HASHES["adverse-action-playbook-v1.md"],
    ],
}
EXPECTED_HARNESS_HASH = sha256_text(TEMP_HARNESS)
EXPECTED_JUDGE_HASHES = {
    "H1": "795f731a5137f9158d8056981e92f32a1583a6907fea877e733d1830bddee3a8",
    "H2": "35ce15599ff9f298000e6e317815a1783ac77c5d1c34560aa68895d0c327ad04",
    "H3": "970f726433f75ec524283620b682a02087c6f76f973a3d54274b9337db573ed2",
    "H4": "d2d2cedfc8dab025314f15b829a0821f93a5968fe8c25267c9a8eaecada9d626",
    "H5": "dae2525eea1e90e1297f9328dce51d7a018ee0110cdd5d5023d97a0f88cba6d5",
    "H6": "da857cbca31e344481d999adbec37560fb25a31e8bde8bd0ab244072537dac1b",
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
    answer = (run_dir / "answer-raw-turn-0.md").read_text()
    profile = judgment["profiles"]["raw"]
    # Validate the immutable setup from the starting snapshot.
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
        "answer_path": str((run_dir / "answer-raw-turn-0.md").relative_to(ROOT)),
        "answer_words": len(answer.split()),
        "answer_chars": len(answer),
        "visible_json": answer.lstrip().startswith("{"),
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
    clean = [float(value) for value in values if value is not None]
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


def add(a: dict[str, float], b: dict[str, float]) -> dict[str, float]:
    return {key: a[key] + b[key] for key in a}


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


def select(records: list[dict[str, Any]], **match: Any) -> list[dict[str, Any]]:
    return [
        record for record in records
        if all(record.get(key) == value for key, value in match.items())
    ]


def build_summary(records: list[dict[str, Any]], errors: list[str]) -> dict[str, Any]:
    model_condition: dict[str, Any] = {}
    resources: dict[str, Any] = {}
    for lane in MODELS:
        model_condition[lane] = {}
        resources[lane] = {}
        for treatment in TREATMENTS:
            group = select(records, lane=lane, treatment=treatment)
            model_condition[lane][treatment] = score_mean(group)
            resources[lane][treatment] = resource_mean(group)

    equal_condition = {
        treatment: {
            key: statistics.fmean(model_condition[lane][treatment][key] for lane in MODELS)
            for key in ("aggregate", *DIMENSIONS)
        }
        for treatment in TREATMENTS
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
    equal_contrasts["interaction"] = subtract(
        equal_contrasts["D_minus_C"], equal_contrasts["B_minus_A"]
    )

    question_condition: dict[str, Any] = {}
    question_contrasts: dict[str, Any] = {}
    for question_id in QUESTIONS:
        question_condition[question_id] = {
            treatment: score_mean(select(records, question=question_id, treatment=treatment))
            for treatment in TREATMENTS
        }
        question_contrasts[question_id] = {
            label: subtract(
                question_condition[question_id][treated],
                question_condition[question_id][control],
            )
            for label, (treated, control) in CONTRASTS.items()
        }
        question_contrasts[question_id]["interaction"] = subtract(
            question_contrasts[question_id]["D_minus_C"],
            question_contrasts[question_id]["B_minus_A"],
        )

    model_question_contrasts: dict[str, Any] = defaultdict(dict)
    for lane in MODELS:
        for question_id in QUESTIONS:
            condition_scores = {
                treatment: score_mean(select(
                    records, lane=lane, question=question_id, treatment=treatment
                ))
                for treatment in TREATMENTS
            }
            model_question_contrasts[lane][question_id] = {
                label: subtract(condition_scores[treated], condition_scores[control])
                for label, (treated, control) in CONTRASTS.items()
            }

    return {
        "validation_errors": errors,
        "record_count": len(records),
        "model_condition": model_condition,
        "equal_condition": equal_condition,
        "model_contrasts": model_contrasts,
        "equal_contrasts": equal_contrasts,
        "question_condition": question_condition,
        "question_contrasts": question_contrasts,
        "model_question_contrasts": dict(model_question_contrasts),
        "resources": resources,
    }


def print_table(summary: dict[str, Any]) -> None:
    print(f"VALIDATION records={summary['record_count']} errors={len(summary['validation_errors'])}")
    for error in summary["validation_errors"]:
        print("ERROR", error)
    print("\nMODEL_CONDITION")
    print("model\ttreatment\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication")
    for lane in MODELS:
        for treatment in TREATMENTS:
            scores = summary["model_condition"][lane][treatment]
            values = [lane, treatment, *(scores[key] for key in ("aggregate", *DIMENSIONS))]
            print("\t".join(f"{v:.2f}" if isinstance(v, float) else str(v) for v in values))
    print("\nMODEL_CONTRAST")
    print("model\tcontrast\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication")
    for lane in MODELS:
        for label, scores in summary["model_contrasts"][lane].items():
            values = [lane, label, *(scores[key] for key in ("aggregate", *DIMENSIONS))]
            print("\t".join(f"{v:.2f}" if isinstance(v, float) else str(v) for v in values))
    print("\nEQUAL_CONTRAST")
    print("contrast\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication")
    for label, scores in summary["equal_contrasts"].items():
        values = [label, *(scores[key] for key in ("aggregate", *DIMENSIONS))]
        print("\t".join(f"{v:.2f}" if isinstance(v, float) else str(v) for v in values))
    print("\nQUESTION_CONTRAST")
    print("question\tcontrast\taggregate\taccuracy\tcoverage")
    for question_id in QUESTIONS:
        for label, scores in summary["question_contrasts"][question_id].items():
            print(f"{question_id}\t{label}\t{scores['aggregate']:.2f}\t{scores['legal_accuracy']:.2f}\t{scores['material_issue_coverage']:.2f}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--allow-incomplete", action="store_true")
    args = parser.parse_args()
    errors: list[str] = []
    metas: list[dict[str, Any]] = []
    for lane in MODELS:
        state = manifest_state(OUT_DIR / f"playbook-full-manifest-{lane}-v1.jsonl")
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
        "validation_errors": errors, "record_count": 0
    }
    print_table(summary) if records else None
    if args.output:
        args.output.write_text(json.dumps({
            "summary": summary,
            "records": records,
            "question_hashes": {key: sha256_text(value) for key, value in QUESTIONS.items()},
            "checklist_hashes": {
                key: hashlib.sha256(json.dumps(
                    value, ensure_ascii=False, separators=(",", ":")
                ).encode()).hexdigest()
                for key, value in CHECKLISTS.items()
            },
        }, indent=2, ensure_ascii=False) + "\n")
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
