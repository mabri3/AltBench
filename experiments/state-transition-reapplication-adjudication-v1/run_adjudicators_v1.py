#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import json
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PRIOR = ROOT / "experiments/cross-model-claim-adjudication-v1"

spec = importlib.util.spec_from_file_location("prior_v2", PRIOR / "run_adjudicators_v2.py")
prior_v2 = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(prior_v2)
runner = prior_v2.v1


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def load_treatment() -> dict:
    manifest = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if manifest.get("status") != "frozen":
        raise RuntimeError("treatment is not frozen")
    for path, expected in manifest["frozen_artifacts"].items():
        if digest(ROOT / path) != expected:
            raise RuntimeError(f"frozen artifact changed: {path}")

    prior_path = ROOT / manifest["prior_freeze"]["path"]
    if digest(prior_path) != manifest["prior_freeze"]["sha256"]:
        raise RuntimeError("prior freeze changed")
    frozen = json.loads(prior_path.read_text())
    if frozen.get("status") != "frozen" or frozen.get("version") != "v2":
        raise RuntimeError("prior Version 2 freeze is unavailable")
    for path, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / path) != expected:
            raise RuntimeError(f"prior frozen artifact changed: {path}")
    frozen["prompts"]["adjudicator"] = manifest["treatment_prompt"]
    frozen["experiment_id"] = manifest["experiment_id"]
    return frozen


runner.HERE = HERE
runner.MANIFEST = HERE / "adjudication-manifest-v1.jsonl"
runner.load = load_treatment
runner.call = prior_v2.custom_call


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["preflight", "run"])
    args = parser.parse_args()
    if args.phase == "preflight":
        runner.prior.old.prior.prior.load_playmaker_provider_env()
        frozen = load_treatment()
        assert frozen["adjudicators"]["deepseek"] == {
            "provider": "deepseek", "model": "deepseek-v4-flash", "effort": "max"
        }
        assert frozen["adjudicators"]["kimi"] == {
            "provider": "neuralwatt", "model": "kimi-k3", "effort": "default"
        }
        assert len(frozen["cells"]) == 4
        print("PREFLIGHT_OK 4 cells; 2 adjudicators; 8 calls; treatment prompt only; 0 new Sol calls")
        return
    runner.main()


if __name__ == "__main__":
    main()
