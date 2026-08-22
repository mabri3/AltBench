"""Freeze the official-DeepSeek max five-arm extension."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT_DIR = ROOT / "experiments" / "focused-specialists-five-arm-v1"
PARENT_FREEZE = PARENT_DIR / "freeze-manifest-v1.json"
PARENT_CANDIDATES = PARENT_DIR / "candidate-manifest-deepseek-v1.jsonl"
OUT = HERE / "freeze-manifest-v1.json"
PREFIX = "focused-specialists-five-arm-deepseek-max-v1"
LANE = "deepseek"
CONDITIONS = ("S0", "S1", "S2", "P", "C")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest_state(path: Path) -> dict[str, dict[str, Any]]:
    state: dict[str, dict[str, Any]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            state[record["cell_key"]] = record
    return state


def main() -> None:
    if OUT.exists():
        raise RuntimeError("DeepSeek max extension is already frozen")
    parent = json.loads(PARENT_FREEZE.read_text(encoding="utf-8"))
    if parent.get("version") != "focused-specialists-five-arm-v1":
        raise RuntimeError("Unexpected parent experiment")

    artifact_names = (
        "README.md",
        "test-protocol-v1.md",
        "freeze_extension_v1.py",
        "run_extension_v1.py",
        "analyze_extension_v1.py",
    )
    artifacts = [HERE / name for name in artifact_names] + [
        PARENT_FREEZE,
        PARENT_CANDIDATES,
    ]
    missing = [str(path) for path in artifacts if not path.is_file()]
    if missing:
        raise RuntimeError(f"Missing freeze artifact: {missing}")

    state = manifest_state(PARENT_CANDIDATES)
    prior_answers: dict[str, dict[str, Any]] = {}
    for matter in parent["matters"]:
        for condition in CONDITIONS:
            key = f"focused-specialists-five-arm-v1:{LANE}:{matter}:r2:{condition}"
            record = state.get(key)
            if not record or record.get("status") != "answered":
                raise RuntimeError(f"Prior answer is unavailable: {key}")
            path = ROOT / record["artifact_dir"] / "answer.md"
            actual = digest(path)
            if actual != record.get("answer_sha256"):
                raise RuntimeError(f"Prior answer hash mismatch: {key}")
            prior_answers[f"{LANE}:{matter}:r2:{condition}"] = {
                "parent_cell_key": key,
                "artifact_path": str(path.relative_to(ROOT)),
                "sha256": actual,
                "answer_words": len(path.read_text(encoding="utf-8").split()),
            }

    schedule = {
        "blocks": parent["schedule"]["blocks"],
        "specialist_orders": {},
        "final_orders": {},
        "judge_pairs": {},
        "effort_pairs": {},
    }
    for block_index, block in enumerate(schedule["blocks"]):
        matter = block["matter_id"]
        cell = f"{LANE}:{matter}:r2"
        schedule["specialist_orders"][cell] = parent["schedule"]["specialist_orders"][cell]
        schedule["final_orders"][cell] = parent["schedule"]["final_orders"][cell]
        for contrast in parent["contrasts"]:
            key = f"{cell}:{contrast['id']}"
            schedule["judge_pairs"][key] = parent["schedule"]["judge_pairs"][key]
        for condition_index, condition in enumerate(CONDITIONS):
            new_first = (block_index + condition_index) % 2 == 0
            schedule["effort_pairs"][f"{cell}:{condition}"] = (
                {"candidate_a": "new", "candidate_b": "prior"}
                if new_first
                else {"candidate_a": "prior", "candidate_b": "new"}
            )

    manifest = {
        **parent,
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_version": parent["version"],
        "parent_freeze": str(PARENT_FREEZE.relative_to(ROOT)),
        "parent_freeze_sha256": digest(PARENT_FREEZE),
        "models": {
            LANE: {
                "provider": "deepseek",
                "model": "deepseek-v4-flash",
                "effort": "max",
            }
        },
        "prior_models": {LANE: parent["models"][LANE]},
        "drafts": {
            key: value for key, value in parent["drafts"].items()
            if key.startswith(f"{LANE}:")
        },
        "prior_answers": prior_answers,
        "schedule": schedule,
        "expected_specialist_calls": 16,
        "expected_final_calls": 20,
        "expected_judge_calls": 24,
        "expected_effort_judge_calls": 20,
        "artifacts": {str(path.relative_to(ROOT)): digest(path) for path in artifacts},
    }
    OUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "manifest": str(OUT.relative_to(ROOT)),
        "prior_answers": len(prior_answers),
        "calls": 80,
    }, indent=2))


if __name__ == "__main__":
    main()
