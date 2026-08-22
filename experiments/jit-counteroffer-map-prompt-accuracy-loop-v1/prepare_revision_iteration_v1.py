"""Prepare an iteration with a frozen map prompt and a new revision prompt."""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


loop = load_module("jit_counteroffer_revision_prepare", HERE / "run_iteration_v1.py")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--iteration", type=int, required=True)
    parser.add_argument("--map-prompt", type=Path, required=True)
    parser.add_argument("--revision-prompt", type=Path, required=True)
    args = parser.parse_args()

    map_prompt = args.map_prompt.resolve()
    revision_prompt = args.revision_prompt.resolve()
    loop.prepare(args.iteration, map_prompt)
    target = loop.iteration_dir(args.iteration)
    frozen_path = target / "freeze-manifest-v1.json"
    frozen = json.loads(frozen_path.read_text())
    old_revision = frozen["prompts"]["revision"]["path"]
    frozen["prompts"]["revision"] = loop.record(revision_prompt)
    frozen["frozen_artifacts"].pop(old_revision)
    frozen["frozen_artifacts"][str(revision_prompt.relative_to(ROOT))] = loop.digest(revision_prompt)
    frozen["frozen_artifacts"][str(Path(__file__).resolve().relative_to(ROOT))] = loop.digest(Path(__file__).resolve())
    frozen_path.write_text(json.dumps(frozen, indent=2) + "\n")

    loop.check(args.iteration)
    new_text = revision_prompt.read_text()
    old_text = (ROOT / "prompts/jit-branch-map-revision-v16.md").read_text()
    added = "\n".join(line for line in new_text.splitlines() if line not in old_text.splitlines())
    forbidden = ("W1C", "counteroffer", "FCRA", "Regulation B", "Regulation V", "1681", "1022", "$15,000", "14.99")
    if not added.strip() or any(value.casefold() in added.casefold() for value in forbidden):
        raise RuntimeError("revision-prompt change is absent or question-specific")
    print(json.dumps({"status": "REVISION_PROMPT_PASS", "iteration": args.iteration, "revision_prompt": frozen["prompts"]["revision"], "generic_revision_change": True}, indent=2))


if __name__ == "__main__":
    main()
