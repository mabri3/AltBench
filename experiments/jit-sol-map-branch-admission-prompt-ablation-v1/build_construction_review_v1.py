#!/usr/bin/env python3
"""Build the prospective branch-admission prompt review artifacts."""

from __future__ import annotations

import difflib
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR_FREEZE = ROOT / "experiments/jit-sol-map-relevance-prompt-ablation-v1/freeze-manifest-v1.json"

REMOVE_INDEPENDENT = "Treat each independent definition, alternative, and exception as a separate branch. "
REMOVE_ENUMERATED = "For every enumerated legal definition, copy each supplied alternative and its exact locator into a separate branch before applying any alternative to the facts.\n\n"
OLD_FINAL = "Before you return the map, scan the supplied sources once for issues, exceptions, alternatives, or required disclosures that the map missed. Do not add a branch only to mention a source."
BRANCH_RULE = "Admit a definition, alternative, exception, or coverage condition as a branch only when (a) a fixed fact satisfies or conflicts with its trigger, (b) the question expressly asks about it, or (c) resolving it is necessary to support the requested present result. When the decision turns on an enumerated set, map each supplied alternative separately and apply the fixed facts. Otherwise, do not turn the absence of facts about a generic exclusion into a gap or qualification."
NEW_FINAL = "Before returning the map, confirm that every material issue raised by the question and fixed facts is mapped and that every branch passes the branch-admission rule. Do not add a branch only to mention a source."
LIST_END = "- list missing information when it matters.\n"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mutate(system: str) -> str:
    if system.count(LIST_END) != 1 or system.count(OLD_FINAL) != 1:
        raise RuntimeError("expected branch list or final scan not found exactly once")
    value = system.replace(REMOVE_INDEPENDENT, "", 1)
    value = value.replace(REMOVE_ENUMERATED, "", 1)
    value = value.replace(LIST_END, LIST_END + "\n" + BRANCH_RULE + "\n", 1)
    value = value.replace(OLD_FINAL, NEW_FINAL, 1)
    return value


def main() -> None:
    prior = json.loads(PRIOR_FREEZE.read_text(encoding="utf-8"))
    review = HERE / "construction-review-v1"
    (review / "diffs").mkdir(parents=True, exist_ok=True)
    (review / "resolved").mkdir(parents=True, exist_ok=True)
    rows = []
    for cell in prior["cells"]:
        source = ROOT / cell["artifacts"]["map_messages"]["path"]
        messages = json.loads(source.read_text(encoding="utf-8"))
        systems = [message for message in messages if message.get("role") == "system"]
        if len(systems) != 1:
            raise RuntimeError(f"expected one system message: {cell['id']}")
        old = systems[0]["content"]
        new = mutate(old)
        resolved = json.loads(json.dumps(messages))
        for message in resolved:
            if message.get("role") == "system":
                message["content"] = new
        if [m for m in messages if m.get("role") != "system"] != [m for m in resolved if m.get("role") != "system"]:
            raise RuntimeError(f"non-system message changed: {cell['id']}")
        resolved_path = review / "resolved" / f"{cell['id']}.messages.json"
        resolved_path.write_text(json.dumps(resolved, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        diff_path = review / "diffs" / f"{cell['id']}.diff"
        diff_path.write_text("".join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), fromfile="current-system", tofile="treatment-system")), encoding="utf-8")
        rows.append({
            "cell": cell["id"],
            "source_messages": str(source.relative_to(ROOT)),
            "source_sha256": sha256(source),
            "resolved_messages": str(resolved_path.relative_to(ROOT)),
            "resolved_sha256": sha256(resolved_path),
            "diff": str(diff_path.relative_to(ROOT)),
            "diff_sha256": sha256(diff_path),
            "non_system_messages_unchanged": True,
        })
    manifest = {
        "schema_version": 1,
        "status": "proposed_not_frozen",
        "mutation_file": str((HERE / "branch-admission-mutation-v1.md").relative_to(ROOT)),
        "mutation_sha256": sha256(HERE / "branch-admission-mutation-v1.md"),
        "held_out_or_private_evaluator_material_in_candidate_prompts": False,
        "cells": rows,
    }
    (review / "review-input-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "BUILT", "cells": len(rows)}, indent=2))


if __name__ == "__main__":
    main()
