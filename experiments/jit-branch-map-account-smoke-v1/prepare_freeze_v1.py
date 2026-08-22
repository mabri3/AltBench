"""Generate and freeze the exact map-only experiment inputs."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from altbench.jit_branch_map import branch_map_schema
from experiment_input_v1 import PACKET, resolved_input

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    forbidden = (HERE / "run-v1", HERE / "candidate-manifest-luna-v1.jsonl")
    if any(path.exists() for path in forbidden):
        raise RuntimeError("run outputs already exist")
    input_path = HERE / "resolved-input-v1.json"
    schema_path = HERE / "branch-map-schema-v1.json"
    input_path.write_text(json.dumps(resolved_input(), indent=2, ensure_ascii=False) + "\n")
    schema_path.write_text(json.dumps(branch_map_schema(), indent=2) + "\n")
    paths = [
        ROOT / "src/altbench/jit_branch_map.py",
        ROOT / "prompts/jit-branch-map.md",
        PACKET,
        input_path,
        schema_path,
        HERE / "experiment_input_v1.py",
        HERE / "run_map_smoke_v1.py",
        HERE / "preflight_check_v1.py",
    ]
    prior = json.loads((ROOT / "experiments/fcra-wave-1c-isolated-question-guide-v2/freeze-manifest-v1.json").read_text())
    manifest = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "frozen_at": "2026-08-21",
        "decision_stage": "component smoke test",
        "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "question_id": "W1C-ACCOUNT",
        "question_sha256": hashlib.sha256(prior["questions"]["W1C-ACCOUNT"]["question"].encode()).hexdigest(),
        "prompt": {"path": "prompts/jit-branch-map.md", "sha256": digest(ROOT / "prompts/jit-branch-map.md")},
        "packet": {"path": str(PACKET.relative_to(ROOT)), "sha256": digest(PACKET)},
        "resolved_input": {"path": str(input_path.relative_to(ROOT)), "sha256": digest(input_path)},
        "output_schema": {"path": str(schema_path.relative_to(ROOT)), "sha256": digest(schema_path)},
        "expected_calls": {"luna_map_successes": 1, "sol_successes": 0, "total_successes": 1},
        "map_required_items": [
            "Regulation B adverse-action classification, fixed exceptions, and 30-day existing-account timing.",
            "Regulation B written notice content, specific principal reasons, and the separate score-factor rule.",
            "FCRA permissible-purpose analysis under both 15 U.S.C. 1681b(a)(3)(A) and (F)(ii), with the 1681a(k)(1)(B)(iv) cross-reference and calibrated uncertainty.",
            "FCRA section 615(a) report causation, adverse-action notice, 60-day free-report right, CRA contact, and used-score fields.",
            "Regulation V account-review pricing branch does not apply without an APR increase, plus the 1022.74(b) relationship.",
            "Combined written notice preserves distinct Regulation B reasons and FCRA score factors.",
            "Answer checks include immediate notice, purpose/access documentation, cause and reason-code records, and delivery controls."
        ],
        "critical_guards": [
            "Do not apply the Regulation V account-review pricing notice without an APR increase.",
            "Do not categorically exclude either supplied FCRA account-review permissible-purpose branch.",
            "Do not invent delinquency, default, inactivity, termination, or class-wide facts.",
            "Do not treat FCRA score factors as Regulation B principal reasons.",
            "Do not use outside law, a human guide, private checks, or a prior candidate answer.",
            "Do not write the user-facing final answer."
        ],
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in paths},
        "exclusions": ["final_answer", "generic_verifier_comparison", "sol_judgment", "other_questions", "routing", "vall", "gemini", "repetitions", "application_integration", "default_change"],
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({"status": "FROZEN", "sources": len(resolved_input()["sources"]), "artifacts": len(paths), "planned_calls": 1}, indent=2))


if __name__ == "__main__":
    main()
