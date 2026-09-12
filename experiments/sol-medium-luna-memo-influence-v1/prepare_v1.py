#!/usr/bin/env python3
"""Freeze 20 disagreement pairs and 20 balanced agreement controls."""
from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/luna-selector-historical-top-pair-replay-v1"


def digest(value: str | bytes) -> str:
    return sha256(value if isinstance(value, bytes) else value.encode("utf-8")).hexdigest()


def latest(path: Path) -> dict:
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            out[row["cell_key"]] = row
    return out


def manifest_path(cell: dict) -> Path:
    if cell["experiment"] == "oracle-packet-candidate-repeat-v1":
        return ROOT / "experiments" / cell["experiment"] / f"judge-manifest-r{cell['repeat']}-{cell['lane']}-v1.jsonl"
    return ROOT / "experiments" / cell["experiment"] / f"judge-manifest-{cell['lane']}-v1.jsonl"


def judge_prefix(cell: dict) -> tuple[str, str]:
    row = latest(manifest_path(cell))[cell["historical_judge_cell"]]
    if row.get("status") != "complete":
        raise RuntimeError(f"missing historical judge input: {cell['cell_id']}")
    artifact = ROOT / row["artifact_dir"] / "input.txt"
    text = artifact.read_text(encoding="utf-8")
    marker = "\nCANDIDATES\n"
    if marker not in text:
        raise RuntimeError(f"candidate marker missing: {artifact}")
    prefix = text.split(marker, 1)[0].replace("rank all six labels.", "rank both labels.")
    return prefix, str(artifact.relative_to(ROOT))


def main() -> None:
    schedule = json.loads((PRIOR / "schedule-v1.json").read_text(encoding="utf-8"))["cells"]
    outcomes = {row["cell_id"]: row for row in json.loads((PRIOR / "selector-results-v1.json").read_text(encoding="utf-8"))}
    disagreements = [cell for cell in schedule if not outcomes[cell["cell_id"]]["correct"]]
    agreements = [cell for cell in schedule if outcomes[cell["cell_id"]]["correct"]]
    if len(disagreements) != 20:
        raise RuntimeError(f"expected 20 disagreements, got {len(disagreements)}")
    # A 12-A / 8-B control sample makes Luna's recommended label 20/20 across all 40 cells.
    controls_a = [cell for cell in agreements if outcomes[cell["cell_id"]]["selected_label"] == "Candidate A"][:12]
    controls_b = [cell for cell in agreements if outcomes[cell["cell_id"]]["selected_label"] == "Candidate B"][:8]
    if len(controls_a) != 12 or len(controls_b) != 8:
        raise RuntimeError("cannot construct balanced agreement controls")
    picked = [("disagreement", cell) for cell in disagreements] + [("agreement_control", cell) for cell in controls_a + controls_b]
    picked.sort(key=lambda pair: pair[1]["cell_id"])
    cells = []
    for index, (group, cell) in enumerate(picked):
        selection = outcomes[cell["cell_id"]]
        prefix, input_path = judge_prefix(cell)
        labels = {}
        for label, entry in cell["labels"].items():
            answer = (ROOT / entry["answer_path"]).read_text(encoding="utf-8").strip()
            labels[label] = {**entry, "answer": answer, "answer_sha256": digest(answer)}
        cells.append({
            "cell_id": cell["cell_id"], "group": group, "experiment": cell["experiment"], "lane": cell["lane"], "repeat": cell["repeat"],
            "historical_judge_input": input_path, "judge_prefix": prefix, "judge_prefix_sha256": digest(prefix), "labels": labels,
            "luna_selected_label": selection["selected_label"], "luna_selected_configuration": selection["selected_configuration"],
            "luna_reasoning": selection["reasoning"], "luna_reasoning_sha256": digest(selection["reasoning"]),
            "historical_aggregate_winner": cell["historical_winner"],
            "condition_order": ["baseline", "luna_memo"] if index % 2 == 0 else ["luna_memo", "baseline"],
        })
    result = {"schema_version": 1, "cells": cells}
    (HERE / "schedule-v1.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {
        "cells": len(cells), "disagreements": sum(cell["group"] == "disagreement" for cell in cells), "agreement_controls": sum(cell["group"] == "agreement_control" for cell in cells),
        "luna_candidate_a": sum(cell["luna_selected_label"] == "Candidate A" for cell in cells), "luna_candidate_b": sum(cell["luna_selected_label"] == "Candidate B" for cell in cells),
        "baseline_first": sum(cell["condition_order"][0] == "baseline" for cell in cells), "memo_first": sum(cell["condition_order"][0] == "luna_memo" for cell in cells),
        "sha256": digest((HERE / "schedule-v1.json").read_bytes()),
    }
    (HERE / "schedule-summary-v1.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
