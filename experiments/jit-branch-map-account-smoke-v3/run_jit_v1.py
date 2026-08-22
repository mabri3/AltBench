"""Run only the new JIT map and unchanged revision for version 3."""
from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path
import subprocess

from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V2_RUNNER = ROOT / "experiments/jit-branch-map-account-smoke-v2/run_comparison_v1.py"
spec = importlib.util.spec_from_file_location("jit_v2_runner", V2_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load version 2 JIT runner")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
base.HERE = HERE


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "run", "recover-map", "recover-revision"), default="run")
    args = parser.parse_args()
    if args.phase == "check":
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True)
        return
    frozen = base.load_frozen()
    load_playmaker_provider_env()
    map_record = base.run_map(frozen, recovery=args.phase == "recover-map")
    if args.phase == "recover-map":
        return
    base.run_revision(frozen, map_record, recovery=args.phase == "recover-revision")


if __name__ == "__main__":
    main()
