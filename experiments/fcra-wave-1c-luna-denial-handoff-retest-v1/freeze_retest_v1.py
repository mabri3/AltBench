"""Freeze the Luna denial handoff retest."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
CURRENT = ROOT / "experiments/fcra-wave-1c-original-single-law-transfer-v1"
REPAIRED = ROOT / "experiments/fcra-wave-1c-path-preservation-v1"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(ROOT.resolve()))


def record(path: Path) -> dict[str, Any]:
    return {"path": rel(path), "sha256": digest(path), "words": len(path.read_text(encoding="utf-8").split())}


def main() -> None:
    config = json.loads((HERE / "config-v1.json").read_text(encoding="utf-8"))
    current_freeze = json.loads((CURRENT / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    question = current_freeze["questions"]["W1C-DENIAL"]
    controls_all = json.loads((CURRENT / "evaluator-controls-v1.json").read_text(encoding="utf-8"))
    controls = {
        "required_items": controls_all["checklists"]["W1C-DENIAL"],
        "critical_guards": controls_all["critical_guards"]["W1C-DENIAL"],
    }
    packets = {
        name: record(CURRENT / "packets/W1C-DENIAL" / f"{name}.md")
        for name in ("regulation_b", "fcra", "interaction")
    }
    comparisons = {
        "current_82_2": record(CURRENT / "run-v1/luna/W1C-DENIAL/final/answer.md"),
        "repaired_93_5": record(REPAIRED / "run-v1/luna/W1C-DENIAL/revision/attempt-1/answer.md"),
    }
    judge_packet = record(ROOT / "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md")
    core = record(ROOT / "prompts/core-v2.md")
    local = [
        HERE / "README.md",
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "config-v1.json",
        HERE / "run_retest_v1.py",
    ]
    frozen_paths = [*local, *(ROOT / x["path"] for x in packets.values()), *(ROOT / x["path"] for x in comparisons.values()), ROOT / judge_packet["path"], ROOT / core["path"]]
    value = {
        "schema_version": 1,
        "experiment_id": "fcra-wave-1c-luna-denial-handoff-retest-v1",
        "status": "frozen",
        "frozen_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "authorization": "User said: retest it then.",
        "config": config,
        "question": question,
        "controls": controls,
        "packets": packets,
        "comparison_answers": comparisons,
        "judge_packet": judge_packet,
        "core_prompt": core,
        "expected_calls": {"candidate": 8, "final_answers": 1, "judge": 1},
        "frozen_artifacts": {rel(path): digest(path) for path in sorted(set(frozen_paths))},
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
