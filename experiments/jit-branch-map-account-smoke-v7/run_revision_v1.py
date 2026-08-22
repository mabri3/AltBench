"""Run revision v3 against the exact frozen version 6 map."""
from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path
import subprocess

from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_PATH = ROOT / "experiments/jit-branch-map-account-smoke-v6/run_jit_v1.py"
spec = importlib.util.spec_from_file_location("jit_v6_runner", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load version 6 runner")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
base.HERE = HERE
base.base.HERE = HERE


def map_record(frozen):
    return {
        "artifact_dir": frozen["stored"]["map_artifact_dir"],
        "status": "compiled",
        "map_valid": True,
        "validation_errors": [],
        "reference_warnings": [],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "run"), default="run")
    args = parser.parse_args()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True)
        return
    frozen = base.base.load_frozen()
    load_playmaker_provider_env()
    base.run_revision(frozen, map_record(frozen))


if __name__ == "__main__":
    main()

