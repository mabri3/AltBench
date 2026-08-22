"""Freeze the corrected matched-budget pass-count probe."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V1_DIR = ROOT / "experiments" / "matched-pass-v1"
V1_FREEZE = V1_DIR / "freeze-manifest-v1.json"
OUT = HERE / "freeze-manifest-v2.json"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Matched-pass v2 is already frozen")
    frozen = json.loads(V1_FREEZE.read_text(encoding="utf-8"))
    frozen["version"] = "matched-pass-v2"
    frozen["frozen_at"] = datetime.now(UTC).isoformat().replace("+00:00", "Z")
    frozen["failed_attempt"] = {
        "version": "matched-pass-v1",
        "manifest_sha256": digest(V1_FREEZE),
        "reason": "A and I did not receive the stated 500-word instruction; run stopped during the first block.",
    }
    frozen["artifacts"] = dict(frozen["artifacts"])
    files = (
        HERE / "README.md", HERE / "test-protocol-v2.md",
        HERE / "shared-answer-instructions-v2.md",
        HERE / "neutral-revision-instructions-v2.md",
        HERE / "freeze_matched_pass_v2.py", HERE / "run_matched_pass_v2.py",
        HERE / "analyze_matched_pass_v2.py", V1_FREEZE,
        V1_DIR / "run_matched_pass_v1.py", V1_DIR / "analyze_matched_pass_v1.py",
    )
    for path in files:
        frozen["artifacts"][str(path.relative_to(ROOT))] = digest(path)
    OUT.write_text(json.dumps(frozen, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"manifest": str(OUT.relative_to(ROOT)), "candidate_calls": 36, "judge_calls": 36}, indent=2))


if __name__ == "__main__":
    main()
