"""Analyze the frozen Regulation B repair experiment from local run artifacts."""

from __future__ import annotations

import json
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any

from run_repair_v2 import ORDER


ROOT = Path(__file__).resolve().parents[2]
RUNS_ROOT = ROOT / ".altbench/runs"
RUN_IDS = {
    "luna": [
        "44c8a764935944a8b5f7d9959a034a3b", "d86f0d279a8d4f28a1bbb83db428b9bb",
        "e3f92365aa03412e81718f40e70b5716", "e8c5c26c3bb64c338a50623441dca398",
        "2046bd43be0c4f289b6ba280060a361c", "6b08a41d1c2642998c7ed0e098b15af9",
        "3d3f6433d2cd48f8b3e14bc947b2efff", "b9076ce1f31f41169eb9bdd13c756bde",
        "c2efa2d887bc46ae9a715f9e18cde21f", "9dea167f8e524f8d8f311c7ebeb7f84a",
        "e56493bc0a3444898f31d938dad6a405", "ab82f6acbe80486da2f81c756e37ebce",
        "74bf33ad089c444daf004c435ceec766", "8c066fc698c744799950539b1b83eb92",
        "9d49a34cb6734c48b1352ea77a6fc9de", "cc87c4bee22d4016bd31556af8cb33e6",
        "4e9b2d37943e4cfbb0e30cce70ba6001", "d7cf9ace6317471db46922855b74ea13",
    ],
    "gemini": [
        "97d18a4e5741415b9c3385497da696ee", "9f44206924a448e48bc52e17f25fb5f4",
        "041a4939ad854bd18a1cb7646e5dc27e", "e5cb411e507f41b582a6d0b7276481be",
        "7bacb5d9d30e4c9f806499d38e827e32", "29a0c02c81ad41afaae62dfe356c57e5",
        "44368b4cd6a1449ea8cb7189fecdaab9", "45eaf70459dd4979b5dcc9cf3aafb5b9",
        "95fed6588f5c4dd1b605a0ccc31ae6e2", "75472dfbec4e4ffda3b5e0fb03aed479",
        "15ac51a3660f459c9037a7b9c03b8805", "94d36ad5a6da46b28d4c999eb24fd37d",
        "b39a8fdad0c14e86ae3fb1a1561d3b9f", "6ff24ffcd06c45458e25f8145a8f5450",
        "cae29aabdce44c328cc4c0e600bb6b15", "c713f1e81b2047b0af24fad7fe060e7a",
        "179ce6b786114eee8e06971b3c2d6032", "d368c86b1ad34e3fa42924c389f90c43",
    ],
    "deepseek": [
        "63b3e071fbd547baac2428d6f7b5fac2", "e6f7e8b0c12f4c0e8f0ef2375295300c",
        "30cc46ff6f3042cc8823ab002ed3a2bb", "cc91bb4868c24965810163f04d091113",
        "f7035270a169428bbc9476e980f20dfa", "6b5e8412f5614215afe64ff4413bc893",
        "be51f0bd58ac428e924b2bb21fc7171f", "57507208a4924f0dba3eb535d758fd7e",
        "b2cb4714b23346dc98710351b3903b35", "0f7ab785cb2a4da78e65efba09f0ce55",
        "0854087fd56e44ca976159e7a8c12e49", "335dca68a96e4273a222c8c4d9656bac",
        "dffd118181ff41aebc1da0211e9bc74d", "45d2abd1dac74cd1bdfb291751190a9f",
        "d011fa9a523c47be9879d5b56f815fcd", "0647418cfd874880aa21d0bf8f48069b",
        "1315c0404ce14d258019003355a4b887", "b485095f924c449bbb57d52afbbb3fd7",
    ],
}

DIMENSIONS = [
    "legal_accuracy",
    "material_issue_coverage",
    "practical_usefulness_actionability",
    "source_support_traceability",
    "communication_quality",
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
        "judge_command": evaluation.get("runner", {}).get("command", []),
    }


