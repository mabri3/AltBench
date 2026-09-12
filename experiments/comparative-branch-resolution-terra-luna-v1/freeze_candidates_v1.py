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
    complete = {}
    for line in (HERE / "candidate-manifest-v1.jsonl").read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            complete[row["cell_key"]] = row
    answers = {}
    for lane_id, lane in freeze["lanes"].items():
        answers[lane_id] = {}
        for qid in freeze["questions"]:
            if complete.get(f"{lane_id}:{qid}:complete", {}).get("status") != "complete":
                raise RuntimeError(f"incomplete candidate cell: {lane_id}:{qid}")
            prior_answers = lane["answers"][qid]
            records = {
                "shared_start": prior_answers["shared_start"],
                "old_fork": prior_answers["fork_display"],
                "direct_revision": prior_answers["direct_revision"],
                "gated_revision": prior_answers["gated_revision"],
            }
            adaptive = HERE / "run-v1" / lane_id / qid / "comparative-final.md"
            records["comparative_resolution"] = {
                "path": str(adaptive.relative_to(ROOT)),
                "sha256": digest(adaptive),
            }
            for arm, record in records.items():
                path = ROOT / record["path"]
                if digest(path) != record["sha256"] or not path.read_text().strip():
                    raise RuntimeError(f"invalid answer: {lane_id}:{qid}:{arm}")
            answers[lane_id][qid] = records
    output = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen_before_judging",
        "answers": answers,
        "candidate_manifest_sha256": digest(HERE / "candidate-manifest-v1.jsonl"),
    }
    (HERE / "candidate-freeze-v1.json").write_text(json.dumps(output, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print("CANDIDATES_FROZEN 40 answers")


if __name__ == "__main__":
    main()
