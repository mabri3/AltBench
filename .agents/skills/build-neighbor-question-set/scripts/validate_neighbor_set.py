#!/usr/bin/env python3
"""Validate public neighbor questions against their private derivation record."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


ALLOWED_SPLITS = {"train", "negative_control", "holdout"}
ALLOWED_RELATIONSHIPS = {"same_result", "changed_result", "boundary_shift"}


def load(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def nonempty_text(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be nonempty text")
    return value.strip()


def nonempty_text_list(value: Any, label: str) -> list[str]:
    if not isinstance(value, list) or not value:
        raise ValueError(f"{label} must be a nonempty list")
    return [nonempty_text(item, f"{label} item") for item in value]


def validate(questions_path: Path, derivations_path: Path) -> dict[str, Any]:
    public = load(questions_path)
    private = load(derivations_path)
    if public.get("schema_version") != 1 or private.get("schema_version") != 1:
        raise ValueError("both files must use schema_version 1")
    seed = nonempty_text(public.get("seed_question_id"), "public seed_question_id")
    if private.get("seed_question_id") != seed:
        raise ValueError("seed_question_id differs between files")
    nonempty_text(private.get("reasoning_pattern"), "reasoning_pattern")

    public_rows = public.get("questions")
    private_rows = private.get("questions")
    if not isinstance(public_rows, list) or not public_rows:
        raise ValueError("public questions must be a nonempty list")
    if not isinstance(private_rows, list) or not private_rows:
        raise ValueError("private questions must be a nonempty list")

    public_ids: list[str] = []
    forbidden_public = {"split", "relationship", "preserved_features", "changed_facts", "authority_ids", "review_status", "reference_answer", "required_items", "critical_guards"}
    for index, row in enumerate(public_rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"public question {index} must be an object")
        leaked = sorted(forbidden_public.intersection(row))
        if leaked:
            raise ValueError(f"public question {index} leaks private fields: {', '.join(leaked)}")
        qid = nonempty_text(row.get("id"), f"public question {index} id")
        if qid == seed:
            raise ValueError("derived question ID must differ from the seed ID")
        public_ids.append(qid)
        nonempty_text(row.get("question"), f"{qid} question")
        nonempty_text_list(row.get("facts"), f"{qid} facts")
        if not isinstance(row.get("assumptions", []), list):
            raise ValueError(f"{qid} assumptions must be a list")
        nonempty_text(row.get("decision_requested"), f"{qid} decision_requested")

    if len(public_ids) != len(set(public_ids)):
        raise ValueError("public question IDs must be unique")

    private_ids: list[str] = []
    split_counts = {name: 0 for name in ALLOWED_SPLITS}
    for index, row in enumerate(private_rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"private question {index} must be an object")
        qid = nonempty_text(row.get("id"), f"private question {index} id")
        private_ids.append(qid)
        split = row.get("split")
        if split not in ALLOWED_SPLITS:
            raise ValueError(f"{qid} has invalid split")
        split_counts[split] += 1
        if row.get("relationship") not in ALLOWED_RELATIONSHIPS:
            raise ValueError(f"{qid} has invalid relationship")
        nonempty_text_list(row.get("preserved_features"), f"{qid} preserved_features")
        nonempty_text_list(row.get("changed_facts"), f"{qid} changed_facts")
        nonempty_text_list(row.get("authority_ids"), f"{qid} authority_ids")
        if row.get("review_status") != "experimental_coverage_only":
            raise ValueError(f"{qid} must use experimental_coverage_only")

    if set(public_ids) != set(private_ids) or len(private_ids) != len(set(private_ids)):
        raise ValueError("public and private question IDs must match exactly")
    missing = sorted(name for name, count in split_counts.items() if count == 0)
    if missing:
        raise ValueError(f"missing required split: {', '.join(missing)}")

    return {
        "status": "pass",
        "seed_question_id": seed,
        "question_count": len(public_ids),
        "split_counts": split_counts,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--questions", type=Path, required=True)
    parser.add_argument("--derivations", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(validate(args.questions, args.derivations), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
