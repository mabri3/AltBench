"""Use the frozen single-answer Sol scorer for the new version 4 final."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
V4 = Path(__file__).resolve().parent
BASE_PATH = ROOT / "experiments/jit-branch-map-account-smoke-v3/sol-score-v1/score_jit_v1.py"
spec = importlib.util.spec_from_file_location("jit_v3_scorer", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load frozen JIT scorer")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
base.ROOT = ROOT
base.V3 = V4
base.HERE = V4 / "sol-score-v1"
base.ANSWER = V4 / "run-v1/luna/W1C-ACCOUNT/exact/jit/revision/attempt-1/answer.md"
if base.ANSWER.exists():
    base.ANSWER_SHA = base.digest(base.ANSWER)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prepare":
        base.HERE.mkdir(parents=True, exist_ok=False)
    base.main()
