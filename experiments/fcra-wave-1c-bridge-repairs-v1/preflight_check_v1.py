"""Build or verify the no-call freeze for the bridge-repair replay."""
from __future__ import annotations

import importlib.util
import json
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OLD = ROOT / "experiments/fcra-wave-1c-ir-only-clean-replication-v1"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, Any]:
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "words": len(path.read_text(encoding="utf-8").split()),
    }


def build() -> dict[str, Any]:
    cfg = json.loads((HERE / "config-v1.json").read_text(encoding="utf-8"))
    reused: dict[str, Any] = {}
    for lane in ("luna", "gemini"):
        for rep in range(1, 4):
            base = OLD / "run-v1" / lane / f"W1C-DENIAL-R{rep}" / f"rep-{rep}" / "shared"
            for path_id in ("regulation_b", "fcra"):
                path = base / path_id / "verification" / "attempt-1" / "answer.md"
                reused[f"{lane}:r{rep}:{path_id}"] = record(path)
            control = OLD / "run-v1" / lane / f"rep-{rep}" / "control" / "final" / "answer.md"
            reused[f"{lane}:r{rep}:control"] = record(control)
    local = [
        "README.md", "origin-v1.md", "test-protocol-v1.md",
        "source-coverage-v1.md", "config-v1.json", "stage-instructions-v1.json",
        "interaction-material-bridge-v1.md", "run_bridge_repairs_v1.py",
        "preflight_check_v1.py",
    ]
    frozen_artifacts = {
        str((HERE / name).relative_to(ROOT)): digest(HERE / name) for name in local
    }
    frozen_artifacts[str((OLD / "freeze-manifest-v1.json").relative_to(ROOT))] = digest(
        OLD / "freeze-manifest-v1.json"
    )
    frozen_artifacts["prompts/core-v2.md"] = digest(ROOT / "prompts/core-v2.md")
    frozen_artifacts[
        "experiments/reg-b-casebook/answer-only-schema-v1.json"
    ] = digest(ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json")
    if "Status: **pass**" not in (HERE / "source-coverage-v1.md").read_text(encoding="utf-8"):
        raise RuntimeError("source-coverage gate failed")
    if cfg["expected_calls"]["candidate_logical"] != 48 or cfg["expected_calls"]["judge_logical"] != 4:
        raise RuntimeError("call-count gate failed")
    if len(reused) != 18:
        raise RuntimeError("reused-artifact gate failed")
    return {
        "schema_version": 1,
        "experiment_id": cfg["experiment_id"],
        "title": "Wave 1C bounded prompt and material bridge repairs",
        "created_on": "2026-08-21",
        "frozen_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "status": "frozen",
        "authorization": "User directed both repairs be run separately and approved reuse and same-call rescoring of the prior control.",
        "prior_experiment": "experiments/fcra-wave-1c-ir-only-clean-replication-v1",
        "prior_freeze_sha256": digest(OLD / "freeze-manifest-v1.json"),
        "models": cfg["models"],
        "judge": cfg["judge"],
        "arms": cfg["arms"],
        "expected_calls": cfg["expected_calls"],
        "blind_label_maps": cfg["blind_label_maps"],
        "reused_artifacts": reused,
        "frozen_artifacts": frozen_artifacts,
        "preflight": {
            "source_coverage_passed": True,
            "focused_material_delta_reviewed": True,
            "candidate_evaluator_separation_passed": True,
            "stage_time_source_limits_recorded": True,
            "models_inherited_from_same_day_valid_run": True,
            "candidate_schema_inherited_and_verified": True,
            "six_answer_judge_schema_inherited_and_verified": True,
            "blind_maps_balanced": True,
            "stored_controls_and_upstream_hashes_verified": True,
            "counts_verified": True,
        },
    }


if __name__ == "__main__":
    proposed = build()
    current = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if current.get("status") == "frozen":
        for key in (
            "prior_freeze_sha256", "models", "judge", "arms", "expected_calls",
            "blind_label_maps", "reused_artifacts", "frozen_artifacts", "preflight",
        ):
            if current[key] != proposed[key]:
                raise RuntimeError(f"frozen manifest differs from preflight: {key}")
        print(json.dumps({"status": "PASS", "mode": "verify_frozen"}, indent=2))
    else:
        print(json.dumps(proposed, indent=2, ensure_ascii=False))
