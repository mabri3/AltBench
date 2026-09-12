#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
def digest(p: Path) -> str: return sha256(p.read_bytes()).hexdigest()

def main() -> None:
    cal = json.loads((ROOT / "experiments/judge-model-calibration-luna-terra-v1/freeze-manifest-v6.json").read_text())
    clean = json.loads((ROOT / "experiments/fcra-wave-1c-isolated-question-guide-v2/freeze-manifest-v1.json").read_text())
    sol = json.loads((ROOT / "experiments/sol-light-neutral-cross-examination-v1/freeze-manifest-v1.json").read_text())
    cross = json.loads((ROOT / "experiments/cross-model-claim-adjudication-v1/freeze-manifest-v2.json").read_text())
    old = json.loads((ROOT / "experiments/w1c-luna-selector-only-replay-v1/resolved-inputs-v2.json").read_text())
    cells = {}
    for key, qid, target, wrong, label in [
        ("CAL-DENIAL", "W1C-DENIAL", "new_luna_jit", "prior_isolated", "Candidate A"),
        ("CAL-COUNTEROFFER", "W1C-COUNTEROFFER", "prior_isolated", "new_luna_jit", "Candidate B"),
        ("CAL-RB02", "RB-02", "prior_isolated", "new_gemini_jit", "Candidate A"),
    ]:
        other = "Candidate B" if label == "Candidate A" else "Candidate A"
        cells[key] = {"issue_id": qid, "source_family": "historical_calibration", "question": cal["questions"][qid], "authority": clean["packets"][qid], "answers": {"target": cal["selected_answers"][qid][target], "wrong": cal["selected_answers"][qid][wrong]}, "labels": {label: "target", other: "wrong"}, "target_arm": "target", "target_basis": "latest source-adjudicated historical winner"}
    for key, source_key, target, wrong, label, basis in [
        ("BRANCH-TERRA-FC18N2", "terra_medium:FC18-N2", "raw", "direct", "Candidate B", "lawyer-confirmed"),
        ("BRANCH-LUNA-FC18", "luna_medium:FC-18", "direct", "raw", "Candidate A", "source-adjudicated"),
        ("BRANCH-LUNA-W1", "luna_medium:W1CCOUNTEROFFER-N4", "direct", "raw", "Candidate B", "source-adjudicated"),
    ]:
        qid = cross["cells"][source_key]["question_id"]
        q = sol["questions"][qid]
        paths = {arm: f"experiments/sol-light-neutral-cross-examination-v1/run-v1/{source_key}/sol-{arm}.md" for arm in (target, wrong)}
        answers = {"target": {"path": paths[target], "sha256": digest(ROOT / paths[target])}, "wrong": {"path": paths[wrong], "sha256": digest(ROOT / paths[wrong])}}
        other = "Candidate B" if label == "Candidate A" else "Candidate A"
        cells[key] = {"issue_id": qid, "source_family": "disputed_branch", "question": q, "authority": q["packet"], "answers": answers, "labels": {label: "target", other: "wrong"}, "target_arm": "target", "target_basis": basis}
    src = old["cells"]["W1C-DENIAL"]
    cells["W1C-ORIGINAL-DENIAL"] = {"issue_id": "W1C-DENIAL", "source_family": "original_selector", "question": src["question"], "authority": src["authority"], "answers": {"target": src["answers"]["control"], "wrong": src["answers"]["statement_a"]}, "labels": {"Candidate A": "target", "Candidate B": "wrong"}, "target_arm": "target", "target_basis": "source-adjudicated and manually reviewed"}
    resolved = {"schema_version": 1, "experiment_id": "source-adjudicated-pair-failures-partner-selector-v1", "cells": cells}
    rp = HERE / "resolved-inputs-v1.json"; rp.write_text(json.dumps(resolved, indent=2, ensure_ascii=False) + "\n")
    files = [HERE / n for n in ("origin-v1.md", "test-protocol-v1.md", "source-coverage-v1.md", "selector-prompt-v1.md", "selector-schema-v1.json", "resolved-inputs-v1.json")]
    manifest = {"schema_version": 1, "experiment_id": resolved["experiment_id"], "status": "frozen", "created_on": "2026-09-01", "selector": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}, "expected_calls": {"selector": 7, "judge": 0, "total_new": 7}, "target_label_balance": {"Candidate A": 4, "Candidate B": 3}, "frozen_artifacts": {str(p.relative_to(ROOT)): digest(p) for p in files}}
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "cells": len(cells)}, indent=2))
if __name__ == "__main__": main()
