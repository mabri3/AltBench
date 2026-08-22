"""Run the frozen H6 source-grounded audit for Gemma or Qwen."""

from __future__ import annotations

from altbench.contracts import ModelChoice
import run_hidden_work_record_v1 as shared
import run_source_grounded_audit_h6_v1 as base


MODELS = {
    "gemma": ModelChoice("neuralwatt", "gemma-4-31b", "default"),
    "qwen": ModelChoice("neuralwatt", "qwen3.6-35b", "default"),
}

# The version 1 runner imports the shared model map by reference. Mutating that
# object keeps its live-catalog preflight and candidate calls on the same map.
shared.MODELS.clear()
shared.MODELS.update(MODELS)
base.MODELS = shared.MODELS
base.PREFIX = "source-grounded-audit-h6-gemma-qwen-v1"
base.ARTIFACT_ROOT = base.OUT_DIR / "source-grounded-audit-h6-gemma-qwen-v1"


if __name__ == "__main__":
    base.main()
