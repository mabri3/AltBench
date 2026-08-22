"""Run the frozen 18-cell Gemma 4 31B structure and format probe."""

from __future__ import annotations

import run_qwen_format_probe_v2 as base


GEMMA_MODEL = {
    "provider": "neuralwatt",
    "model": "gemma-4-31b",
    "effort": "default",
}

base.QWEN_MODEL = dict(GEMMA_MODEL)
base.EXPECTED_MODEL = dict(GEMMA_MODEL)
base.MODEL_ID = "gemma-4-31b"
base.CELL_PREFIX = "gemma-v1"
base.LANE = "gemma"
base.CHECK_LABEL = "Gemma 4 31B format-probe v1"
base.MANIFEST = base.OUT_DIR / "gemma-format-probe-manifest-v1.jsonl"
base.LOG = base.OUT_DIR / "gemma-format-probe-v1.log"

BLOCK_ORDER = base.BLOCK_ORDER
EXPECTED_JUDGE_HASHES = base.EXPECTED_JUDGE_HASHES
EXPECTED_LOCAL_HASHES = base.EXPECTED_LOCAL_HASHES
EXPECTED_PROMPT_HASHES = base.EXPECTED_PROMPT_HASHES
LOCAL_FILES = base.LOCAL_FILES
MANIFEST = base.MANIFEST
MODEL = GEMMA_MODEL
QUESTIONS = base.QUESTIONS
TEMP_HARNESS = base.TEMP_HARNESS
TREATMENT_FILES = base.TREATMENT_FILES
CELL_PREFIX = base.CELL_PREFIX

cells = base.cells
manifest_state = base.manifest_state
sha256_text = base.sha256_text
verify_local_freeze = base.verify_local_freeze


if __name__ == "__main__":
    base.main()
