"""Freeze the authorized question-specific verifier guide experiment."""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/fcra-wave-1c-independent-law-verifier-v1"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path), "characters": len(path.read_text(encoding="utf-8"))}


def main() -> None:
    old = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    guide_path = HERE / "question-specific-verifier-guide-v1.md"
    guide = guide_path.read_text(encoding="utf-8")
    control = old["control_verifier"]["text"]
    treatment = control.rstrip() + "\n\n" + guide.rstrip() + "\n"
    reused = {}
    for qid in QUESTIONS[:3]:
        reused[qid] = {"draft": old["stored_combined_controls"][qid]["draft"], "control_final": old["stored_combined_controls"][qid]["final"]}
    for qid in QUESTIONS[3:]:
        run = PRIOR / "run-v1/luna" / qid
        draft = run / "draft/attempt-1/answer.md"
        final = run / "exact/control/revision/attempt-1/answer.md"
        verifier_messages = run / "exact/control/verifier/attempt-1/messages.json"
        revision_messages = run / "exact/control/revision/attempt-1/messages.json"
        for path in (draft, final, verifier_messages, revision_messages):
            if not path.exists():
                raise RuntimeError(f"missing reused artifact: {path}")
        reused[qid] = {"draft": record(draft), "control_final": record(final), "control_verifier_messages": record(verifier_messages), "control_revision_messages": record(revision_messages)}
    frozen = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "authorization": "User directed the question-specific verifier guide experiment after parking Statements A and B.",
        "candidate": old["candidate"],
        "judge": old["judge"],
        "questions": old["questions"],
        "required_items": old["required_items"],
        "critical_guards": old["critical_guards"],
        "authority": old["authority"],
        "prompts": old["prompts"],
        "control_verifier": {"text": control, "sha256": sha256(control.encode()).hexdigest()},
        "guide": record(guide_path),
        "treatment_verifier": {"text": treatment, "sha256": sha256(treatment.encode()).hexdigest()},
        "reused": reused,
        "conditions": ["control", "guide"],
        "schedule": {qid: ({"Candidate A": "control", "Candidate B": "guide"} if i % 2 == 0 else {"Candidate A": "guide", "Candidate B": "control"}) for i, qid in enumerate(QUESTIONS)},
        "expected_calls": {"candidate_successes": 10, "judge_successes": 5, "total_successes": 15},
        "exclusions": ["statement_a", "statement_b", "vall", "gemini", "routing", "repetitions", "application_changes"],
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "questions": list(QUESTIONS), "reused_controls": 5, "planned_calls": 15}, indent=2))


if __name__ == "__main__":
    main()
