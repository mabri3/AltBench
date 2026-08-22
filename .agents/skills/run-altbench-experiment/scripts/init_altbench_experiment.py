#!/usr/bin/env python3
"""Create the standard file set for a new AltBench experiment."""

from __future__ import annotations

import argparse
import json
import re
from datetime import date
from pathlib import Path


SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("slug", help="lowercase hyphenated experiment folder name")
    parser.add_argument("--title", required=True, help="human-readable experiment title")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("experiments"),
        help="experiment root, relative to the current directory by default",
    )
    return parser.parse_args()


def replace_tokens(text: str, slug: str, title: str) -> str:
    return (
        text.replace("{{SLUG}}", slug)
        .replace("{{TITLE}}", title)
        .replace("{{DATE}}", date.today().isoformat())
    )


def main() -> int:
    args = parse_args()
    if not SLUG_PATTERN.fullmatch(args.slug):
        raise SystemExit("slug must contain lowercase letters, digits, and single hyphens")

    skill_root = Path(__file__).resolve().parents[1]
    template_root = skill_root / "assets" / "experiment-template"
    target = args.root / args.slug
    if target.exists():
        raise SystemExit(f"refusing to overwrite existing path: {target}")

    target.mkdir(parents=True)
    for template in sorted(template_root.iterdir()):
        if not template.is_file():
            continue
        output = target / template.name
        output.write_text(
            replace_tokens(template.read_text(encoding="utf-8"), args.slug, args.title),
            encoding="utf-8",
        )

    analysis = {
        "schema_version": 1,
        "experiment_id": args.slug,
        "title": args.title,
        "status": "not_run",
        "primary_result": None,
        "quality_selection": {
            "target_population": None,
            "absolute_rankings": [],
            "dimension_profiles": [],
            "observed_leader": None,
            "consistent_leader": None,
        },
        "integrity": {"valid": None, "errors": []},
        "contrasts": [],
        "required_item_transitions": {},
        "resource_use": {},
        "hypothesis_disposition": [],
    }
    (target / "analysis-v1.json").write_text(
        json.dumps(analysis, indent=2) + "\n", encoding="utf-8"
    )
    print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
