#!/usr/bin/env python3
"""Preserve two usable blind judgments rejected only for rationale wording."""
from __future__ import annotations

import json

import run_judges_v1 as runner


def scored_signature(profile):
    return (
        {name: value["score"] for name, value in profile["dimensions"].items()},
        [(item["id"], item["status"]) for item in profile["required_items"]],
        [(item["id"], item["status"]) for item in profile["critical_guards"]],
    )


def main() -> None:
    freeze = runner.candidate.load()
    frozen = json.loads((runner.HERE / "candidate-freeze-v1.json").read_text())
    existing = runner.completed()
    for qid in ("FC18-N2", "W1CCOUNTEROFFER-N4"):
        lane_id = "luna_medium"
        key = f"{lane_id}:{qid}"
        if key in existing:
            continue
        question = freeze["questions"][qid]
        label_map = freeze["blind_label_maps"][lane_id][qid]
        value = json.loads((runner.HERE / "run-v1" / "judge" / lane_id / qid / "attempt-1" / "raw-output.txt").read_text())
        profiles = {}
        hash_signatures = {}
        for label, arm in label_map.items():
            profile = value["candidates"][label]
            if [item["id"] for item in profile["required_items"]] != question["required_item_ids"]:
                raise RuntimeError("required item order")
            if [item["id"] for item in profile["critical_guards"]] != question["critical_guard_ids"]:
                raise RuntimeError("guard order")
            profile["aggregate"] = round(sum(profile["dimensions"][name]["score"] * weight for name, weight in freeze["weights"].items()), 3)
            answer_hash = frozen["answers"][lane_id][qid][arm]["sha256"]
            signature = scored_signature(profile)
            if answer_hash in hash_signatures and signature != hash_signatures[answer_hash]:
                raise RuntimeError("identical answer has different scores or statuses")
            hash_signatures[answer_hash] = signature
            profiles[arm] = profile
        row = {
            "cell_key": key, "status": "complete", "lane": lane_id, "question_id": qid,
            "profiles": profiles, "ranking": [label_map[label] for label in value["ranking"]],
            "comparison": value["comparison"], "label_map": label_map,
            "metrics": {"latency_ms": 0, "latency_unavailable_due_post_call_validation": True},
            "deviation": "preserved first usable blind output; identical answers had equal scores and statuses but different rationale wording",
        }
        with runner.LOCK:
            with runner.MANIFEST.open("a") as handle:
                handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
        print(f"PRESERVED {key}")


if __name__ == "__main__":
    main()
