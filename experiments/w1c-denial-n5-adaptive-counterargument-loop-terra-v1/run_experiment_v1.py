#!/usr/bin/env python3
"""Run frozen N5 inputs with the exact completed N4 ReAct mechanics."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TEMPLATE = ROOT / "experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-terra-v1/run_experiment_v1.py"

spec = spec_from_file_location("n4_react_mechanics", TEMPLATE)
if spec is None or spec.loader is None:
    raise RuntimeError(f"cannot load mechanics template: {TEMPLATE}")
runner = module_from_spec(spec)
spec.loader.exec_module(runner)

runner.HERE = HERE
runner.ROOT = ROOT
runner.FREEZE = HERE / "freeze-manifest-v1.json"
runner.RUN_ROOT = HERE / "run-v1"
runner.MANIFEST = HERE / "candidate-manifest-v1.jsonl"
runner.JUDGE_MANIFEST = HERE / "judge-manifest-sol-four-way-v1.jsonl"

if __name__ == "__main__":
    runner.main()
