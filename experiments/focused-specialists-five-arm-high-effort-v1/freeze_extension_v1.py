"""Freeze the higher-deliberation five-arm extension before model calls."""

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
OUT = HERE / "freeze-manifest-v1.json"
PREFIX = "focused-specialists-five-arm-high-effort-v1"
LANES = ("luna", "gemini", "deepseek")
CONDITIONS = ("S0", "S1", "S2", "P", "C")
MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "xhigh"},
    "gemini": {
        "provider": "antigravity",
        "model": "gemini-3.6-flash-high",
        "effort": "high",
    },
    "deepseek": {
        "provider": "opencode-go",
        "model": "deepseek-v4-flash",
        "effort": "max",
    },
}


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
        raise RuntimeError("Higher-deliberation extension is already frozen")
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
    artifacts = [HERE / name for name in artifact_names] + [PARENT_FREEZE]
    prior_answers: dict[str, dict[str, Any]] = {}
    for lane in LANES:
        candidate_manifest = PARENT_DIR / f"candidate-manifest-{lane}-v1.jsonl"
        artifacts.append(candidate_manifest)
        state = manifest_state(candidate_manifest)
        for matter in parent["matters"]:
            for condition in CONDITIONS:
                key = f"focused-specialists-five-arm-v1:{lane}:{matter}:r2:{condition}"
                record = state.get(key)
                if not record or record.get("status") != "answered":
                    raise RuntimeError(f"Prior answer is unavailable: {key}")
                path = ROOT / record["artifact_dir"] / "answer.md"
                actual = digest(path)
                if actual != record.get("answer_sha256"):
                    raise RuntimeError(f"Prior answer hash mismatch: {key}")
                prior_answers[f"{lane}:{matter}:r2:{condition}"] = {
                    "parent_cell_key": key,
                    "artifact_path": str(path.relative_to(ROOT)),
                    "sha256": actual,
                    "answer_words": len(path.read_text(encoding="utf-8").split()),
                }

    missing = [str(path) for path in artifacts if not path.is_file()]
    if missing:
        raise RuntimeError(f"Missing freeze artifact: {missing}")

    schedule = json.loads(json.dumps(parent["schedule"]))
    effort_pairs: dict[str, dict[str, str]] = {}
    for lane_index, lane in enumerate(LANES):
        for condition_index, condition in enumerate(CONDITIONS):
            for block_index, block in enumerate(schedule["blocks"]):
                matter = block["matter_id"]
                new_first = (lane_index + condition_index + block_index) % 2 == 0
                effort_pairs[f"{lane}:{matter}:r2:{condition}"] = (
                    {"candidate_a": "new", "candidate_b": "prior"}
                    if new_first
                    else {"candidate_a": "prior", "candidate_b": "new"}
                )
    schedule["effort_pairs"] = effort_pairs

    manifest = {
        **parent,
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_version": parent["version"],
        "parent_freeze": str(PARENT_FREEZE.relative_to(ROOT)),
        "parent_freeze_sha256": digest(PARENT_FREEZE),
        "models": MODELS,
        "prior_models": parent["models"],
        "drafts": parent["drafts"],
        "prior_answers": prior_answers,
        "schedule": schedule,
        "expected_specialist_calls": 48,
        "expected_final_calls": 60,
        "expected_judge_calls": 72,
        "expected_effort_judge_calls": 60,
        "artifacts": {str(path.relative_to(ROOT)): digest(path) for path in artifacts},
    }
    OUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "manifest": str(OUT.relative_to(ROOT)),
        "prior_answers": len(prior_answers),
        "calls": 240,
    }, indent=2))


if __name__ == "__main__":
    main()
