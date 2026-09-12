#!/usr/bin/env python3
"""Freeze and run FCRA question-level prompt candidate 003."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import sys
import time
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
V3 = HERE.parent / "v3"
SUPPORT_PATH = HERE / "run-reassessment-v1.py"
BASE_FREEZE = V3 / "iterations/001/freeze-manifest-v1.json"
PROMPT = HERE / "prompts/jit-branch-map-revision-fcra-v3.md"
CANDIDATE_DIR = HERE / "candidate-003"
ADAPTIVE = ("FCRA-AN-01", "FCRAAN01-N1", "FCRAAN01-N2", "FCRAAN01-N3")


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


support = load_module("fcra_question_level_support_candidate_003", SUPPORT_PATH)


def candidate_frozen() -> dict[str, Any]:
    value = support.read_json(BASE_FREEZE)
    value["prompts"]["revision"] = support.runner.record(PROMPT)
    return value


def freeze() -> None:
    base = candidate_frozen()
    paths = [
        BASE_FREEZE,
        PROMPT,
        HERE / "freeze-manifest-v1.json",
        CANDIDATE_DIR / "README.md",
        Path(__file__),
    ]
    support.write_json(CANDIDATE_DIR / "freeze-manifest-v1.json", {
        "schema_version": 1,
        "status": "frozen",
        "candidate_number": 3,
        "parent_prompt_hashes": {
            "map": base["prompts"]["map"]["sha256"],
            "revision": support.digest(HERE / "prompts/jit-branch-map-revision-fcra-v2.md"),
        },
        "prompt_hashes": {name: base["prompts"][name]["sha256"] for name in ("map", "revision")},
        "comparison_identity_sha256": support.value_digest(support.identity(base)),
        "stored_runs": 0,
        "fresh_runs_required": 3,
        "fresh_red": "stop candidate immediately",
        "expected_calls_per_fresh_run": {"map": 4, "revision": 4, "judge": 4, "total": 12},
        "frozen_artifacts": {str(path.relative_to(ROOT)): support.digest(path) for path in paths},
    })


def run(number: int) -> None:
    candidate = support.read_json(CANDIDATE_DIR / "freeze-manifest-v1.json")
    for relative, expected in candidate["frozen_artifacts"].items():
        if support.digest(ROOT / relative) != expected:
            raise RuntimeError(f"candidate freeze changed: {relative}")
    frozen = candidate_frozen()
    if support.value_digest(support.identity(frozen)) != candidate["comparison_identity_sha256"]:
        raise RuntimeError("candidate identity changed")
    target = CANDIDATE_DIR / "fresh-runs" / f"{number:03d}"
    if target.exists():
        raise RuntimeError("fresh run path already exists")
    target.mkdir(parents=True)
    frozen.update({
        "experiment_id": "fcra-an-01-question-level-reassessment-v4-candidate-003",
        "iteration": f"fresh-{number:03d}",
        "parent_iteration": None,
        "stop_rule": support.read_json(HERE / "freeze-manifest-v1.json")["stop_rule"],
        "reassessment_identity_sha256": candidate["comparison_identity_sha256"],
    })
    support.write_json(target / "freeze-manifest-v1.json", frozen)
    loop = support.runner.Loop(V3)
    began = time.monotonic()
    loop.run_set(frozen, target, ADAPTIVE)
    wall_latency_ms = (time.monotonic() - began) * 1000
    result = support.classified(loop.analysis(target, ADAPTIVE))
    result.update({
        "schema_version": 1,
        "candidate_number": 3,
        "run": number,
        "source": "fresh_after_question_level_authorization",
        "prompt_hashes": candidate["prompt_hashes"],
        "comparison_identity_sha256": candidate["comparison_identity_sha256"],
        "resources": support.resources(target, wall_latency_ms),
    })
    support.write_json(target / "analysis-v1.json", result)
    print(json.dumps(result, indent=2, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("freeze", "run"))
    parser.add_argument("--run", type=int)
    args = parser.parse_args()
    if args.command == "freeze":
        freeze()
    else:
        if args.run is None or not 1 <= args.run <= 100:
            raise RuntimeError("run command requires --run from 1 through 100")
        run(args.run)


if __name__ == "__main__":
    main()
