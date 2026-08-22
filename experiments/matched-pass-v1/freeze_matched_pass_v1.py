"""Freeze the matched-budget pass-count probe."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT = ROOT / "experiments" / "active-casebook-v1" / "freeze-manifest-v1.json"
OUT = HERE / "freeze-manifest-v1.json"
PREFIX = "matched-pass-v1"
LANES = ("luna", "gemini", "deepseek")
CONTRASTS = (("R-I", "R", "I"), ("R-A", "R", "A"), ("I-A", "I", "A"))


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Matched-pass v1 is already frozen")
    parent = json.loads(PARENT.read_text(encoding="utf-8"))
    blocks = list(parent["schedule"]["blocks"])
    judge_pairs = {}
    execution_order = {}
    for lane_index, lane in enumerate(LANES):
        for block_index, block in enumerate(blocks):
            matter = block["matter_id"]
            execution_order[f"{lane}:{matter}:r1"] = ["I", "R"] if (lane_index + block_index) % 2 == 0 else ["R", "I"]
            for contrast_index, (contrast, numerator, denominator) in enumerate(CONTRASTS):
                first = (lane_index + block_index + contrast_index) % 2 == 0
                judge_pairs[f"{lane}:{matter}:r1:{contrast}"] = (
                    {"candidate_a": numerator, "candidate_b": denominator}
                    if first else {"candidate_a": denominator, "candidate_b": numerator}
                )
    files = (
        HERE / "README.md", HERE / "test-protocol-v1.md",
        HERE / "neutral-revision-instructions-v1.md",
        HERE / "freeze_matched_pass_v1.py", HERE / "run_matched_pass_v1.py",
        HERE / "analyze_matched_pass_v1.py", PARENT,
        ROOT / "experiments" / "active-casebook-v1" / "run_active_casebook_v1.py",
        ROOT / "experiments" / "active-casebook-v1" / "evaluator-source-guard-v1.md",
        ROOT / "prompts" / "core.md", ROOT / "prompts" / "judge.md",
        ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json",
    )
    manifest = {
        "version": PREFIX,
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "parent_version": parent["version"],
        "parent_manifest_sha256": digest(PARENT),
        "models": parent["models"], "judge": parent["judge"],
        "sources": parent["sources"],
        "internal_aids": {"rules": parent["internal_aids"]["rules"]},
        "matters": parent["matters"],
        "conditions": ["A", "I", "R"],
        "contrasts": [{"id": c, "numerator": n, "denominator": d} for c, n, d in CONTRASTS],
        "final_word_limit": 500,
        "degeneration_rule": parent["degeneration_rule"],
        "schedule": {"blocks": blocks, "execution_order": execution_order, "judge_pairs": judge_pairs},
        "expected_candidate_calls": 36, "expected_judge_calls": 36,
        "connection_retry_limit": 1,
        "artifacts": {str(path.relative_to(ROOT)): digest(path) for path in files},
    }
    OUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"manifest": str(OUT.relative_to(ROOT)), "candidate_calls": 36, "judge_calls": 36}, indent=2))


if __name__ == "__main__":
    main()
