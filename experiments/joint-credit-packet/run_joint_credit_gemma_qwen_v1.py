"""Run the frozen Joint Credit v1 experiment for Gemma or Qwen."""

from __future__ import annotations

import argparse
import hashlib
import json
import random
from copy import deepcopy
from pathlib import Path
from typing import Any

import run_joint_credit_v1 as base


EXTENSION_PATH = base.PACKET_DIR / "gemma-qwen-extension-v1.json"
EXTENSION_PREFIX = "joint-credit-full-gemma-qwen-v1"
EXTENSION_ARTIFACT_ROOT = base.PACKET_DIR / EXTENSION_PREFIX
BASE_LOAD_FROZEN = base.load_frozen
BASE_PREFIX = base.PREFIX
LANES = ("gemma", "qwen")


def sha256_path(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def blind_mapping(seed: str, key: str, numerator: str, denominator: str) -> dict[str, str]:
    conditions = [numerator, denominator]
    random.Random(f"{seed}:{key}").shuffle(conditions)
    return {"candidate_a": conditions[0], "candidate_b": conditions[1]}


def load_extension() -> dict[str, Any]:
    current_prefix = base.PREFIX
    base.PREFIX = BASE_PREFIX
    try:
        frozen = deepcopy(BASE_LOAD_FROZEN())
    finally:
        base.PREFIX = current_prefix
    extension = json.loads(EXTENSION_PATH.read_text(encoding="utf-8"))
    if extension.get("version") != EXTENSION_PREFIX:
        raise RuntimeError("Unexpected extension version")
    if sha256_path(base.MANIFEST_PATH) != extension["base_freeze_manifest_sha256"]:
        raise RuntimeError("Base freeze manifest changed")
    frozen["models"] = extension["models"]
    seed = str(extension["judge_mapping_seed"])
    pairs = {}
    for lane in LANES:
        for block in frozen["schedule"]["candidate_blocks"]:
            matter_id = block["matter_id"]
            repetition = int(block["repetition"])
            for contrast, numerator, denominator in base.CONTRASTS:
                key = f"{lane}:{matter_id}:r{repetition}:{contrast}"
                pairs[key] = blind_mapping(seed, key, numerator, denominator)
    if len(pairs) != 80:
        raise RuntimeError("Extension judge schedule has the wrong size")
    frozen["schedule"]["judge_pairs"] = pairs
    return frozen


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=LANES)
    parser.add_argument("--phase", choices=("candidate", "judge"), default="candidate")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    base.PREFIX = EXTENSION_PREFIX
    base.ARTIFACT_ROOT = EXTENSION_ARTIFACT_ROOT
    base.load_frozen = load_extension
    frozen = load_extension()
    if args.check_only:
        base.check_only(args.lane, frozen)
    elif args.phase == "candidate":
        base.run_candidates(args.lane, frozen)
    else:
        base.run_judges(args.lane, frozen)


if __name__ == "__main__":
    main()
