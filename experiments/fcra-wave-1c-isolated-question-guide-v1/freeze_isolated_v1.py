"""Freeze the isolated per-question guide rerun."""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/fcra-wave-1c-question-specific-verifier-guide-v1"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")
LABELS = ("Candidate A", "Candidate B", "Candidate C")


def digest_bytes(value: bytes) -> str:
    return sha256(value).hexdigest()


def record(path: Path) -> dict:
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest_bytes(path.read_bytes()),
        "characters": len(path.read_text(encoding="utf-8")),
    }


def main() -> None:
    old = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    control = old["control_verifier"]["text"]
    guides = {}
    treatments = {}
    reused = {}
    for qid in QUESTIONS:
        guide_path = HERE / "guides" / f"{qid}.md"
        guide_text = guide_path.read_text(encoding="utf-8")
        guides[qid] = record(guide_path)
        text = control.rstrip() + "\n\nQUESTION-SCOPED VERIFIER GUIDE\n" + guide_text.rstrip() + "\n"
        treatments[qid] = {"text": text, "sha256": digest_bytes(text.encode())}
        multi_final = PRIOR / "run-v1/luna" / qid / "exact/guide/revision/attempt-1/answer.md"
        reused[qid] = {
            "draft": old["reused"][qid]["draft"],
            "control_final": old["reused"][qid]["control_final"],
            "multi_final": record(multi_final),
        }
    rotations = (
        {"Candidate A": "control", "Candidate B": "multi_entry", "Candidate C": "isolated"},
        {"Candidate A": "multi_entry", "Candidate B": "isolated", "Candidate C": "control"},
        {"Candidate A": "isolated", "Candidate B": "control", "Candidate C": "multi_entry"},
    )
    frozen = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "authorization": "User authorized a singular-call, per-question isolated-context rerun.",
        "candidate": old["candidate"],
        "judge": old["judge"],
        "questions": old["questions"],
        "required_items": old["required_items"],
        "critical_guards": old["critical_guards"],
        "authority": old["authority"],
        "prompts": old["prompts"],
        "control_verifier": old["control_verifier"],
        "guides": guides,
        "isolated_verifiers": treatments,
        "isolation_spec": record(HERE / "context-isolation-spec-v1.json"),
        "reused": reused,
        "conditions": ["control", "multi_entry", "isolated"],
        "schedule": {qid: rotations[i % 3] for i, qid in enumerate(QUESTIONS)},
        "expected_calls": {"candidate_successes": 10, "judge_successes": 5, "total_successes": 15},
        "client_isolation": "new model client for every logical candidate call; Sol uses one ephemeral process per question",
        "exclusions": ["statement_a", "statement_b", "vall", "gemini", "runtime_routing", "repetitions", "application_changes"],
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2) + "\n")
    print(json.dumps({"status": "FROZEN", "questions": 5, "planned_calls": 15}, indent=2))


if __name__ == "__main__":
    main()
