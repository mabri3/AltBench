"""Validate and summarize the frozen Luna playbook smoke test."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from run_playbook_smoke_v1 import EXPECTED_PROMPT_HASHES, MODEL, QUESTION, TEMP_HARNESS


ROOT = Path(__file__).resolve().parents[2]
RUNS_ROOT = ROOT / ".altbench/runs"
RUN_IDS = {
    "B_rules_playbook": "39014dd876344531b017a1cf1fce9e8e",
    "A_rules": "c3d281ba0d30401b8c85ed5f23be2949",
    "D_partner_packet": "dddd5d449502422c980a79289114366a",
    "C_rules_casebook": "c114dc17cbbc4d66abe9a54982cd2e2f",
}
DIMENSIONS = [
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
]
AUTHORITY_HASHES = [
    "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
    "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
]
RULES_HASH = "865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e"
CASEBOOK_HASH = "4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f"
PLAYBOOK_HASH = "4c30defbc68835b7ef9de70f15b35b408f4d3a767f2fd752f93ada79c9a219b2"
EXPECTED_SOURCES = {
    "A_rules": AUTHORITY_HASHES + [RULES_HASH],
    "B_rules_playbook": AUTHORITY_HASHES + [RULES_HASH, PLAYBOOK_HASH],
    "C_rules_casebook": AUTHORITY_HASHES + [RULES_HASH, CASEBOOK_HASH],
    "D_partner_packet": AUTHORITY_HASHES + [RULES_HASH, CASEBOOK_HASH, PLAYBOOK_HASH],
}
EXPECTED_JUDGE_HASH = "1922ee3a7e1a081b7aff576c6aa32de74379f19cacbcedf4b6db233a460f7fbf"
EXPECTED_HARNESS_HASH = hashlib.sha256(TEMP_HARNESS.encode("utf-8")).hexdigest()


def event_of(events: list[dict[str, Any]], event_type: str, **match: Any) -> dict[str, Any]:
    return next(
        event
        for event in events
        if event.get("type") == event_type
        and all(event.get(key) == value for key, value in match.items())
    )


def read_run(treatment: str, run_id: str) -> dict[str, Any]:
    run_dir = RUNS_ROOT / run_id
    snapshot = json.loads((run_dir / "starting-snapshot.json").read_text())
    judgment = json.loads((run_dir / "judgment-turn-0.json").read_text())["revealed"]
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text().splitlines()]
    raw_finished = event_of(events, "arm_finished", arm="raw")
    staged_finished = event_of(events, "arm_finished", arm="staged")
    evaluation = event_of(events, "evaluation_finished")
    raw_call = event_of(events, "model_call", arm="raw")
    answer = (run_dir / "answer-raw-turn-0.md").read_text()
    source_chars = sum(
        len(path.read_text()) for path in sorted(run_dir.glob("starting-source-*.txt"))
    )
    profile = judgment["profiles"]["raw"]
    return {
        "treatment": treatment,
        "run_id": run_id,
        "snapshot": snapshot,
        "aggregate": judgment["aggregates"]["raw"],
        "dimensions": {name: profile[name]["score"] for name in DIMENSIONS},
        "rationales": {name: profile[name]["rationale"] for name in DIMENSIONS},
        "findings": judgment["findings"]["raw"],
        "raw_calls": raw_finished["calls"],
        "raw_latency_ms": raw_finished["latency_ms"],
        "raw_tokens": raw_finished.get("tokens"),
        "raw_cost": raw_finished.get("cost"),
        "raw_diagnostics": raw_finished.get("diagnostics", []),
        "staged_calls": staged_finished["calls"],
        "judge_latency_ms": evaluation["runner"]["latency_ms"],
        "judge_command": evaluation["runner"]["command"],
        "judge_returncode": evaluation["runner"]["returncode"],
        "judge_usage": evaluation["runner"].get("usage", {}),
        "answer": answer,
        "answer_words": len(answer.split()),
        "visible_json": answer.lstrip().startswith("{"),
        "source_chars": source_chars,
        "raw_prompt_chars": sum(len(message["content"]) for message in raw_call["messages"]),
    }


def main() -> None:
    records = {
        treatment: read_run(treatment, run_id)
        for treatment, run_id in RUN_IDS.items()
    }
    errors: list[str] = []
    for treatment, record in records.items():
        snapshot = record["snapshot"]
        if snapshot["question"] != QUESTION:
            errors.append(f"{treatment}: question mismatch")
        if snapshot["model"] != MODEL:
            errors.append(f"{treatment}: model mismatch {snapshot['model']}")
        source_hashes = [source["sha256"] for source in snapshot["sources"]]
        if source_hashes != EXPECTED_SOURCES[treatment]:
            errors.append(f"{treatment}: source mismatch {source_hashes}")
        if snapshot["source_failures"]:
            errors.append(f"{treatment}: source failure {snapshot['source_failures']}")
        if snapshot["harness"]["sha256"] != EXPECTED_HARNESS_HASH:
            errors.append(f"{treatment}: Harness mismatch")
        if snapshot["workspace"] is not None or snapshot["plugins"]:
            errors.append(f"{treatment}: disabled capability active")
        if snapshot["research"]["search_transports"]:
            errors.append(f"{treatment}: research transport active")
        prompt_hashes = {name: item["sha256"] for name, item in snapshot["prompts"].items()}
        for name in ("core", "analyze", "research"):
            if prompt_hashes.get(name) != EXPECTED_PROMPT_HASHES[name]:
                errors.append(f"{treatment}: {name} prompt mismatch")
        if prompt_hashes.get("judge") != EXPECTED_JUDGE_HASH:
            errors.append(f"{treatment}: resolved judge prompt mismatch")
        if record["raw_calls"] != 1 or record["staged_calls"] != 1:
            errors.append(f"{treatment}: candidate call-count mismatch")
        if record["raw_diagnostics"]:
            errors.append(f"{treatment}: Raw diagnostics present")
        if record["judge_returncode"] != 0:
            errors.append(f"{treatment}: judge return code {record['judge_returncode']}")
        if "gpt-5.6-sol" not in record["judge_command"]:
            errors.append(f"{treatment}: judge model mismatch")
        if 'model_reasoning_effort="medium"' not in record["judge_command"]:
            errors.append(f"{treatment}: judge effort mismatch")

    print(f"VALIDATION records={len(records)} errors={len(errors)}")
    for error in errors:
        print("ERROR", error)

    print("\nCELL_SCORES")
    print("treatment\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication\trun_id")
    for treatment in ("A_rules", "B_rules_playbook", "C_rules_casebook", "D_partner_packet"):
        record = records[treatment]
        values = [
            treatment,
            record["aggregate"],
            *(record["dimensions"][name] for name in DIMENSIONS),
            record["run_id"],
        ]
        print("\t".join(f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))

    print("\nCONTRASTS")
    print("contrast\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication\twords\tlatency_s\tprompt_chars")
    for label, treatment, control in (
        ("B_minus_A", "B_rules_playbook", "A_rules"),
        ("D_minus_C", "D_partner_packet", "C_rules_casebook"),
    ):
        treated = records[treatment]
        baseline = records[control]
        values = [
            label,
            treated["aggregate"] - baseline["aggregate"],
            *(treated["dimensions"][name] - baseline["dimensions"][name] for name in DIMENSIONS),
            treated["answer_words"] - baseline["answer_words"],
            (treated["raw_latency_ms"] - baseline["raw_latency_ms"]) / 1000,
            treated["raw_prompt_chars"] - baseline["raw_prompt_chars"],
        ]
        print("\t".join(f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))

    print("\nRESOURCES")
    print("treatment\traw_calls\tapp_candidate_calls\traw_latency_s\tjudge_latency_s\traw_tokens\traw_cost\tanswer_words\tsource_chars\tprompt_chars\tvisible_json")
    for treatment in ("A_rules", "B_rules_playbook", "C_rules_casebook", "D_partner_packet"):
        record = records[treatment]
        values = [
            treatment,
            record["raw_calls"],
            record["raw_calls"] + record["staged_calls"],
            record["raw_latency_ms"] / 1000,
            record["judge_latency_ms"] / 1000,
            record["raw_tokens"],
            record["raw_cost"],
            record["answer_words"],
            record["source_chars"],
            record["raw_prompt_chars"],
            record["visible_json"],
        ]
        print("\t".join("NA" if value is None else f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))

    print("\nFINDINGS")
    for treatment in ("A_rules", "B_rules_playbook", "C_rules_casebook", "D_partner_packet"):
        record = records[treatment]
        print(f"## {treatment} aggregate={record['aggregate']:.2f} run={record['run_id']}")
        print("accuracy:", record["rationales"]["legal_accuracy"])
        print("coverage:", record["rationales"]["material_issue_coverage"])
        for finding in record["findings"]:
            print("-", finding)

    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
