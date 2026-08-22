"""Fail-closed no-call checks for the account map compilation smoke test."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from altbench.jit_branch_map import BranchMapFact, BranchMapInput, BranchMapSource, branch_map_schema, render_branch_map_input
from experiment_input_v1 import resolved_input

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("manifest is not frozen")
    if (HERE / "run-v1").exists() or (HERE / "candidate-manifest-luna-v1.jsonl").exists():
        raise RuntimeError("run outputs already exist")
    if frozen["candidate"] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}:
        raise RuntimeError("candidate mismatch")
    if frozen["expected_calls"] != {"luna_map_successes": 1, "sol_successes": 0, "total_successes": 1}:
        raise RuntimeError("call-count mismatch")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    stored = json.loads((HERE / "resolved-input-v1.json").read_text())
    if stored != resolved_input():
        raise RuntimeError("resolved input does not match source packet")
    if json.loads((HERE / "branch-map-schema-v1.json").read_text()) != branch_map_schema():
        raise RuntimeError("stored schema does not match component schema")
    request = BranchMapInput(
        question=stored["question"],
        facts=tuple(BranchMapFact(**item) for item in stored["facts"]),
        sources=tuple(BranchMapSource(**item) for item in stored["sources"]),
        source_boundary=stored["source_boundary"],
    )
    rendered = render_branch_map_input(request)
    prompt = (ROOT / frozen["prompt"]["path"]).read_text()
    forbidden_prompt = ("W1C-ACCOUNT", "1681b", "Regulation B", "FCRA", "account review")
    if any(text.casefold() in prompt.casefold() for text in forbidden_prompt):
        raise RuntimeError("map prompt is not generic")
    private_text = "\n".join(frozen["map_required_items"] + frozen["critical_guards"])
    if private_text in rendered or "map_required_items" in rendered or "critical_guards" in rendered:
        raise RuntimeError("private evaluation material leaked")
    required_source_phrases = (
        "30 days after taking adverse action on an existing account",
        "notification given to an applicant when adverse action is taken shall be in writing",
        "review or collection of an account of, the consumer",
        "to review an account to determine whether the consumer continues to meet the terms of the account",
        "in connection with a review of an account under section 1681b(a)(3)(F)(ii)",
        "based in whole or in part on any information contained in a consumer report",
        "increases the annual percentage rate",
        "key factors that adversely affected the consumer's credit score does not satisfy the ECOA requirement",
    )
    if any(phrase not in rendered for phrase in required_source_phrases):
        raise RuntimeError("required source coverage missing")
    from altbench.stages import STAGE_REGISTRY
    if "jit_branch_map" in STAGE_REGISTRY:
        raise RuntimeError("candidate component must not be default-registered")
    print(json.dumps({"status": "PASS", "question": frozen["question_id"], "sources": len(stored["sources"]), "facts": len(stored["facts"]), "source_coverage": True, "prompt_generic": True, "private_checks_hidden": True, "component_disabled_by_default": True, "planned_calls": 1}, indent=2))


if __name__ == "__main__":
    main()
