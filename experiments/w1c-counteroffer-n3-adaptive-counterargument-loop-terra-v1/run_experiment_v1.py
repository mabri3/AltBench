#!/usr/bin/env python3
"""Run N3 with the frozen N4 Terra ReAct mechanics."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "w1c-counteroffer-n4-adaptive-counterargument-loop-terra-v1" / "run_experiment_v1.py"
SPEC = spec_from_file_location("n4_terra_react_runner", TEMPLATE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load the frozen N4 Terra ReAct runner")
RUNNER = module_from_spec(SPEC)
SPEC.loader.exec_module(RUNNER)
RUNNER.HERE = HERE
RUNNER.FREEZE = HERE / "freeze-manifest-v1.json"
RUNNER.RUN_ROOT = HERE / "run-v1"
RUNNER.MANIFEST = HERE / "candidate-manifest-v1.jsonl"
RUNNER.JUDGE_MANIFEST = HERE / "judge-manifest-sol-four-way-v1.jsonl"

if __name__ == "__main__":
    RUNNER.main()
