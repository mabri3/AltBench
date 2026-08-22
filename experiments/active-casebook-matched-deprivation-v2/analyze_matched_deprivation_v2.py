"""Run the frozen analyzer over version 2 artifact names."""

from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1_PATH = ROOT / "experiments" / "active-casebook-matched-deprivation-v1" / "analyze_matched_deprivation_v1.py"

spec = importlib.util.spec_from_file_location("matched_deprivation_v1_analysis", V1_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load matched-deprivation v1 analyzer")
ANALYZER = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ANALYZER)

ANALYZER.EXPERIMENT_DIR = HERE
ANALYZER.FREEZE_PATH = HERE / "freeze-manifest-v2.json"
ANALYZER.ANALYSIS_PATH = HERE / "analysis-v2.json"
ANALYZER.RESULTS_PATH = HERE / "results-v2.md"
ANALYZER.PREFIX = "active-casebook-matched-deprivation-v2"

# The v1 analyzer has literal v1 manifest suffixes. Provide immutable aliases
# only after the run is complete; the runner itself writes v2 manifest names.
for lane in ANALYZER.LANES:
    candidate = HERE / f"candidate-manifest-{lane}-v2.jsonl"
    judge = HERE / f"judge-manifest-{lane}-v2.jsonl"
    if candidate.exists():
        (HERE / f"candidate-manifest-{lane}-v1.jsonl").write_bytes(candidate.read_bytes())
    if judge.exists():
        (HERE / f"judge-manifest-{lane}-v1.jsonl").write_bytes(judge.read_bytes())


if __name__ == "__main__":
    ANALYZER.main()
