"""No-call validation for the compact-evaluator experiment."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
REQUIRED_HEADINGS = (
    "## Scope", "## Controlling Bottom Line", "## Required Items",
    "## Critical Guards", "## Accepted Equivalent Formulations",
    "## Materially Wrong Conclusions", "## Product Actions",
    "## Reference Answer", "## Source Boundary",
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def section(text: str, heading: str, next_heading: str) -> str:
    before, marker, rest = text.partition(heading)
    if not marker:
        raise RuntimeError(f"missing heading {heading}")
    value, marker, _ = rest.partition(next_heading)
    if not marker:
        raise RuntimeError(f"missing heading {next_heading}")
    return value


def numbered_indexes(value: str) -> list[int]:
    return [int(match.group(1)) for match in re.finditer(r"(?m)^\s*(\d+)\.\s", value)]


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in frozen["frozen_artifacts"].items():
        path = ROOT / relative
        if not path.is_file() or digest(path) != expected:
            raise RuntimeError(f"frozen artifact mismatch: {relative}")

    forbidden = re.compile(
        r"(?i)\b(new_luna_jit|new_gemini_jit|prior_isolated|candidate [abc]|"
        r"preferred candidate|winning answer|score of|experiment result)\b"
    )
    for qid, record in frozen["evaluator_packages"].items():
        text = (ROOT / record["path"]).read_text()
        positions = [text.find(heading) for heading in REQUIRED_HEADINGS]
        if any(position < 0 for position in positions) or positions != sorted(positions):
            raise RuntimeError(f"invalid package headings: {qid}")
        item_indexes = numbered_indexes(section(text, "## Required Items", "## Critical Guards"))
        guard_indexes = numbered_indexes(section(text, "## Critical Guards", "## Accepted Equivalent Formulations"))
        expected_items = list(range(1, len(frozen["required_items"][qid]) + 1))
        expected_guards = list(range(1, len(frozen["critical_guards"][qid]) + 1))
        if item_indexes != expected_items:
            raise RuntimeError(f"item indexes differ for {qid}: {item_indexes}")
        if guard_indexes != expected_guards:
            raise RuntimeError(f"guard indexes differ for {qid}: {guard_indexes}")
        if forbidden.search(text):
            raise RuntimeError(f"identity or result leakage in {qid}")
        reference = section(text, "## Reference Answer", "## Source Boundary")
        if not reference.strip() or len(reference.split()) > 650:
            raise RuntimeError(f"invalid reference-answer length for {qid}")

    for condition in frozen["conditions"]:
        if set(frozen["schedule"][condition]) != {"1", "2"}:
            raise RuntimeError(f"invalid repetitions: {condition}")
        for repetition in ("1", "2"):
            for qid in frozen["questions"]:
                mapping = frozen["schedule"][condition][repetition][qid]["label_map"]
                if set(mapping) != set(frozen["labels"]) or set(mapping.values()) != set(frozen["arms"]):
                    raise RuntimeError(f"invalid label map: {condition}/{repetition}/{qid}")

    print(json.dumps({
        "status": "PASS", "packages": 4, "answers": 12,
        "planned_judgments": 24, "judge": frozen["judge"],
    }, indent=2))


if __name__ == "__main__":
    main()