def main() -> None:
    records = [
        read_run(label, run_id, expected)
        for label, run_ids in RUN_IDS.items()
        for run_id, expected in zip(run_ids, ORDER, strict=True)
    ]
    assert len(records) == 54 and len({record["run_id"] for record in records}) == 54

    expected_models = {
        "luna": ("chatgpt", "gpt-5.6-luna", "medium"),
        "gemini": ("antigravity", "gemini-3.7-flash-medium", "medium"),
        "deepseek": ("neuralwatt", "deepseek-ai/DeepSeek-V4-Flash", "default"),
    }
    expected_source_hashes = {
        "authority": [
            "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
            "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
        ],
        "rules_v2": [
            "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
            "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
            "865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e",
        ],
        "casebook_v2": [
            "9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1",
            "7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d",
            "4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f",
        ],
    }
    errors = []
    for record in records:
        snapshot = record["snapshot"]
        model = snapshot["model"]
        if (model["provider"], model["model"], model["effort"]) != expected_models[record["label"]]:
            errors.append(f"{record['run_id']}: model mismatch")
        hashes = [source["sha256"] for source in snapshot["sources"]]
        if hashes != expected_source_hashes[record["treatment"]]:
            errors.append(f"{record['run_id']}: source mismatch")
        if snapshot["source_failures"]:
            errors.append(f"{record['run_id']}: source failure")
        if snapshot["harness"]["sha256"] != "7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a":
            errors.append(f"{record['run_id']}: harness mismatch")
        if snapshot["workspace"] is not None or snapshot["plugins"] or snapshot["research"]["search_transports"]:
            errors.append(f"{record['run_id']}: disabled capability active")
        if "gpt-5.6-sol" not in record["judge_command"] or 'model_reasoning_effort="medium"' not in record["judge_command"]:
            errors.append(f"{record['run_id']}: judge mismatch")

    print(f"VALIDATION records={len(records)} errors={len(errors)}")
    for error in errors:
        print("ERROR", error)

    print("\nTREATMENT_MEANS")
    print("model\ttreatment\tn\taggregate\taccuracy\tcoverage\tusefulness\tsupport\tcommunication\twords\trange\tcalls\tlatency_s\ttokens\tcost")
    for label in RUN_IDS:
        for treatment in ("authority", "rules_v2", "casebook_v2"):
            cell = [r for r in records if r["label"] == label and r["treatment"] == treatment]
            aggregates = [r["aggregate"] for r in cell]
            dimension_means = [mean([r["dimensions"][name] for r in cell]) for name in DIMENSIONS]
            token_values = [r["tokens"] for r in cell if isinstance(r["tokens"], (int, float))]
            cost_values = [r["cost"] for r in cell if isinstance(r["cost"], (int, float))]
            values = [
                label, treatment, len(cell), mean(aggregates), *dimension_means,
                mean([r["words"] for r in cell]), max(aggregates) - min(aggregates),
                sum(r["calls"] for r in cell), sum(r["latency_ms"] for r in cell) / 1000,
                sum(token_values) if token_values else None,
                sum(cost_values) if cost_values else None,
            ]
            print("\t".join("NA" if value is None else f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))

    print("\nBLOCK_MEANS")
    print("model\tquestion\tauthority\trules_v2\tcasebook_v2\tcasebook-rules\trules-authority\tcasebook-authority")
    for label in RUN_IDS:
        for question in ("Q4", "Q5", "Q6"):
            scores = {}
            for treatment in ("authority", "rules_v2", "casebook_v2"):
                cell = [r["aggregate"] for r in records if r["label"] == label and r["question"] == question and r["treatment"] == treatment]
                scores[treatment] = mean(cell)
            values = [
                label, question, scores["authority"], scores["rules_v2"], scores["casebook_v2"],
                scores["casebook_v2"] - scores["rules_v2"],
                scores["rules_v2"] - scores["authority"],
                scores["casebook_v2"] - scores["authority"],
            ]
            print("\t".join(f"{value:.2f}" if isinstance(value, float) else str(value) for value in values))

    print("\nLOWER_FORMAT_FINDINGS")
    for label in RUN_IDS:
        for question in ("Q4", "Q5", "Q6"):
            rules_mean = mean([r["aggregate"] for r in records if r["label"] == label and r["question"] == question and r["treatment"] == "rules_v2"])
            casebook_mean = mean([r["aggregate"] for r in records if r["label"] == label and r["question"] == question and r["treatment"] == "casebook_v2"])
            lower = "casebook_v2" if casebook_mean < rules_mean else "rules_v2" if rules_mean < casebook_mean else None
            if not lower:
                continue
            print(f"## {label} {question} lower={lower} delta={casebook_mean-rules_mean:.2f}")
            for record in records:
                if record["label"] == label and record["question"] == question and record["treatment"] == lower:
                    print(f"RUN {record['run_id']} aggregate={record['aggregate']:.2f}")
                    for finding in record["findings"]:
                        print("-", finding)

    print("\nDIAGNOSTICS")
    for label in RUN_IDS:
        cell = [r for r in records if r["label"] == label]
        print(
            label,
            f"diagnostic_runs={sum(bool(r['diagnostics']) for r in cell)}",
            f"visible_json={sum(r['visible_json'] for r in cell)}",
        )

    print("\nRUN_LEDGER")
    for record in records:
        scores = record["dimensions"]
        print(
            "\t".join(
                [
                    record["label"], record["question"], str(record["repetition"]),
                    record["treatment"], record["run_id"], f"{record['aggregate']:.2f}",
                    *(f"{scores[name]:.2f}" for name in DIMENSIONS),
                    str(record["words"]), f"{record['latency_ms']/1000:.2f}",
                    "NA" if record["tokens"] is None else str(record["tokens"]),
                ]
            )
        )


if __name__ == "__main__":
    main()
