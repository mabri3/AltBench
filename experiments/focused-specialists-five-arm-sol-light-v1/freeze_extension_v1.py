"""Freeze the Sol Light extension before any model call."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT_DIR = ROOT / "experiments" / "focused-specialists-five-arm-v1"
PARENT_FREEZE = PARENT_DIR / "freeze-manifest-v1.json"
OUT = HERE / "design-freeze-v1.json"
PREFIX = "focused-specialists-five-arm-sol-light-v1"
LANE = "sol_light"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Sol Light extension is already frozen")
    parent = json.loads(PARENT_FREEZE.read_text(encoding="utf-8"))
    if parent.get("version") != "focused-specialists-five-arm-v1":
        raise RuntimeError("Unexpected parent experiment")

    schedule = {
        "blocks": parent["schedule"]["blocks"],
        "specialist_orders": {},
        "final_orders": {},
        "judge_pairs": {},
    }
    for block in schedule["blocks"]:
        matter = block["matter_id"]
        old = f"luna:{matter}:r2"
        new = f"{LANE}:{matter}:r2"
        schedule["specialist_orders"][new] = parent["schedule"]["specialist_orders"][old]
        schedule["final_orders"][new] = parent["schedule"]["final_orders"][old]
        for contrast in parent["contrasts"]:
            schedule["judge_pairs"][f"{new}:{contrast['id']}"] = (
                parent["schedule"]["judge_pairs"][f"{old}:{contrast['id']}"]
            )

    artifact_names = (
        "README.md",
        "test-protocol-v1.md",
        "freeze_extension_v1.py",
        "run_extension_v1.py",
        "freeze_drafts_v1.py",
        "analyze_extension_v1.py",
    )
    artifacts = [HERE / name for name in artifact_names] + [PARENT_FREEZE]
    missing = [str(path) for path in artifacts if not path.is_file()]
    if missing:
        raise RuntimeError(f"Missing freeze artifact: {missing}")

    manifest = {
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_version": parent["version"],
        "parent_freeze": str(PARENT_FREEZE.relative_to(ROOT)),
        "parent_freeze_sha256": digest(PARENT_FREEZE),
        "models": {
            LANE: {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "low"}
        },
        "judge": parent["judge"],
        "sources": parent["sources"],
        "internal_aids": parent["internal_aids"],
        "matters": parent["matters"],
        "conditions": parent["conditions"],
        "condition_aliases": parent["condition_aliases"],
        "specialists": parent["specialists"],
        "contrasts": parent["contrasts"],
        "memo_word_limit": parent["memo_word_limit"],
        "final_word_limit": parent["final_word_limit"],
        "degeneration_rule": parent["degeneration_rule"],
        "schedule": schedule,
        "expected_baseline_calls": 4,
        "expected_specialist_calls": 16,
        "expected_final_calls": 20,
        "expected_judge_calls": 24,
        "artifacts": {str(path.relative_to(ROOT)): digest(path) for path in artifacts},
    }
    OUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"manifest": str(OUT.relative_to(ROOT)), "calls": 68}, indent=2))


if __name__ == "__main__":
    main()
