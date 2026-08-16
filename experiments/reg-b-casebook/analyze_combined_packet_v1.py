"""Audit and summarize the frozen combined Regulation B packet runs."""

from __future__ import annotations

import json
import statistics
from pathlib import Path
from typing import Any

from run_combined_packet_v1 import ORDER


ROOT = Path(__file__).resolve().parents[2]
RUNS_ROOT = ROOT / ".altbench/runs"
RUN_IDS = {
    "luna": [
        "d30c29665bb44b769a3f0a6ccebf9533",
        "d3b32cf46bc44f70933e3f7df447c4e8",
        "d262e7b1e59f47409841aafe5cf89983",
        "7b63351bbb1e42c2b4b9ec30a44d870d",
        "04459f93ff9c4c25864968e4e61be1ae",
        "65a69c954a654eec82ef4d1548ba3a01",
    ],
    "gemini": [
        "4f98475ab450467a911037cbaeb13ff4",
        "f6290d2a46aa4cdda6d08f4766fd1b1f",
        "03bb28dd859c4dbd86d7bbb666233d6c",
        "4d0fda95bd6e4c429034bb90155b8bb8",
        "063ed1f5116a48e08ea1a04d2a695bd5",
        "09a2ee7229b6488cad7019379e7377de",
    ],
    "deepseek": [
        "c9cc14a33d044628b6deeb0e18cf86e8",
        "c3a875129ad7442c9c8417dc8c4dd58f",
        "de53135740fb4588981b4f5df9928693",
        "222a781761824892ae1667d1618486d2",
        "0a2793a12d7444af90218090b1bdd84c",
        "e019f4826ea74628a55a74924866aa62",
    ],
}

PRIOR_BETTER = {
    "luna": {"Q1": 96.35, "Q2": 98.63, "Q3": 91.98, "Q4": 95.95, "Q5": 93.05, "Q6": 95.00},
    "gemini": {"Q1": 96.88, "Q2": 97.55, "Q3": 96.90, "Q4": 87.75, "Q5": 94.35, "Q6": 92.10},
    "deepseek": {"Q1": 98.18, "Q2": 93.10, "Q3": 96.15, "Q4": 89.25, "Q5": 94.55, "Q6": 95.03},
}

DIMENSIONS = [
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
]

EXPECTED_MODELS = {
    "luna": ("chatgpt", "gpt-5.6-luna", "medium"),
    "gemini": ("antigravity", "gemini-3.7-flash-medium", "medium"),
    "deepseek": ("neuralwatt", "deepseek-ai/DeepSeek-V4-Flash", "default"),
}

EXPECTED_SOURCE_HASHES = [
    "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
    "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
    "865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e",
    "4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f",
]


def mean(values: list[float]) -> float:
    return statistics.fmean(values)


def read_run(label: str, run_id: str, expected: tuple[str, int, str]) -> dict[str, Any]:
    run_dir = RUNS_ROOT / run_id
    snapshot = json.loads((run_dir / "starting-snapshot.json").read_text())
    judgment = json.loads((run_dir / "judgment-turn-0.json").read_text())["revealed"]
    events = [json.loads(line) for line in (run_dir / "events.jsonl").read_text().splitlines()]
    raw_finished = next(
        event for event in events if event.get("type") == "arm_finished" and event.get("arm") == "raw"
    )
    evaluation = next(event for event in events if event.get("type") == "evaluation_finished")
    question, repetition, treatment = expected
    answer = (run_dir / "answer-raw-turn-0.md").read_text()
    profile = judgment["profiles"]["raw"]
    return {
        "label": label,
        "run_id": run_id,
        "question": question,
        "repetition": repetition,
        "treatment": treatment,
        "snapshot": snapshot,
        "aggregate": judgment["aggregates"]["raw"],
        "dimensions": {name: profile[name]["score"] for name in DIMENSIONS},
        "rationales": {name: profile[name]["rationale"] for name in DIMENSIONS},
        "findings": judgment["findings"]["raw"],
        "calls": raw_finished["calls"],
        "latency_ms": raw_finished["latency_ms"],
        "tokens": raw_finished.get("tokens"),
        "cost": raw_finished.get("cost"),
        "diagnostics": raw_finished.get("diagnostics", []),
        "words": len(answer.split()),
        "visible_json": answer.lstrip().startswith("{"),
        "answer": answer,
        "judge_command": evaluation.get("runner", {}).get("command", []),
    }


