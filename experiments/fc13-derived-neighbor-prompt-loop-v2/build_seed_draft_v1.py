#!/usr/bin/env python3
"""Build the corrected FC-13 source-free seed draft with the frozen candidate."""

from __future__ import annotations

import importlib.util
import hashlib
import json
from pathlib import Path
import sys

from altbench.providers import load_playmaker_provider_env


ROOT = Path(__file__).resolve().parents[2]
TARGET = Path(__file__).resolve().parent
RUNNER_PATH = ROOT / "experiments/derived-neighbor-prompt-loop-runner-v1.py"


def load_runner():
    spec = importlib.util.spec_from_file_location("fc13_v2_runner", RUNNER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {RUNNER_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def main() -> None:
    runner = load_runner()
    loop = runner.Loop(TARGET)
    frozen = {
        "candidate": runner.CANDIDATE,
        "questions": {loop.seed_id: loop.seed_question()},
        "prompts": loop.prompts(),
        "input_limit_characters": 1_048_576,
    }
    freeze_path = TARGET / "seed-draft-freeze-v1.json"
    if freeze_path.exists():
        raise RuntimeError("seed draft is already frozen")
    frozen_paths = [
        TARGET / "input/seed-config-v1.json",
        Path(__file__),
        *(ROOT / frozen["prompts"][name]["path"] for name in ("core", "draft", "answer_schema")),
    ]
    freeze_path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "status": "frozen",
                "candidate": runner.CANDIDATE,
                "question_id": loop.seed_id,
                "expected_calls": 1,
                "frozen_artifacts": {
                    str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                    for path in frozen_paths
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    runner.base.HERE = TARGET / "seed-draft-build"
    load_playmaker_provider_env()
    result = runner.base.run_draft(frozen, loop.seed_id)
    if result.get("status") != "answered":
        raise RuntimeError("corrected seed draft did not complete")


if __name__ == "__main__":
    main()
