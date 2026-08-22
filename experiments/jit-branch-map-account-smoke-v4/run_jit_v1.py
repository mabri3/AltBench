"""Run the JIT map and repaired map-aware revision."""
from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path
import subprocess
from typing import Any, Mapping

from altbench.providers import load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE_PATH = ROOT / "experiments/jit-branch-map-account-smoke-v2/run_comparison_v1.py"
spec = importlib.util.spec_from_file_location("jit_v2_base", BASE_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load JIT runner")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
base.HERE = HERE


def revision_messages(frozen: Mapping[str, Any], draft: str, branch_map: str) -> list[dict[str, str]]:
    user = f"""{base.read_record(frozen['prompts']['revision']).rstrip()}

{base.question_block(frozen)}

EXACT SHARED SOURCE-FREE DRAFT
{draft}

EXACT JIT BRANCH MAP
{branch_map}

CANDIDATE PACKET
{base.read_record(frozen['packet']).rstrip()}

Return the complete final answer in `answer`."""
    return [
        {"role": "system", "content": base.read_record(frozen["prompts"]["core"]).rstrip()},
        {"role": "user", "content": user},
    ]


base.revision_messages = revision_messages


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
