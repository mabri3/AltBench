#!/usr/bin/env python3
"""Build a frozen, source-clean top-pair selection schedule from valid prior runs."""
from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

SOURCES = (
    ("answerable-now-verifier-aids-transfer-v1", "judge-manifest-{lane}-v1.jsonl", ("luna", "gemini")),
    ("oracle-five-arm-consistency-v1", "judge-manifest-{lane}-v1.jsonl", ("luna", "gemini")),
    ("oracle-vrp-replication-v1", "judge-manifest-{lane}-v1.jsonl", ("luna", "gemini")),
    ("oracle-vrp-stability-replication-v1", "judge-manifest-{lane}-v1.jsonl", ("luna", "gemini")),
    ("oracle-packet-candidate-repeat-v1", "judge-manifest-r{repeat}-{lane}-v1.jsonl", ("luna", "gemini")),
)


def digest(value: str | bytes) -> str:
    return sha256(value if isinstance(value, bytes) else value.encode("utf-8")).hexdigest()


def records(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def latest(path: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for row in records(path):
        out[row["cell_key"]] = row
    return out


def answer_for_sha(experiment: Path, value: str) -> Path:
    for path in experiment.glob("run-v1/**/answer.md"):
        text = path.read_text(encoding="utf-8").strip()
        if digest(text) == value:
            return path
    raise RuntimeError(f"answer hash is not present under {experiment}: {value}")


def source_context(experiment: Path, lane: str, question: str) -> tuple[str, str]:
    candidates = sorted(experiment.glob(f"run-v1/**/{lane}/{question}/oracle/V/revision/attempt-*/messages.json"))
    if not candidates:
        raise RuntimeError(f"cannot find oracle V candidate messages: {experiment.name}:{lane}:{question}")
    messages = json.loads(candidates[-1].read_text(encoding="utf-8"))
    user = str(messages[-1]["content"])
    marker = "\n\nSOURCE-GROUNDED AUDIT STANDARDS"
    if marker not in user:
        raise RuntimeError(f"authority cutoff marker missing: {candidates[-1]}")
    return user.split(marker, 1)[0].strip(), str(candidates[-1].relative_to(ROOT))


def add_cell(rows: list[dict[str, Any]], experiment_name: str, lane: str, item: dict[str, Any], repeat: str | None) -> None:
    if item.get("status") != "complete":
        return
    profiles = item.get("profiles") or {}
    ranking = sorted(profiles, key=lambda configuration: (-float(profiles[configuration]["aggregate"]), configuration))
    if len(ranking) < 2:
        raise RuntimeError(f"incomplete ranking: {item.get('cell_key')}")
    winner, challenger = ranking[0], ranking[1]
    win_score = float(profiles[winner]["aggregate"])
    challenger_score = float(profiles[challenger]["aggregate"])
    if win_score == challenger_score:
        return
    experiment = ROOT / "experiments" / experiment_name
    question = str(item["question"])
    source, source_path = source_context(experiment, lane, question)
    hashes = item["answer_sha256"]
    winner_path = answer_for_sha(experiment, hashes[winner])
    challenger_path = answer_for_sha(experiment, hashes[challenger])
    cell_id = f"{experiment_name}:{repeat + ':' if repeat else ''}{lane}:{question}"
    rows.append({
        "cell_id": cell_id,
        "experiment": experiment_name,
        "repeat": repeat,
        "lane": lane,
        "question": question,
        "historical_judge": "sol_medium_primary",
        "historical_judge_cell": item["cell_key"],
        "historical_winner": winner,
        "historical_challenger": challenger,
        "historical_winner_aggregate": win_score,
        "historical_challenger_aggregate": challenger_score,
        "historical_gap": round(win_score - challenger_score, 3),
        "authority_and_question": source,
        "authority_and_question_sha256": digest(source),
        "authority_source_messages": source_path,
        "labels": {
            "Candidate A": {"configuration": winner, "answer_path": str(winner_path.relative_to(ROOT)), "answer_sha256": hashes[winner]},
            "Candidate B": {"configuration": challenger, "answer_path": str(challenger_path.relative_to(ROOT)), "answer_sha256": hashes[challenger]},
        },
    })


def main() -> None:
    rows: list[dict[str, Any]] = []
    for experiment_name, pattern, lanes in SOURCES:
        experiment = ROOT / "experiments" / experiment_name
        repeats = ("2", "3") if experiment_name == "oracle-packet-candidate-repeat-v1" else (None,)
        for repeat in repeats:
            for lane in lanes:
                manifest = experiment / pattern.format(lane=lane, repeat=repeat)
                for item in latest(manifest).values():
                    add_cell(rows, experiment_name, lane, item, repeat)
    rows.sort(key=lambda row: row["cell_id"])
    for index, row in enumerate(rows):
        winner = row["historical_winner"]
        by_config = {entry["configuration"]: entry for entry in row["labels"].values()}
        winner_label = "Candidate A" if index % 2 == 0 else "Candidate B"
        challenger_label = "Candidate B" if winner_label == "Candidate A" else "Candidate A"
        row["labels"] = {winner_label: by_config[winner], challenger_label: by_config[row["historical_challenger"]]}
    output = {"schema_version": 1, "selection_unit": "historical primary-judge top pair", "cells": rows}
    (HERE / "schedule-v1.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {
        "cells": len(rows),
        "by_experiment": {name: sum(row["experiment"] == name for row in rows) for name, _, _ in SOURCES},
        "winner_a": sum(row["labels"]["Candidate A"]["configuration"] == row["historical_winner"] for row in rows),
        "winner_b": sum(row["labels"]["Candidate B"]["configuration"] == row["historical_winner"] for row in rows),
        "schedule_sha256": digest((HERE / "schedule-v1.json").read_bytes()),
    }
    (HERE / "schedule-summary-v1.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
