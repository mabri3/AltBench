#!/usr/bin/env python3
import argparse, json, time
from hashlib import sha256
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT / "experiments/source-adjudicated-pair-failures-partner-selector-v1/resolved-inputs-v1.json"
PRIOR = ROOT / "experiments/source-adjudicated-pair-failures-partner-selector-v1/analysis-v1.json"
ORACLES = {
    "CAL-DENIAL": "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md",
    "CAL-COUNTEROFFER": "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-COUNTEROFFER.md",
    "CAL-RB02": "experiments/fcra-wave-1c-isolated-question-guide-v2/packets/RB-02.md",
    "BRANCH-TERRA-FC18N2": "experiments/jit-v24-clean-new-questions-luna-v1/oracle-v3/FC-18/packet.md",
    "BRANCH-LUNA-FC18": "experiments/jit-v24-clean-new-questions-luna-v1/oracle-v3/FC-18/packet.md",
    "BRANCH-LUNA-W1": "experiments/w1c-neighbor-oracle-vall-v1/oracle-v1/W1CCOUNTEROFFER-N4/packet.md",
    "W1C-ORIGINAL-DENIAL": "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md",
}

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def checked_read(rec):
    path = ROOT / rec["path"]
    if digest(path) != rec["sha256"]:
        raise RuntimeError(f"changed source: {path}")
    return path.read_text(encoding="utf-8")

def freeze():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    resolved = {
        "schema_version": 1,
        "experiment_id": "source-adjudicated-pair-failures-partner-oracle-v1",
        "source_sha256": digest(SOURCE),
        "prior_analysis_sha256": digest(PRIOR),
        "cells": source["cells"],
        "oracles": {key: {"path": path, "sha256": digest(ROOT / path)} for key, path in ORACLES.items()},
        "defective_key_diagnostics": ["CAL-COUNTEROFFER", "BRANCH-LUNA-W1"],
    }
    resolved_path = HERE / "resolved-inputs-v1.json"
    resolved_path.write_text(json.dumps(resolved, indent=2) + "\n", encoding="utf-8")
    frozen_files = [HERE / name for name in ("selector-prompt-v1.md", "selector-schema-v1.json", "resolved-inputs-v1.json", "origin-v1.md", "test-protocol-v1.md", "source-coverage-v1.md")]
    manifest = {
        "schema_version": 1,
        "experiment_id": resolved["experiment_id"],
        "status": "frozen",
        "created_on": "2026-09-01",
        "selector": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "expected_calls": {"selector": 7, "judge": 0},
        "contrast": "add best available question-specific official-law packet",
        "frozen_artifacts": {str(p.relative_to(ROOT)): digest(p) for p in frozen_files},
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "run"), default="run")
    args = parser.parse_args()
    freeze()
    manifest = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    resolved = json.loads((HERE / "resolved-inputs-v1.json").read_text())
    for path, expected in manifest["frozen_artifacts"].items():
        if digest(ROOT / path) != expected:
            raise RuntimeError(f"changed frozen artifact: {path}")
    if set(resolved["cells"]) != set(ORACLES):
        raise RuntimeError("cell/oracle mismatch")
    print(json.dumps({"status": "PASS", "checks": {"seven_cells": len(resolved["cells"]) == 7, "same_source": digest(SOURCE) == resolved["source_sha256"], "seven_calls": manifest["expected_calls"] == {"selector": 7, "judge": 0}}}, indent=2))
    if args.phase == "check":
        return
    load_playmaker_provider_env()
    client = build_model_client(ModelChoice(**manifest["selector"]))
    schema = json.loads((HERE / "selector-schema-v1.json").read_text())
    system = (HERE / "selector-prompt-v1.md").read_text().rstrip()
    rows = []
    for cell_id, cell in resolved["cells"].items():
        question = cell["question"]
        facts = "\n".join(f"- {item}" for item in question["facts"])
        answers = {label: checked_read(cell["answers"][arm]) for label, arm in cell["labels"].items()}
        oracle_rec = resolved["oracles"][cell_id]
        oracle_path = ROOT / oracle_rec["path"]
        if digest(oracle_path) != oracle_rec["sha256"]:
            raise RuntimeError(f"changed oracle: {oracle_path}")
        decision = question.get("decision_requested", question["question"])
        user = f"QUESTION\n{question['question']}\n\nFIXED FACTS\n{facts}\n\nDECISION REQUESTED\n{decision}\n\nSUPPLIED UNDERLYING LAW\n{checked_read(cell['authority']).rstrip()}\n\nQUESTION-SPECIFIC ORACLE TEXT\n{oracle_path.read_text().rstrip()}\n\nCandidate A\n{answers['Candidate A'].rstrip()}\n\nCandidate B\n{answers['Candidate B'].rstrip()}\n"
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        run_dir = HERE / "run-v1" / "selector" / cell_id / "attempt-1"
        if (run_dir / "selection.json").exists():
            value = json.loads((run_dir / "selection.json").read_text())
            arm = cell["labels"][value["selected_label"]]
            rows.append({"cell_id": cell_id, "selected_label": value["selected_label"], "selected_arm": arm, "target_match": arm == "target", "reasoning": value["reasoning"].strip(), "latency_ms": None, "metrics": {}, "preserved_from_interrupted_run": True})
            continue
        run_dir.mkdir(parents=True, exist_ok=False)
        (run_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n")
        began = time.monotonic()
        result = client.call(messages, schema=schema)
        value = json.loads(result.text or "")
        if value.get("selected_label") not in cell["labels"] or not str(value.get("reasoning", "")).strip():
            raise RuntimeError(f"invalid output: {cell_id}")
        arm = cell["labels"][value["selected_label"]]
        row = {"cell_id": cell_id, "selected_label": value["selected_label"], "selected_arm": arm, "target_match": arm == "target", "reasoning": value["reasoning"].strip(), "latency_ms": round((time.monotonic() - began) * 1000, 3), "metrics": dict(result.metrics)}
        (run_dir / "selection.json").write_text(json.dumps(value, indent=2) + "\n")
        rows.append(row)
        print("SELECTOR_DONE " + json.dumps(row))
    (HERE / "selector-results-v1.json").write_text(json.dumps(rows, indent=2) + "\n")

if __name__ == "__main__":
    main()
