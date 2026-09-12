#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

def rows(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

def latest(path: Path) -> dict[str, dict]:
    return {row["cell_key"]: row for row in rows(path)}

def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    candidates = rows(HERE / "candidate-manifest-v1.jsonl")
    finals = latest(HERE / "candidate-manifest-v1.jsonl")
    judge = latest(HERE / "judge-manifest-sol-four-way-v1.jsonl")["sol:four-way"]
    profiles = judge["profiles"]
    cells = [f"{effort}:{arm}" for effort in frozen["efforts"] for arm in frozen["arms"]]
    absolute = {}
    resources = {}
    for cell in cells:
        effort, arm = cell.split(":")
        profile = profiles[cell]
        state_rows = [row for row in candidates if row.get("effort") == effort and row.get("arm") == arm and row.get("status") == "state_complete"]
        final = finals[f"{cell}:final"]
        final_state_path = ROOT / final["artifact_dir"] / f"iteration-{final['iterations']}" / "attempt-1" / "state.json"
        final_state = json.loads(final_state_path.read_text(encoding="utf-8"))
        absolute[cell] = {
            "aggregate": profile["aggregate"],
            "dimensions": {name: value["score"] for name, value in profile["dimensions"].items()},
            "required_items": {row["id"]: row["status"] for row in profile["required_items"]},
            "critical_guards": {row["id"]: row["status"] for row in profile["critical_guards"]},
            "material_legal_errors": profile["material_legal_errors"],
            "material_omissions": profile["material_omissions"],
            "overall_rationale": profile["overall_rationale"],
        }
        resources[cell] = {
            "iterations": final["iterations"], "completion": final["completion"], "words": final["words"],
            "candidate_latency_ms": round(sum(row["latency_ms"] for row in state_rows), 3),
            "final_counterarguments": len(final_state["counterarguments"]),
            "final_open_issues": len(final_state["open_issues"]),
            "final_unresolved_action_changing": len(final_state["unresolved_action_changing_counterarguments"]),
        }
    contrasts = {}
    for effort in frozen["efforts"]:
        control = absolute[f"{effort}:adaptive"]
        treatment = absolute[f"{effort}:counterargument"]
        contrasts[effort] = {
            "aggregate_counterargument_minus_adaptive": round(treatment["aggregate"] - control["aggregate"], 3),
            "dimension_deltas": {name: treatment["dimensions"][name] - control["dimensions"][name] for name in frozen["weights"]},
            "pairwise_winner": next(value["winner"] for value in judge["pairwise"].values() if value["candidate_1"].startswith(effort) and value["candidate_2"].startswith(effort)),
        }
    prior = json.loads((ROOT / "experiments/w1c-counteroffer-n4-direct-luna-baseline-v1/analysis-v1.json").read_text(encoding="utf-8"))
    output = {
        "experiment_id": frozen["experiment_id"], "status": "complete", "question_id": frozen["question_id"],
        "absolute_ranking": [{"cell": cell, "aggregate": absolute[cell]["aggregate"]} for cell in judge["ranking"]],
        "absolute": absolute, "counterargument_contrasts": contrasts,
        "judge": {"ranking": judge["ranking"], "overall_winner": judge["overall_winner"], "pairwise": judge["pairwise"], "overall_comparison": judge["overall_comparison"], "latency_ms": judge["latency_ms"]},
        "resources": resources,
        "integrity": {"candidate_calls": len([row for row in candidates if row.get("status") == "state_complete"]), "candidate_errors": len([row for row in candidates if row.get("status") == "iteration_error"]), "judge_calls": 1, "judge_attempt": judge["attempt"], "all_cells_answered": all(finals.get(f"{cell}:final", {}).get("status") == "answered" for cell in cells), "all_normal_completion": all(finals[f"{cell}:final"]["completion"] == "normal_completion" for cell in cells)},
        "contextual_prior_scores": {"direct": {effort: prior["direct"][effort]["aggregate"] for effort in frozen["efforts"]}, "vall": {effort: prior["prior_vall"][effort]["aggregate"] for effort in frozen["efforts"]}},
        "mechanism_trace": {
            "medium_adaptive": "The first state treated FCRA adverse action as unresolved; iteration 2 changed to no section 615(a) duty, and the final preserved that result.",
            "medium_counterargument": "The loop reached no section 615(a) duty but accepted interpretive uncertainty and a counsel hold, creating treatment-caused actionability and scope losses.",
            "max_adaptive": "The loop selected the adverse-to-interests branch in iteration 1 and never resolved it; the final softened the error into two readings and retained a hold.",
            "max_counterargument": "The loop found the exact-grant counterargument, marked it defeated using comparative cost, and made the wrong section 615(a) conclusion definitive.",
        },
        "manual_reconciliation": {"judge_profile_changes": {}, "judge_review": "No score or item correction. The pairwise ordering matches the final answers and frozen reference.", "instrument_note": "Medium treatment added counterarguments while its new-counterargument field remained empty early in the run. Its register was stable for the final four iterations, so this did not cause premature completion but shows that host-side set-difference validation is needed in a later implementation."},
        "limits": ["One experimental-coverage-only question and one sample per cell.", "One blind Sol Medium four-way judgment; no independent model-family review.", "Stored direct and VALL scores used separate judgments and are contextual, not causal controls."],
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2, ensure_ascii=False))

if __name__ == "__main__": main()
