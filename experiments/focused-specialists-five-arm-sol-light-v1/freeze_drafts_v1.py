"""Freeze the four returned Sol Light baseline drafts."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DESIGN = HERE / "design-freeze-v1.json"
BASELINE_MANIFEST = HERE / "baseline-manifest-sol_light-v1.jsonl"
OUT = HERE / "draft-freeze-v1.json"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Sol Light drafts are already frozen")
    design = json.loads(DESIGN.read_text(encoding="utf-8"))
    state = {}
    for line in BASELINE_MANIFEST.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            state[record["cell_key"]] = record
    drafts = {}
    for matter in design["matters"]:
        key = f"{design['version']}:sol_light:{matter}:r2:baseline:A"
        record = state.get(key)
        if not record or record.get("status") != "answered":
            raise RuntimeError(f"Usable baseline missing: {key}")
        path = ROOT / record["artifact_dir"] / "answer.md"
        actual = digest(path)
        if actual != record.get("answer_sha256"):
            raise RuntimeError(f"Baseline hash mismatch: {key}")
        drafts[f"sol_light:{matter}:r2"] = {
            "parent_cell_key": key,
            "artifact_path": str(path.relative_to(ROOT)),
            "sha256": actual,
            "answer_words": len(path.read_text(encoding="utf-8").split()),
        }
    value = {
        "version": design["version"] + "-draft-freeze",
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "design_freeze_sha256": digest(DESIGN),
        "baseline_manifest_sha256": digest(BASELINE_MANIFEST),
        "drafts": drafts,
    }
    OUT.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"manifest": str(OUT.relative_to(ROOT)), "drafts": len(drafts)}, indent=2))


if __name__ == "__main__":
    main()
