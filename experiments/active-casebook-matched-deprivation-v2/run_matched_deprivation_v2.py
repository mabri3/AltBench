"""Run a fresh full version of the matched-deprivation experiment."""

from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1_PATH = ROOT / "experiments" / "active-casebook-matched-deprivation-v1" / "run_matched_deprivation_v1.py"

spec = importlib.util.spec_from_file_location("matched_deprivation_v1_runner", V1_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load matched-deprivation v1 runner")
RUNNER = importlib.util.module_from_spec(spec)
spec.loader.exec_module(RUNNER)

RUNNER.EXPERIMENT_DIR = HERE
RUNNER.MANIFEST_PATH = HERE / "freeze-manifest-v2.json"
RUNNER.ARTIFACT_ROOT = HERE / "run-v2"
RUNNER.PREFIX = "active-casebook-matched-deprivation-v2"
RUNNER.candidate_manifest = lambda lane: HERE / f"candidate-manifest-{lane}-v2.jsonl"
RUNNER.judge_manifest = lambda lane: HERE / f"judge-manifest-{lane}-v2.jsonl"

# The v1 function resolves this prompt name through EXPERIMENT_DIR.
(HERE / "rules-summary-only-instructions-v1.md").write_text(
    (HERE / "rules-summary-only-instructions-v2.md").read_text(encoding="utf-8"),
    encoding="utf-8",
)


if __name__ == "__main__":
    RUNNER.main()
