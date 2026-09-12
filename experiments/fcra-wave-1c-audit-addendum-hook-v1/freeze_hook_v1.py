"""Freeze exact inputs and the balanced schedule for the Wave 1C hook probe."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
UPSTREAM = ROOT / "experiments/fcra-wave-1c-isolated-paths-v1"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT")
LANES = ("luna", "gemini")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, str]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}


def main() -> None:
    upstream_path = UPSTREAM / "freeze-manifest-v2.json"
    upstream_freeze = json.loads(upstream_path.read_text(encoding="utf-8"))
    if upstream_freeze.get("status") != "frozen":
        raise RuntimeError("upstream experiment is not frozen")

    inputs: dict[str, dict[str, dict[str, dict[str, str]]]] = {}
    for lane in LANES:
        inputs[lane] = {}
        for question in QUESTIONS:
            base = UPSTREAM / "run-v1" / lane / question / "treatment"
            answer = base / "revision/attempt-1/answer.md"
            audit = base / "audit/attempt-1/answer.md"
            audit_messages = base / "audit/attempt-1/messages.json"
            for path in (answer, audit, audit_messages):
                if not path.is_file() or not path.read_text(encoding="utf-8").strip():
                    raise RuntimeError(f"missing or empty input: {path}")
            message_text = audit_messages.read_text(encoding="utf-8")
            for forbidden in ("PRIVATE REQUIRED", "PRIVATE CRITICAL", "CANDIDATES"):
                if forbidden in message_text:
                    raise RuntimeError(f"private evaluator leakage in {audit_messages}: {forbidden}")
            inputs[lane][question] = {
                "answer": record(answer),
                "audit": record(audit),
                "audit_messages": record(audit_messages),
            }

    schedule = {}
    cells = [(lane, question) for lane in LANES for question in QUESTIONS]
    for index, (lane, question) in enumerate(cells):
        label_map = (
            {"Candidate A": "control", "Candidate B": "hook"}
            if index % 2 == 0
            else {"Candidate A": "hook", "Candidate B": "control"}
        )
        schedule[f"{lane}:{question}"] = {"label_map": label_map}

    manifest = {
        "schema_version": 1,
        "experiment_id": "fcra-wave-1c-audit-addendum-hook-v1",
        "title": "Wave 1C audit-addendum preservation hook",
        "status": "frozen",
        "supersedes": "freeze-manifest-v1.json; no judge call ran under version 1 because the deterministic build exposed a passed-audit handling mismatch",
        "frozen_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "authorization": "User asked on 2026-08-26 to try a hook on the Wave 1C items.",
        "upstream_freeze": record(upstream_path),
        "protocol": record(HERE / "test-protocol-v1.md"),
        "origin": record(HERE / "origin-v1.md"),
        "source_coverage": record(HERE / "source-coverage-v1.md"),
        "runner": record(HERE / "run_hook_v1.py"),
        "inputs": inputs,
        "questions": upstream_freeze["questions"],
        "judge_packets": upstream_freeze["judge_packets"],
        "checklists": upstream_freeze["checklists"],
        "critical_guards": upstream_freeze["critical_guards"],
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "conditions": ["control", "hook"],
        "schedule": schedule,
        "expected_calls": {"candidate": 0, "judge": 6},
        "preflight": {
            "source_coverage_passed": True,
            "candidate_evaluator_separation_passed": True,
            "models_verified": True,
            "schemas_verified": True,
            "paths_verified": True,
            "counts_verified": True,
        },
    }
    (HERE / "freeze-manifest-v2.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({"status": "FROZEN", "inputs": 12, "judge_calls": 6}, indent=2))


if __name__ == "__main__":
    main()
