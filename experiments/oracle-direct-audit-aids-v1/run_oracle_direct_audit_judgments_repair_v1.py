"""Retry the frozen judgments without the unsupported uniqueItems keyword."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER = HERE / "run_oracle_direct_audit_aids_v1.py"


def load_runner():
    spec = importlib.util.spec_from_file_location("direct_audit_frozen_runner", RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load frozen runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=("luna", "gemini", "deepseek"), required=True)
    args = parser.parse_args()
    runner = load_runner()
    original_schema = runner.judge_schema

    def compatible_schema(check_count: int):
        schema = original_schema(check_count)
        del schema["properties"]["ranking"]["uniqueItems"]
        return schema

    original_normalize = runner.normalize

    def unique_normalize(value, mapping):
        if len(set(value["ranking"])) != 5:
            raise RuntimeError("Judge ranking does not contain five unique labels")
        return original_normalize(value, mapping)

    runner.judge_schema = compatible_schema
    runner.normalize = unique_normalize
    runner.load_playmaker_provider_env()
    frozen = runner.load_frozen()
    base = runner.load_base()
    runner.run_judgments(base, frozen, args.lane)


if __name__ == "__main__":
    main()
