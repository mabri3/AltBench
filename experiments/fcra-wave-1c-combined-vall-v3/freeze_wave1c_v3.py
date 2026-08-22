"""Freeze the Luna/Gemini oracle V versus VALL Wave 1C replication."""

from __future__ import annotations

from datetime import UTC, datetime
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V2 = ROOT / "experiments/fcra-wave-1c-combined-vall-v2"
W1B = ROOT / "experiments/fcra-wave-1b-question-first-v5"
PUBLIC = W1B / "forward-run-v1"
OUT = HERE / "freeze-manifest-v1.json"
MARKER = "# TEACHING AIDS — NOT LEGAL AUTHORITY"

MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {
        "provider": "antigravity",
        "model": "gemini-3.7-flash-medium",
        "effort": "medium",
    },
}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT")
CONDITIONS = ("oracle:V", "oracle:VALL")
LABELS = ("Candidate A", "Candidate B")


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, object]:
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(path.read_text(encoding="utf-8")),
    }


def build_authority_packet(question_id: str, vall_path: Path) -> Path:
    text = vall_path.read_text(encoding="utf-8")
    if text.count(MARKER) != 1:
        raise RuntimeError(f"unexpected VALL packet structure: {question_id}")
    official, _ = text.split(MARKER, 1)
    official = official.rstrip() + "\n"
    path = HERE / "packets" / "oracle" / f"{question_id}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(official, encoding="utf-8")
    if MARKER in official or "Aid:" in official:
        raise RuntimeError(f"teaching aid leaked into V packet: {question_id}")
    return path


def schedule() -> dict[str, dict[str, object]]:
    orders = {
        "luna:W1C-DENIAL": CONDITIONS,
        "luna:W1C-COUNTEROFFER": tuple(reversed(CONDITIONS)),
        "luna:W1C-ACCOUNT": CONDITIONS,
        "gemini:W1C-DENIAL": tuple(reversed(CONDITIONS)),
        "gemini:W1C-COUNTEROFFER": CONDITIONS,
        "gemini:W1C-ACCOUNT": tuple(reversed(CONDITIONS)),
    }
    return {
        cell: {
            "condition_order": list(order),
            "label_map": dict(zip(LABELS, order, strict=True)),
        }
        for cell, order in orders.items()
    }


