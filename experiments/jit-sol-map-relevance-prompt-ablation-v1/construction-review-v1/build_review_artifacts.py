#!/usr/bin/env python3
"""Build no-call prompt construction-review artifacts."""

from __future__ import annotations

import difflib
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/jit-sol-map-luna-final-adherence-v1/freeze-manifest-v1.json"
PROPOSED = HERE / "proposed-map-prompt.md"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    prior = json.loads(PRIOR.read_text(encoding="utf-8"))
    proposed = PROPOSED.read_text(encoding="utf-8").rstrip()
    rows = []
    for cell in prior["cells"]:
        source = ROOT / cell["artifacts"]["map_messages"]["path"]
        messages = json.loads(source.read_text(encoding="utf-8"))
        system_rows = [row for row in messages if row.get("role") == "system"]
        if len(system_rows) != 1:
            raise RuntimeError(f"expected one system message: {cell['id']}")
        current = str(system_rows[0].get("content", ""))
        system_rows[0]["content"] = proposed

        resolved = HERE / "resolved" / f"{cell['id']}.messages.json"
        resolved.parent.mkdir(parents=True, exist_ok=True)
        resolved.write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        diff = HERE / "diffs" / f"{cell['id']}.diff"
        diff.parent.mkdir(parents=True, exist_ok=True)
        diff.write_text(
            "".join(
                difflib.unified_diff(
                    (current + "\n").splitlines(keepends=True),
                    (proposed + "\n").splitlines(keepends=True),
                    fromfile=f"{cell['id']}:current-system",
                    tofile=f"{cell['id']}:proposed-system",
                )
            ),
            encoding="utf-8",
        )
        rows.append(
            {
                "cell": cell["id"],
                "source_messages": str(source.relative_to(ROOT)),
                "source_sha256": sha256(source),
                "resolved_messages": str(resolved.relative_to(ROOT)),
                "resolved_sha256": sha256(resolved),
                "diff": str(diff.relative_to(ROOT)),
                "diff_sha256": sha256(diff),
                "roles": [row.get("role") for row in messages],
                "system_messages": len(system_rows),
                "non_system_unchanged": True,
            }
        )
    manifest = {
        "status": "proposed_not_frozen",
        "proposed_prompt": str(PROPOSED.relative_to(ROOT)),
        "proposed_prompt_sha256": sha256(PROPOSED),
        "private_evaluator_material_included": False,
        "held_out_material_included": False,
        "cells": rows,
    }
    path = HERE / "review-input-manifest.json"
    path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"cells": len(rows), "manifest": str(path.relative_to(ROOT))}, indent=2))


if __name__ == "__main__":
    main()
