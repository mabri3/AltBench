#!/usr/bin/env python3
"""Preflight the exact-reuse Sol High selector experiment."""

import hashlib
import json
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, supported_efforts

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-adaptive-packet-selection-v1"
EXPECTED = {
    "selection-candidate-inputs-v1.json": "8ed79b69f4ce6457995491cef7b7e5eca211214add78e123f4a29902a33a7129",
    "resolved-prompts-v1.json": "6517478ebf72cea4f65e68201e335a4e3748c120501155a7508e38df699e562c",
    "selectable-units-v1.json": "5c5e34954f77bdb2eab0f5afd4a6825082d5735d99f2bcde502b0edeaad6422b",
    "selection-prompt-v1.md": "8d48707df2ee940355c6c3595acf1412c6608ec9d0a093bda21c8a2ae286e1cf",
    "selection-schema-v1.json": "d5e17983e503ceeaebbb271af312422cf6024da8cdf15cd710b979ddd12c28e7",
    "feasibility-analysis-v1.json": "bd377b53108f1be759777f2db8f0e4133e951b2e7cba57adda68b170461cff39",
    "raw-results-v1.json": "37a96eaad858b199bd74772608a4e9173ceec61db974a42469e01ecf1c7b6c44",
    "selected-packets-v1.json": "16e760f526200364c1eed04aff5694fcfd4825086869f84d6e2a97b7669ab2d8",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    output = HERE / "preflight-v1.json"
    if output.exists():
        raise FileExistsError(output)
    checks = {name: digest(PRIOR / name) == expected for name, expected in EXPECTED.items()}
    resolved = json.loads((PRIOR / "resolved-prompts-v1.json").read_text())
    inputs = json.loads((PRIOR / "selection-candidate-inputs-v1.json").read_text())
    runner = (HERE / "run_selection_v1.py").read_text()
    choice = ModelChoice("chatgpt", "gpt-5.6-sol", "high")
    build_model_client(choice)
    checks.update({
        "four_questions": [r["question_id"] for r in inputs["questions"]] == ["W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01"],
        "four_resolved_prompts": len(resolved["prompts"]) == 4,
        "sol_high_available": "high" in supported_efforts("chatgpt"),
        "candidate_evaluator_separation": all(term not in runner for term in ("qrels-v1.json", "feasibility-analysis-v1.json", "analysis-v1.json")),
        "no_luna_selection_input": "PRIOR / \"selected-packets-v1.json\"" not in runner,
        "new_outputs": all(not (HERE / name).exists() for name in ("selected-packets-v1.json", "model-trace-v1.json", "model-events-v1.jsonl", "raw-results-v1.json", "qrel-review-v1.json")),
        "expected_primary_calls": json.loads((HERE / "schedule-v1.json").read_text())["primary_calls"] == 4,
    })
    passed = all(checks.values())
    output.write_text(json.dumps({"schema_version": 1, "status": "pass" if passed else "fail", "checks": checks}, indent=2) + "\n")
    print("PREFLIGHT", "PASS" if passed else "FAIL", len(checks), "checks")
    if not passed:
        raise RuntimeError("preflight failed")


if __name__ == "__main__":
    main()
