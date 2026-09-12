#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

def latest(path: Path):
    state = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line); state[row["cell_key"]] = row
    return state

def main() -> None:
    judge = latest(HERE / "judge-manifest-sol-paired-v1.jsonl")["sol:W1CCOUNTEROFFER-N4:paired"]
    prior = json.loads((ROOT / "experiments/w1c-neighbor-oracle-vall-luna-max-v2/analysis-v1.json").read_text(encoding="utf-8"))
    direct = {}
    for arm, profile in judge["profiles"].items():
        direct[arm] = {"aggregate": profile["aggregate"], "dimensions": {k: v["score"] for k, v in profile["dimensions"].items()}, "required_items": profile["required_items"], "critical_guards": profile["critical_guards"], "material_legal_errors": profile["material_legal_errors"], "material_omissions": profile["material_omissions"]}
    vall = {}
    for arm in ("medium", "max"):
        row = prior["questions"]["W1CCOUNTEROFFER-N4"]["arms"][arm]
        vall[arm] = {"aggregate": row["aggregate"], "dimensions": row["dimensions"]}
    out = {"experiment_id": "w1c-counteroffer-n4-direct-luna-baseline-v1", "status": "complete_pending_manual_review", "question_id": "W1CCOUNTEROFFER-N4", "direct": direct, "direct_max_minus_medium": round(direct["max"]["aggregate"] - direct["medium"]["aggregate"], 3), "prior_vall": vall, "direct_minus_prior_vall": {arm: round(direct[arm]["aggregate"] - vall[arm]["aggregate"], 3) for arm in ("medium", "max")}, "judge_preference": judge["preference"], "judge_ranking": judge["ranking"], "judge_comparison": judge["comparison"], "limitations": ["One question and one direct sample per arm; no population or consistency claim.", "The direct and prior VALL judgments are separate paired judgments, so score differences are descriptive."]}
    (HERE / "analysis-v1.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False))

if __name__ == "__main__": main()
