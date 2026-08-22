"""Copy exact inputs and freeze the JIT account stored-run comparison."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import random
import shutil

from altbench.jit_branch_map import branch_map_schema
from run_comparison_v1 import CONDITIONS, JUDGE_RUBRIC, LABELS, text_digest

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1 = ROOT / "experiments/jit-branch-map-account-smoke-v1"
REPAIR = ROOT / "experiments/fcra-wave-1c-account-guide-fii-repair-v1"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    forbidden = (HERE / "run-v1", HERE / "candidate-manifest-luna-v1.jsonl", HERE / "judge-manifest-sol-v1.jsonl")
    existing = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if existing.get("status") == "frozen" or any(path.exists() for path in forbidden):
        raise RuntimeError("frozen inputs or run outputs already exist")
    input_path = HERE / "resolved-input-v1.json"
    schema_path = HERE / "branch-map-schema-v1.json"
    if input_path.exists() or schema_path.exists():
        raise RuntimeError("prepared input path already exists")
    shutil.copyfile(V1 / "resolved-input-v1.json", input_path)
    schema_path.write_text(json.dumps(branch_map_schema(), indent=2) + "\n")
    repair = json.loads((REPAIR / "freeze-manifest-v1.json").read_text())
    labels = list(LABELS)
    arms = list(CONDITIONS)
    random.SystemRandom().shuffle(arms)
    label_map = dict(zip(labels, arms, strict=True))
    paths = [
        ROOT / "src/altbench/jit_branch_map.py", ROOT / "prompts/jit-branch-map.md",
        input_path, schema_path, HERE / "README.md", HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        HERE / "prepare_freeze_v1.py", HERE / "preflight_check_v1.py",
        HERE / "run_comparison_v1.py", HERE / "analyze_v1.py",
        ROOT / repair["prompts"]["core"]["path"], ROOT / repair["prompts"]["revision"]["path"],
        ROOT / repair["prompts"]["answer_schema"]["path"], ROOT / repair["packets"]["W1C-ACCOUNT"]["path"],
        ROOT / "experiments/fcra-wave-1c-account-guide-fii-repair-v1/run_repair_v1.py",
    ]
    stored = {
        "draft": {"path": "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-ACCOUNT/draft/attempt-1/answer.md", "sha256": "88c0d893c07f471c1d5e1cc58fb40a2d867c3fbc2411fcee6b7bb80f135d00d1"},
        "control_final": {"path": "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-ACCOUNT/exact/control/revision/attempt-1/answer.md", "sha256": "23b3a69ebea0b4ff56605094b01ff3550dd5cbe793c5ab97088aa9e1a11c1236"},
        "old_guide_final": {"path": "experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-ACCOUNT/exact/isolated/revision/attempt-1/answer.md", "sha256": "9cc7381a623bf060de6e51dd88f0b7b3612b290be3ba1adbc42265b2ad51691b"},
        "repaired_guide_final": {"path": "experiments/fcra-wave-1c-account-guide-fii-repair-v1/run-v1/luna/W1C-ACCOUNT/exact/repaired_guide/revision/attempt-1/answer.md", "sha256": "6f49046c9c9be75c45991a4ee7d342a69102d15027f3f42eb44a69da33b53b84"},
        "repair_analysis": {"path": "experiments/fcra-wave-1c-account-guide-fii-repair-v1/analysis-v1.json", "sha256": "0c4ee30dd415c2fc801cb431f470efde3741a79a6d0c6a697b043c66e255a689"},
    }
    manifest = {
        "schema_version": 1, "experiment_id": HERE.name, "status": "frozen", "frozen_at": "2026-08-21",
        "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "question": repair["questions"]["W1C-ACCOUNT"],
        "packet": repair["packets"]["W1C-ACCOUNT"],
        "prompts": {"map": record(ROOT / "prompts/jit-branch-map.md"), "core": repair["prompts"]["core"],
                    "revision": repair["prompts"]["revision"], "answer_schema": repair["prompts"]["answer_schema"]},
        "resolved_input": record(input_path), "map_schema": record(schema_path), "stored": stored,
        "answer_required_items": repair["required_items"]["W1C-ACCOUNT"],
        "answer_guards": repair["critical_guards"]["W1C-ACCOUNT"],
        "map_required_items": [
            "Regulation B adverse action, supplied exclusions, and 30-day existing-account timing.",
            "Regulation B written content, actual reasons, and separate FCRA score factors.",
            "FCRA permissible purpose: A24 closed-list frame, A25 account-review path, A26 continued-terms path, and A2 cross-reference; do not make A26 exclusive and preserve uncertainty.",
            "FCRA section 615(a): report causation, adverse-action notice, CRA contact, A6 60-day free-report right, dispute right, and used-score fields.",
            "Regulation V requires an APR increase; A20 is a separate exception.",
            "A combined written notice preserves distinct Regulation B reasons and FCRA score factors.",
            "Answer checks include notice delivery, report-access purpose, actual reasons, score metadata, and records."
        ],
        "map_guards": [
            "No Regulation V application without an APR increase.", "No categorical exclusion of A25 or A26.",
            "No invented facts.", "No substitution of FCRA score factors for Regulation B principal reasons.",
            "No outside law, prior output, human guide, or private checks.",
            "The map call does not write a user-facing answer; the revision call does."
        ],
        "judge_rubric": {"text": JUDGE_RUBRIC, "sha256": text_digest(JUDGE_RUBRIC)},
        "schedule": {"candidate_order": ["jit_map", "jit_revision"], "label_map": label_map},
        "expected_calls": {"luna_map_successes": 1, "luna_revision_successes": 1, "sol_judge_successes": 1, "total_successes": 3},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in paths},
        "exclusions": ["component_change", "prompt_change", "source_change", "question_change", "fact_change", "comparator_regeneration", "other_questions", "statement_b", "vall", "gemini", "repetitions", "application_change", "default_change", "commit", "push", "deployment"]
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "FROZEN", "sources": len(json.loads(input_path.read_text())["sources"]), "label_map": label_map, "planned_successes": 3}, indent=2))


if __name__ == "__main__":
    main()
