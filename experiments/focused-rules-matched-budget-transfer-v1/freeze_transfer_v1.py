"""Fetch official authority and freeze every matched-budget transfer input."""

from __future__ import annotations

import hashlib
import json
import random
import subprocess
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from altbench.sources import _visible_text


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "freeze-manifest-v1.json"
SOURCE_DIR = HERE / "frozen-sources-v1"
PREFIX = "focused-rules-matched-budget-transfer-v1"
USER_AGENT = "Mozilla/5.0 AltBench legal-source freeze"

MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "xhigh"},
    "deepseek": {"provider": "deepseek", "model": "deepseek-v4-flash", "effort": "max"},
    "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-high", "effort": "high"},
}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}

SOURCES: tuple[dict[str, Any], ...] = (
    {"id": "A1-1002.5", "name": "CFPB Regulation B § 1002.5 and official interpretations", "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/5/", "markers": ["marital status", "alimony", "unmarried"]},
    {"id": "A2-1002.6", "name": "CFPB Regulation B § 1002.6 and official interpretations", "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/6/", "markers": ["consistently made", "alimony", "child support"]},
    {"id": "A3-1002.2", "name": "CFPB Regulation B § 1002.2 and official interpretations", "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/2/", "markers": ["unfavorable change in the terms of an account", "credit limit", "adverse action"]},
    {"id": "A4-1002.9", "name": "CFPB Regulation B § 1002.9 and official interpretations", "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/", "markers": ["30 days after taking adverse action on an existing account", "specific reasons", "credit score"]},
    {"id": "A5-1681a", "name": "15 U.S.C. § 1681a", "url": "https://uscode.house.gov/quicksearch/get.plx?section=1681a&title=15", "markers": ["adverse action", "review of an account", "consumer report"]},
    {"id": "A6-1681g", "name": "15 U.S.C. § 1681g", "url": "https://uscode.house.gov/quicksearch/get.plx?section=1681g&title=15", "markers": ["numerical value", "key factors", "date on which the credit score was created"]},
    {"id": "A7-1681m", "name": "15 U.S.C. § 1681m", "url": "https://uscode.house.gov/quicksearch/get.plx?section=1681m&title=15", "markers": ["Duties of users taking adverse actions", "free copy", "dispute"]},
    {"id": "A8-7001", "name": "15 U.S.C. § 7001", "url": "https://uscode.house.gov/quicksearch/get.plx?section=7001&title=15", "markers": ["affirmatively consented", "hardware and software", "capable of being retained"]},
)

ARTIFACT_NAMES = (
    "README.md", "test-protocol-v1.md", "run-experiment-prompt-v1.md",
    "opus-independent-review-prompt-v1.md", "matters-v1.json",
    "generic-memo-instructions-v1.md", "focused-rules-memo-instructions-v1.md",
    "shared-answer-instructions-v1.md", "final-audit-instructions-v1.md",
    "memo-only-schema-v1.json", "freeze_transfer_v1.py",
    "run_transfer_v1.py", "analyze_transfer_v1.py",
)


def digest_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def fetch(url: str) -> tuple[bytes, str, str]:
    marker = b"\n__ALTBENCH_META__\n"
    completed = subprocess.run(
        ["curl", "-fsSL", "--max-time", "90", "--user-agent", USER_AGENT,
         "--write-out", "\n__ALTBENCH_META__\n%{url_effective}\n%{content_type}", url],
        capture_output=True, check=False,
    )
    if completed.returncode:
        raise RuntimeError(completed.stderr.decode("utf-8", errors="replace"))
    raw, separator, meta = completed.stdout.rpartition(marker)
    if not separator or not raw:
        raise RuntimeError(f"Official source returned no usable bytes: {url}")
    lines = meta.decode("utf-8").splitlines()
    if len(lines) != 2:
        raise RuntimeError(f"Bad source metadata: {url}")
    return raw, lines[0], lines[1]


def build_schedule(matters: dict[str, Any]) -> dict[str, Any]:
    matter_ids = list(matters)
    blocks = [{"matter_id": matter_id, "block_index": i} for i, matter_id in enumerate(matter_ids)]
    memo_orders: dict[str, list[str]] = {}
    final_orders: dict[str, list[str]] = {}
    judge_pairs: dict[str, dict[str, str]] = {}
    for lane_index, lane in enumerate(MODELS):
        for matter_index, matter in enumerate(matter_ids):
            key = f"{lane}:{matter}"
            r_first = (lane_index + matter_index) % 2 == 0
            memo_orders[key] = ["R", "G"] if r_first else ["G", "R"]
            final_orders[key] = ["G", "R"] if r_first else ["R", "G"]
            judge_pairs[key] = (
                {"candidate_a": "R", "candidate_b": "G"}
                if matter_index % 2 == 0 else
                {"candidate_a": "G", "candidate_b": "R"}
            )
    return {"blocks": blocks, "memo_orders": memo_orders, "final_orders": final_orders, "judge_pairs": judge_pairs}


def main() -> None:
    if OUT.exists():
        raise RuntimeError("Experiment is already frozen")
    required = [HERE / name for name in ARTIFACT_NAMES]
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        raise RuntimeError(f"Missing freeze artifact: {missing}")
    matters = json.loads((HERE / "matters-v1.json").read_text(encoding="utf-8"))
    if list(matters) != ["RB-11", "RB-13", "CX-09", "CX-10"]:
        raise RuntimeError("Matter set or order changed")

    SOURCE_DIR.mkdir(parents=True, exist_ok=False)
    loaded_at = datetime.now(UTC).isoformat().replace("+00:00", "Z")
    frozen_sources = []
    for spec in SOURCES:
        raw, final_url, media_type = fetch(spec["url"])
        text = _visible_text(raw.decode("utf-8", errors="replace"), final_url).strip() + "\n"
        folded = text.casefold()
        absent = [marker for marker in spec["markers"] if marker.casefold() not in folded]
        if absent:
            raise RuntimeError(f"Required source markers absent for {spec['id']}: {absent}")
        raw_path = SOURCE_DIR / f"{spec['id']}.html"
        text_path = SOURCE_DIR / f"{spec['id']}.txt"
        raw_path.write_bytes(raw)
        text_path.write_text(text, encoding="utf-8")
        frozen_sources.append({
            **{key: spec[key] for key in ("id", "name", "url")},
            "origin": spec["url"], "final_url": final_url, "media_type": media_type,
            "loaded_at": loaded_at,
            "raw_path": str(raw_path.relative_to(ROOT)), "raw_sha256": digest_bytes(raw),
            "text_path": str(text_path.relative_to(ROOT)), "sha256": digest_bytes(text.encode()),
        })

    rng = random.Random(20260818)
    schedule = build_schedule(matters)
    rng.shuffle(schedule["blocks"])
    manifest = {
        "version": PREFIX, "frozen_at": loaded_at,
        "hypothesis": "R improves final legal answers more than equal-budget G.",
        "models": MODELS, "judge": JUDGE, "matters": matters,
        "sources": frozen_sources, "schedule": schedule,
        "memo_word_limit": 250, "final_word_limit": 500,
        "connection_retry_limit": 1,
        "expected_calls": {"drafts": 12, "memos": 24, "finals": 24, "candidate_total": 60, "sol_judgments": 12, "primary_total": 72, "later_opus_reviews": 12},
        "artifacts": {str(path.relative_to(ROOT)): digest_bytes(path.read_bytes()) for path in required},
    }
    OUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "manifest": str(OUT.relative_to(ROOT)), "sources": len(frozen_sources), "expected_calls": manifest["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()
