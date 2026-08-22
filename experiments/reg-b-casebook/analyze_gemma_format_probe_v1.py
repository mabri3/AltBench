"""Validate and summarize the frozen Gemma 4 31B format probe."""

from __future__ import annotations

import run_gemma_format_probe_v1 as runner
import analyze_qwen_format_probe_v2 as base


base.BLOCK_ORDER = runner.BLOCK_ORDER
base.EXPECTED_JUDGE_HASHES = runner.EXPECTED_JUDGE_HASHES
base.EXPECTED_LOCAL_HASHES = runner.EXPECTED_LOCAL_HASHES
base.EXPECTED_PROMPT_HASHES = runner.EXPECTED_PROMPT_HASHES
base.LOCAL_FILES = runner.LOCAL_FILES
base.MANIFEST = runner.MANIFEST
base.QWEN_MODEL = runner.GEMMA_MODEL
base.QUESTIONS = runner.QUESTIONS
base.TEMP_HARNESS = runner.TEMP_HARNESS
base.TREATMENT_FILES = runner.TREATMENT_FILES
base.cells = runner.cells
base.manifest_state = runner.manifest_state
base.sha256_text = runner.sha256_text
base.verify_local_freeze = runner.verify_local_freeze
base.CELL_PREFIX = runner.CELL_PREFIX
base.REPORT_TITLE = "Gemma 4 31B Structure and Format Probe Results"
base.RESULT_VERSION = "gemma-format-probe-results-v1"
base.MODEL_LABEL = "Gemma"
base.ANALYSIS_PATH = (
    base.ROOT / "experiments/reg-b-casebook/gemma-format-probe-analysis-v1.json"
)
base.RESULT_PATH = (
    base.ROOT / "experiments/reg-b-casebook/gemma-format-probe-results-v1.md"
)


if __name__ == "__main__":
    base.main()
