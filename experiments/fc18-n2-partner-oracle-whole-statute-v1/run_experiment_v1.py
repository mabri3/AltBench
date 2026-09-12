#!/usr/bin/env python3
import argparse, json, time
from hashlib import sha256
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT / "experiments/source-adjudicated-pair-failures-partner-oracle-v1/resolved-inputs-v1.json"
PRIOR_MESSAGES = ROOT / "experiments/source-adjudicated-pair-failures-partner-oracle-v1/run-v1/selector/BRANCH-TERRA-FC18N2/attempt-1/messages.json"

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def freeze():
    source = json.loads(SOURCE.read_text())
    cell = source["cells"]["BRANCH-TERRA-FC18N2"]
    resolved = {
        "schema_version": 1,
        "experiment_id": "fc18-n2-partner-oracle-whole-statute-v1",
        "cell": cell,
        "source_sha256": digest(SOURCE),
        "prior_messages_sha256": digest(PRIOR_MESSAGES),
        "oracle": source["oracles"]["BRANCH-TERRA-FC18N2"]
    }
    (HERE / "resolved-inputs-v1.json").write_text(json.dumps(resolved, indent=2) + "\n")
    files = [HERE / name for name in ("selector-prompt-v1.md", "selector-schema-v1.json", "resolved-inputs-v1.json", "origin-v1.md", "test-protocol-v1.md", "source-coverage-v1.md")]
    manifest = {
        "schema_version": 1,
        "experiment_id": resolved["experiment_id"],
        "status": "frozen",
        "created_on": "2026-09-01",
        "selector": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "expected_calls": {"selector": 1, "judge": 0},
        "contrast": "append whole-statute instruction only",
        "frozen_artifacts": {str(p.relative_to(ROOT)): digest(p) for p in files}
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "run"), default="run")
    args = parser.parse_args()
    freeze()
    manifest = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    resolved = json.loads((HERE / "resolved-inputs-v1.json").read_text())
    prior = json.loads(PRIOR_MESSAGES.read_text())
    for path, expected in manifest["frozen_artifacts"].items():
        if digest(ROOT / path) != expected:
            raise RuntimeError(f"changed frozen artifact: {path}")
    messages = [
        {"role": "system", "content": (HERE / "selector-prompt-v1.md").read_text().rstrip()},
        prior[1]
    ]
    expected_system = prior[0]["content"] + "\n\nRead the whole statute first, then make your assessment."
    checks = {
        "one_cell": resolved["cell"]["labels"] == {"Candidate B": "target", "Candidate A": "wrong"},
        "prior_user_message_exact": messages[1] == prior[1],
        "only_system_append": messages[0]["content"] == expected_system,
        "one_call_no_judge": manifest["expected_calls"] == {"selector": 1, "judge": 0}
    }
    if not all(checks.values()):
        raise RuntimeError(checks)
    print(json.dumps({"status": "PASS", "checks": checks}, indent=2))
    if args.phase == "check":
        return
    run_dir = HERE / "run-v1/selector/FC18-N2/attempt-1"
    run_dir.mkdir(parents=True, exist_ok=False)
    (run_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n")
    load_playmaker_provider_env()
    began = time.monotonic()
    result = build_model_client(ModelChoice(**manifest["selector"])).call(messages, schema=json.loads((HERE / "selector-schema-v1.json").read_text()))
    value = json.loads(result.text or "")
    if value.get("selected_label") not in resolved["cell"]["labels"] or not str(value.get("reasoning", "")).strip():
        raise RuntimeError("invalid selector output")
    arm = resolved["cell"]["labels"][value["selected_label"]]
    row = {"selected_label": value["selected_label"], "selected_arm": arm, "target_match": arm == "target", "reasoning": value["reasoning"].strip(), "latency_ms": round((time.monotonic() - began) * 1000, 3), "metrics": dict(result.metrics)}
    (run_dir / "selection.json").write_text(json.dumps(value, indent=2) + "\n")
    (HERE / "selector-result-v1.json").write_text(json.dumps(row, indent=2) + "\n")
    print("SELECTOR_DONE " + json.dumps(row))

if __name__ == "__main__":
    main()
