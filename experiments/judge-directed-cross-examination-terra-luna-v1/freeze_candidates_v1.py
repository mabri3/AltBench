#!/usr/bin/env python3
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def main() -> None:
    freeze = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    rows = {}
    for line in (HERE / "candidate-manifest-v1.jsonl").read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            if row.get("status") == "complete":
                rows[row["cell_key"]] = row
    answers = {}
    for lane_id, lane in freeze["lanes"].items():
        answers[lane_id] = {}
        for qid in freeze["questions"]:
            if f"{lane_id}:{qid}:complete" not in rows:
                raise RuntimeError(f"incomplete cell {lane_id}:{qid}")
            records = dict(lane["answers"][qid])
            path = HERE / "run-v1" / lane_id / qid / "cross-examination-final.md"
            records["cross_examination"] = record = {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}
            for item in records.values():
                candidate = ROOT / item["path"]
                if digest(candidate) != item["sha256"] or not candidate.read_text().strip():
                    raise RuntimeError(f"invalid answer {candidate}")
            answers[lane_id][qid] = records
    output = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen_before_judging",
        "answers": answers,
        "candidate_manifest_sha256": digest(HERE / "candidate-manifest-v1.jsonl"),
    }
    (HERE / "candidate-freeze-v1.json").write_text(json.dumps(output, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print("CANDIDATES_FROZEN 48 answers")


if __name__ == "__main__":
    main()