def main() -> None:
    records = [
        read_run(label, run_id, expected)
        for label, run_ids in RUN_IDS.items()
        for run_id, expected in zip(run_ids, ORDER, strict=True)
    ]
    assert len(records) == 18 and len({record["run_id"] for record in records}) == 18

    errors = []
    for record in records:
        snapshot = record["snapshot"]
        model = snapshot["model"]
        actual_model = (model["provider"], model["model"], model["effort"])
        if actual_model != EXPECTED_MODELS[record["label"]]:
            errors.append(f"{record['run_id']}: model mismatch {actual_model}")
        hashes = [source["sha256"] for source in snapshot["sources"]]
        if hashes != EXPECTED_SOURCE_HASHES:
            errors.append(f"{record['run_id']}: source mismatch {hashes}")
        if snapshot["source_failures"]:
            errors.append(f"{record['run_id']}: source failure")
        if snapshot["harness"]["sha256"] != "7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a":
            errors.append(f"{record['run_id']}: harness mismatch")
        if snapshot["workspace"] is not None or snapshot["plugins"] or snapshot["research"]["search_transports"]:
            errors.append(f"{record['run_id']}: disabled capability active")
        prompt_hashes = {name: item["sha256"] for name, item in snapshot["prompts"].items()}
        for name, expected_hash in {
            "core": "32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e",
            "analyze": "908e064e17adafcaf3bc0427d24142865c30571df300d30e7c09f800e37a6993",
            "research": "46186d11d1c3eb3cfe3ce213540221fb22284e6146aaeb2ccc0e34bad5a8c54c",
        }.items():
            if prompt_hashes.get(name) != expected_hash:
                errors.append(f"{record['run_id']}: {name} prompt mismatch")
        if "gpt-5.6-sol" not in record["judge_command"] or 'model_reasoning_effort="medium"' not in record["judge_command"]:
            errors.append(f"{record['run_id']}: judge mismatch")
        if record["calls"] != 1:
            errors.append(f"{record['run_id']}: Raw call count {record['calls']}")

    print(f"VALIDATION records={len(records)} errors={len(errors)}")
    for error in errors:
        print("ERROR", error)

    print("\nMODEL_MEANS")
    print("model\tn\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication\twords\tcalls\tlatency_s\ttokens\tcost\tvisible_json\tdiagnostics")
    for label in RUN_IDS:
        cell = [record for record in records if record["label"] == label]
        token_values = [record["tokens"] for record in cell if isinstance(record["tokens"], (int, float))]
        cost_values = [record["cost"] for record in cell if isinstance(record["cost"], (int, float))]
        values = [
            label,
            len(cell),
            mean([record["aggregate"] for record in cell]),
            *(mean([record["dimensions"][name] for record in cell]) for name in DIMENSIONS),
            mean([record["words"] for record in cell]),
            sum(record["calls"] for record in cell),
            sum(record["latency_ms"] for record in cell) / 1000,
            sum(token_values) if token_values else None,
            sum(cost_values) if cost_values else None,
            sum(record["visible_json"] for record in cell),
            sum(bool(record["diagnostics"]) for record in cell),
        ]
        print("\t".join("NA" if value is None else f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))

    print("\nCOMBINED_MEAN")
    values = [
        mean([record["aggregate"] for record in records]),
        *(mean([record["dimensions"][name] for record in records]) for name in DIMENSIONS),
    ]
    print("\t".join(f"{value:.2f}" for value in values))

    print("\nQUESTION_SCORES")
    print("model\tquestion\taggregate\tprior_better\tdelta\taccuracy\tcoverage\tusefulness\tsupport\tcommunication\twords\trun_id")
    for record in records:
        prior = PRIOR_BETTER[record["label"]][record["question"]]
        values = [
            record["label"], record["question"], record["aggregate"], prior,
            record["aggregate"] - prior,
            *(record["dimensions"][name] for name in DIMENSIONS),
            record["words"], record["run_id"],
        ]
        print("\t".join(f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))

    print("\nSCREENING_COUNTS")
    for label in RUN_IDS:
        cell = [record for record in records if record["label"] == label]
        met = sum(record["aggregate"] >= PRIOR_BETTER[label][record["question"]] for record in cell)
        print(label, f"met_or_beat={met}/6")

    print("\nFINDINGS")
    for record in records:
        print(f"## {record['label']} {record['question']} aggregate={record['aggregate']:.2f} run={record['run_id']}")
        print("RATIONALE accuracy:", record["rationales"]["legal_accuracy"])
        print("RATIONALE coverage:", record["rationales"]["material_issue_coverage"])
        for finding in record["findings"]:
            print("-", finding)

    print("\nANSWERS")
    for record in records:
        print(f"## {record['label']} {record['question']} {record['run_id']}")
        print(record["answer"])


if __name__ == "__main__":
    main()
