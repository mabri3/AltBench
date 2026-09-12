#!/usr/bin/env python3
"""Freeze completed map and final outputs before blind judging."""

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


rows = []
for line in (HERE / "candidate-manifest-v1.jsonl").read_text(encoding="utf-8").splitlines():
    row = json.loads(line)
    status = row.get("status")
    if status not in {"complete", "answered"}:
        continue
    artifact = ROOT / row["artifact_dir"]
    output = artifact / ("branch-map.json" if row["stage"] == "map" else "answer.md")
    rows.append({
        "cell_key": row["cell_key"],
        "cell": row["cell"],
        "arm": row["arm"],
        "stage": row["stage"],
        "attempt": row["attempt"],
        "status": status,
        "provider": row["provider"],
        "model": row["model"],
        "effort": row["effort"],
        "path": str(output.relative_to(ROOT)),
        "sha256": digest(output),
    })
if len(rows) != 24 or sum(row["stage"] == "map" for row in rows) != 12 or sum(row["stage"] == "final" for row in rows) != 12:
    raise RuntimeError(f"candidate output count mismatch: {len(rows)}")
value = {"schema_version": 1, "status": "frozen_before_judging", "outputs": sorted(rows, key=lambda row: row["cell_key"])}
(HERE / "candidate-output-freeze-v1.json").write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": value["status"], "outputs": len(rows)}, indent=2))
