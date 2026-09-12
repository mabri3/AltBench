#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import sys
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
TEMPLATE_PATH = ROOT / "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-terra-v1/run_experiment_v1.py"

spec = importlib.util.spec_from_file_location("react_loop_template_fc18n2", TEMPLATE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load frozen ReAct-loop template")
runner = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = runner
spec.loader.exec_module(runner)

runner.ROOT = ROOT
runner.HERE = HERE
runner.FREEZE = HERE / "freeze-manifest-v1.json"
runner.RUN_ROOT = HERE / "run-v1"
runner.MANIFEST = HERE / "candidate-manifest-v1.jsonl"
runner.JUDGE_MANIFEST = HERE / "judge-manifest-sol-four-way-v1.jsonl"


def question_block(frozen: Mapping[str, Any]) -> str:
    question = frozen["question"]
    facts = "\n".join(f"- {item}" for item in question["facts"])
    assumptions = "\n".join(f"- {item}" for item in question["assumptions"])
    return (
        f"QUESTION\n{question['question']}\n\nFIXED FACTS\n{facts}"
        f"\n\nASSUMPTIONS\n{assumptions}"
        f"\n\nDECISION REQUESTED\n{question['decision_requested']}"
    )


def initial_messages(frozen: Mapping[str, Any], arm: str) -> list[dict[str, str]]:
    system = runner.read_record(frozen["prompts"]["core"]).rstrip()
    system += "\n\n" + runner.read_record(frozen["prompts"]["loop"]).rstrip()
    if arm == "counterargument":
        system += "\n\n" + runner.read_record(frozen["prompts"]["counterargument"]).rstrip()
    draft = runner.read_record(frozen["draft"]).rstrip()
    branch_map = runner.read_record(frozen["jit_map"]).rstrip()
    packet = runner.read_record(frozen["candidate_packet"]).rstrip()
    user = f"""Begin iteration 1. You have at least {frozen['minimum_iterations']} and at most {frozen['maximum_iterations']} total iterations. Build the plan and do the single most useful next piece of work. Do not finish before the minimum iteration.

{question_block(frozen)}

FIXED SOURCE-FREE DRAFT TO AUDIT
{draft}

STORED JIT MAP — INTERMEDIATE WORK, NOT LEGAL AUTHORITY
{branch_map}

SUPPLIED OFFICIAL AUTHORITY
{packet}"""
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


runner.question_block = question_block
runner.initial_messages = initial_messages


if __name__ == "__main__":
    runner.main()
