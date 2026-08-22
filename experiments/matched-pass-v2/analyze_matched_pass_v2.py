"""Run the matched-pass analyzer over version 2."""

from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1_PATH = ROOT / "experiments" / "matched-pass-v1" / "analyze_matched_pass_v1.py"

spec = importlib.util.spec_from_file_location("matched_pass_v1_analysis", V1_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load matched-pass v1 analyzer")
ANALYZER = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ANALYZER)

ANALYZER.HERE = HERE
ANALYZER.FREEZE = HERE / "freeze-manifest-v2.json"
ANALYZER.OUT = HERE / "analysis-v2.json"
ANALYZER.REPORT = HERE / "results-v2.md"
ANALYZER.PREFIX = "matched-pass-v2"


if __name__ == "__main__":
    ANALYZER.main()
