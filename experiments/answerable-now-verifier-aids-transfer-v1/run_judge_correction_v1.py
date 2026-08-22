"""Rerun only the blind judgments with the frozen checklist scope made explicit."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path
from typing import Any, Mapping


HERE = Path(__file__).resolve().parent
RUNNER = HERE / "run_answerable_now_v1.py"
SCOPE_RULE = """EVALUATOR SCOPE CORRECTION
The eight required items are the complete scored issue universe for this matter. Some candidates received a narrower authority subset than the clean evaluation packet shown below. Do not infer or reward an authority dose. Do not penalize an answer for omitting a rule, or for accurately saying that a rule was not supplied, unless that rule is necessary to one of the eight required items. In RB-01, RB-02, RB-03, and RB-05, a 25-month retention rule is not a required item. Ignore its inclusion, omission, or candidate-packet availability when scoring all five dimensions and when ranking. In RB-04, retention is required by item 8 and must be scored normally. Score source support only for claims needed to answer the eight items. Do not use the larger evaluation packet to assume that every candidate received every displayed provision.

"""


def load_runner() -> Any:
    spec = importlib.util.spec_from_file_location("answerable_now_runner_v1", RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load frozen runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=("luna", "gemini"), required=True)
    parser.add_argument("--recovery", action="store_true")
    args = parser.parse_args()

    runner = load_runner()
    original_prompt = runner.judge_prompt

    def corrected_prompt(
        frozen: Mapping[str, Any],
        question: str,
        mapping: Mapping[str, str],
        answers: Mapping[str, str],
    ) -> str:
        return SCOPE_RULE + original_prompt(frozen, question, mapping, answers)

    runner.judge_prompt = corrected_prompt
    runner.RUN_ROOT = HERE / "run-v1-judge-correction"
    frozen = runner.load_frozen()
    runner.run_judges(frozen, args.lane, recovery=args.recovery)


if __name__ == "__main__":
    main()

