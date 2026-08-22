"""Freeze a fresh full run after the version 1 provider failures."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1_DIR = ROOT / "experiments" / "active-casebook-matched-deprivation-v1"
V1_FREEZE = V1_DIR / "freeze-manifest-v1.json"
OUT = HERE / "freeze-manifest-v2.json"
PREFIX = "active-casebook-matched-deprivation-v2"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Matched-deprivation v2 is already frozen")
    frozen = json.loads(V1_FREEZE.read_text(encoding="utf-8"))
    frozen["version"] = PREFIX
    frozen["frozen_at"] = datetime.now(UTC).isoformat().replace("+00:00", "Z")
    frozen["failed_attempt"] = {
        "version": "active-casebook-matched-deprivation-v1",
        "manifest_sha256": digest(V1_FREEZE),
        "reason": (
            "One DeepSeek S1p final had a provider transport failure. One "
            "Gemini S1p memo had a provider failure, so its dependent final "
            "did not receive the intended treatment. Version 2 reruns all cells."
        ),
    }
    frozen["artifacts"] = dict(frozen["artifacts"])
    required = (
        HERE / "README.md",
        HERE / "test-protocol-v2.md",
        HERE / "rules-summary-only-instructions-v2.md",
        HERE / "freeze_matched_deprivation_v2.py",
        HERE / "run_matched_deprivation_v2.py",
        HERE / "analyze_matched_deprivation_v2.py",
        V1_FREEZE,
        V1_DIR / "run_matched_deprivation_v1.py",
        V1_DIR / "analyze_matched_deprivation_v1.py",
    )
    for path in required:
        frozen["artifacts"][str(path.relative_to(ROOT))] = digest(path)
    OUT.write_text(json.dumps(frozen, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"manifest": str(OUT.relative_to(ROOT)), "new_calls": 48}, indent=2))


if __name__ == "__main__":
    main()
