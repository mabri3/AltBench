"""Generate clean local packets and freeze the full isolated-guide rerun."""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/fcra-wave-1c-question-specific-verifier-guide-v1"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")


def digest(value: bytes) -> str:
    return sha256(value).hexdigest()


def record(path: Path) -> dict:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path.read_bytes()), "characters": len(path.read_text(encoding="utf-8"))}


def main() -> None:
    old = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    packet_dir = HERE / "packets"
    packet_dir.mkdir(exist_ok=True)
    packets = {}
    packet_sources = {}
    corrections = {}
    for qid in QUESTIONS:
        source = ROOT / old["authority"][qid]["path"]
        source_text = source.read_text(encoding="utf-8")
        resolved = source_text
        correction = None
        if qid == "FCRA-AN-01":
            wrong = "# W1C-DENIAL — fcra analysis packet"
            right = "# FCRA-AN-01 — fcra analysis packet"
            if not source_text.startswith(wrong + "\n") or source_text.count(wrong) != 1:
                raise RuntimeError("unexpected FCRA packet source; cannot apply one-line correction")
            resolved = right + source_text[len(wrong):]
            if resolved.splitlines()[1:] != source_text.splitlines()[1:]:
                raise RuntimeError("FCRA correction changed operative text")
            correction = {"line": 1, "old": wrong, "new": right}
        output = packet_dir / f"{qid}.md"
        output.write_text(resolved, encoding="utf-8")
        packets[qid] = record(output)
        packet_sources[qid] = record(source)
        corrections[qid] = correction
    guides = {qid: record(HERE / "guides" / f"{qid}.md") for qid in QUESTIONS}
    control = old["control_verifier"]["text"]
    isolated = {}
    for qid in QUESTIONS:
        guide = (HERE / "guides" / f"{qid}.md").read_text(encoding="utf-8")
        text = control.rstrip() + "\n\nQUESTION-SCOPED VERIFIER GUIDE\n" + guide.rstrip() + "\n"
        isolated[qid] = {"text": text, "sha256": digest(text.encode())}
    schedules = {}
    for index, qid in enumerate(QUESTIONS):
        control_first = index % 2 == 0
        schedules[qid] = {
            "arm_order": ["control", "isolated"] if control_first else ["isolated", "control"],
            "label_map": {"Candidate A": "control", "Candidate B": "isolated"} if control_first else {"Candidate A": "isolated", "Candidate B": "control"},
        }
    frozen = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "status": "frozen",
        "authorization": "User authorized corrected packets and a full five-question clean regeneration.",
        "candidate": old["candidate"],
        "judge": old["judge"],
        "questions": old["questions"],
        "required_items": old["required_items"],
        "critical_guards": old["critical_guards"],
        "packet_sources": packet_sources,
        "packets": packets,
        "packet_corrections": corrections,
        "prompts": old["prompts"],
        "control_verifier": old["control_verifier"],
        "guides": guides,
        "isolated_verifiers": isolated,
        "isolation_spec": record(HERE / "context-isolation-spec-v1.json"),
        "conditions": ["control", "isolated"],
        "schedule": schedules,
        "expected_calls": {"draft_successes": 5, "verifier_successes": 10, "revision_successes": 10, "candidate_successes": 25, "judge_successes": 5, "total_successes": 30},
        "client_isolation": "new model client for every logical candidate call; one ephemeral Sol process per question",
        "reused_candidate_outputs": [],
        "exclusions": ["statement_a", "statement_b", "vall", "gemini", "runtime_routing", "repetitions", "application_changes"],
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(frozen, indent=2) + "\n")
    print(json.dumps({"status": "FROZEN", "packets": 5, "corrected": ["FCRA-AN-01:line-1"], "planned_calls": 30}, indent=2))


if __name__ == "__main__":
    main()
