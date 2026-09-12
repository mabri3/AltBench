#!/usr/bin/env python3
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = {
    "shared_start": "shared-start.md",
    "fork_display": "fork-final.md",
    "direct_revision": "direct-final.md",
    "gated_revision": "gated-final.md",
}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def main() -> None:
    freeze = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    rows = {}
    manifest_rows = {}
    for line in (HERE / "candidate-manifest-v1.jsonl").read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            manifest_rows[row["cell_key"]] = row
    for qid in freeze["questions"]:
        if manifest_rows.get(f"{qid}:complete", {}).get("status") != "complete":
            raise RuntimeError(f"candidate cell incomplete: {qid}")
        rows[qid] = {}
        for arm, filename in ARMS.items():
            path = HERE / "run-v1" / qid / filename
            if not path.read_text().strip():
                raise RuntimeError(f"empty answer: {path}")
            rows[qid][arm] = {
                "path": str(path.relative_to(HERE.parents[1])),
                "sha256": digest(path),
            }
    output = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen_before_judging",
        "answers": rows,
        "candidate_manifest_sha256": digest(HERE / "candidate-manifest-v1.jsonl"),
    }
    (HERE / "candidate-freeze-v1.json").write_text(
        json.dumps(output, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    print("CANDIDATES_FROZEN 16 answers")


if __name__ == "__main__":
    main()