def main() -> None:
    if OUT.exists():
        existing = json.loads(OUT.read_text(encoding="utf-8"))
        if existing.get("status") not in {None, "not_frozen"}:
            raise RuntimeError("experiment is already frozen")

    v2 = json.loads((V2 / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if v2.get("status") != "frozen" or set(v2["questions"]) != set(QUESTIONS):
        raise RuntimeError("Wave 1C v2 freeze is unavailable or changed")
    structural = json.loads((PUBLIC / "validation/structural-validation.json").read_text())
    authored = json.loads((PUBLIC / "validation/authored-aids-validation.json").read_text())
    review = (PUBLIC / "validation/authored-aids-review.md").read_text(encoding="utf-8")
    coverage = (W1B / "source-coverage-v1.md").read_text(encoding="utf-8")
    if not structural.get("valid") or not authored.get("valid"):
        raise RuntimeError("Wave 1B validator regression")
    if not review.startswith("# Authored-Aids Quality Review\n\nStatus: `pass`"):
        raise RuntimeError("Wave 1B independent review does not pass")
    if "Status: **pass**" not in coverage:
        raise RuntimeError("Wave 1B source coverage does not pass")

    arm_packets: dict[str, dict[str, dict[str, object]]] = {}
    for question_id in QUESTIONS:
        vall_meta = v2["combined_packets"][question_id]
        vall_path = ROOT / vall_meta["path"]
        if digest(vall_path) != vall_meta["sha256"]:
            raise RuntimeError(f"v2 packet changed: {question_id}")
        text = vall_path.read_text(encoding="utf-8")
        for forbidden in ("REQUIRED ITEMS", "CRITICAL GUARDS", "evaluator-controls-v1"):
            if forbidden in text:
                raise RuntimeError(f"candidate/evaluator leakage in {question_id}: {forbidden}")
        authority_path = build_authority_packet(question_id, vall_path)
        arm_packets[question_id] = {
            "V": record(authority_path),
            "VALL": record(vall_path),
        }
        if not text.startswith(authority_path.read_text(encoding="utf-8").rstrip()):
            raise RuntimeError(f"V authority is not the VALL official prefix: {question_id}")

    prompts = {
        "core": record(ROOT / "prompts/core.md"),
        "draft": record(V2 / "draft-prompt-v1.md"),
        "verifier": record(V2 / "verifier-prompt-v1.md"),
        "revision": record(V2 / "revision-prompt-v1.md"),
        "answer_schema": record(V2 / "answer-schema-v1.json"),
    }
    controls = {
        question_id: v2["evaluator_controls"][question_id] for question_id in QUESTIONS
    }
    frozen_files = [
        HERE / "README.md",
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "freeze_wave1c_v3.py",
        HERE / "run_wave1c_v3.py",
        HERE / "analyze_wave1c_v3.py",
        V2 / "freeze-manifest-v1.json",
        W1B / "source-coverage-v1.md",
        PUBLIC / "validation/structural-validation.json",
        PUBLIC / "validation/authored-aids-validation.json",
        PUBLIC / "validation/authored-aids-review.md",
        *[ROOT / item["path"] for item in prompts.values()],
        *[
            ROOT / arm_packets[question_id][arm]["path"]
            for question_id in QUESTIONS
            for arm in ("V", "VALL")
        ],
    ]
    frozen = {
        "schema_version": 1,
        "experiment_id": "fcra-wave-1c-combined-vall-v3",
        "title": "Wave 1C v3: Luna and Gemini Oracle V versus VALL",
        "status": "frozen",
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "User directed a fresh Wave 1C run with Luna and Gemini and added the ordinary model-plus-verifier baseline.",
        "models": MODELS,
        "judge": JUDGE,
        "questions": {question_id: v2["questions"][question_id] for question_id in QUESTIONS},
        "evaluator_controls": controls,
        "checklists": {
            question_id: controls[question_id]["required_items"] for question_id in QUESTIONS
        },
        "critical_guards": {
            question_id: controls[question_id]["critical_guards"] for question_id in QUESTIONS
        },
        "arm_packets": arm_packets,
        "conditions": list(CONDITIONS),
        "labels": list(LABELS),
        "schedule": schedule(),
        "prompts": prompts,
        "weights": {
            "legal_accuracy": 0.30,
            "material_issue_coverage": 0.25,
            "practical_usefulness_actionability": 0.20,
            "source_support_traceability": 0.15,
            "communication_quality": 0.10,
        },
        "retry": {"technical_attempts": 3, "preserve_usable_text": True},
        "expected_calls": {
            "per_lane": {"draft": 3, "verifier": 6, "revision": 6, "judge": 3, "total": 18},
            "candidate_successes": 30,
            "judge_successes": 6,
            "total_successes": 36,
        },
        "candidate_packet_paths": sorted(
            {
                arm_packets[question_id][arm]["path"]
                for question_id in QUESTIONS
                for arm in ("V", "VALL")
            }
        ),
        "private_evaluator_paths": [
            "experiments/fcra-wave-1b-question-first-v5/private/evaluator-controls-v1.json",
            "experiments/fcra-wave-1b-question-first-v5/source-coverage-v1.md",
        ],
        "frozen_artifacts": {
            str(path.relative_to(ROOT)): digest(path) for path in dict.fromkeys(frozen_files)
        },
    }
    OUT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "status": "FROZEN",
                "models": MODELS,
                "conditions": CONDITIONS,
                "expected_calls": frozen["expected_calls"],
                "authority_characters": {
                    question_id: arm_packets[question_id]["V"]["characters"]
                    for question_id in QUESTIONS
                },
                "vall_characters": {
                    question_id: arm_packets[question_id]["VALL"]["characters"]
                    for question_id in QUESTIONS
                },
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
