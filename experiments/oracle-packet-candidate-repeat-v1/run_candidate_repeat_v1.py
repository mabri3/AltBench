"""Run two fresh candidate repetitions with one blind Sol Medium judge."""

from __future__ import annotations

import argparse
import copy
import importlib.util
from pathlib import Path

from altbench.providers import load_playmaker_provider_env


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE = REPO / "experiments/oracle-vrp-stability-replication-v1/run_vrp_stability_v1.py"
REPETITIONS = (2, 3)
LANES = ("luna", "gemini")
QUESTIONS = ("RB-21", "RB-22", "RB-23", "RB-24", "RB-25")

spec = importlib.util.spec_from_file_location("candidate_repeat_source", SOURCE)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load source runner")
source = importlib.util.module_from_spec(spec)
spec.loader.exec_module(source)
core = source.base
core.HERE = HERE
core.FREEZE = HERE / "freeze-manifest-v1.json"
core.QUESTIONS = QUESTIONS

judge_schema = source.judge_schema
LABELS = source.LABELS


def repetition_view(frozen: dict, repetition: int) -> dict:
    view = copy.deepcopy(frozen)
    view["schedule"] = {
        f"{lane}:{question}": frozen["schedule"][f"r{repetition}:{lane}:{question}"]
        for lane in LANES
        for question in QUESTIONS
    }
    return view


def configure_paths(repetition: int) -> None:
    core.RUN_ROOT = HERE / "run-v1" / f"r{repetition}"
    core.manifest = lambda lane: HERE / f"candidate-manifest-r{repetition}-{lane}-v1.jsonl"
    core.judge_manifest = lambda lane: HERE / f"judge-manifest-r{repetition}-{lane}-v1.jsonl"


def preflight(frozen: dict, lane: str, repetition: int) -> None:
    view = repetition_view(frozen, repetition)
    source.preflight(view, lane)
    print({
        "status": "PASS",
        "repetition": repetition,
        "lane": lane,
        "candidate_calls": 65,
        "judge_calls": 5,
    })


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lane", choices=LANES, required=True)
    parser.add_argument("--repetition", type=int, choices=REPETITIONS, required=True)
    parser.add_argument(
        "--phase",
        choices=("check", "candidates", "judge", "all", "recover-candidates", "recover-judge"),
        default="all",
    )
    args = parser.parse_args()
    frozen = core.load_frozen()
    configure_paths(args.repetition)
    view = repetition_view(frozen, args.repetition)
    if args.phase == "check":
        preflight(frozen, args.lane, args.repetition)
        return
    load_playmaker_provider_env()
    if args.phase in ("candidates", "all"):
        core.run_candidates(view, args.lane)
    if args.phase in ("judge", "all"):
        core.run_judges(view, args.lane)
    if args.phase == "recover-candidates":
        core.run_candidates(view, args.lane, recovery=True)
    if args.phase == "recover-judge":
        core.run_judges(view, args.lane, recovery=True)


if __name__ == "__main__":
    main()
