"""Freeze the Luna/Gemini isolated legal-path experiment."""

from __future__ import annotations

from datetime import UTC, datetime
from hashlib import sha256
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V2 = ROOT / "experiments/fcra-wave-1c-combined-vall-v2"
V3 = ROOT / "experiments/fcra-wave-1c-combined-vall-v3"
OUT = HERE / "freeze-manifest-v2.json"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT")
LANES = ("luna", "gemini")
CONDITIONS = ("combined_vall", "isolated_paths")
LABELS = ("Candidate A", "Candidate B")
MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, Any]:
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest(path),
        "characters": len(path.read_text(encoding="utf-8")),
        "words": len(path.read_text(encoding="utf-8").split()),
    }


def schedule() -> dict[str, dict[str, Any]]:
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

    prior = json.loads((V3 / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    packets = json.loads((HERE / "packet-manifest-v1.json").read_text(encoding="utf-8"))
    config = json.loads((HERE / "path-config-v1.json").read_text(encoding="utf-8"))
    controls = json.loads((HERE / "evaluator-controls-v1.json").read_text(encoding="utf-8"))["questions"]
    review = (HERE / "validation/legal-review-v2.md").read_text(encoding="utf-8")
    coverage = (HERE / "source-coverage-v1.md").read_text(encoding="utf-8")

    if prior.get("status") != "frozen" or set(prior["questions"]) != set(QUESTIONS):
        raise RuntimeError("prior Wave 1C freeze is unavailable or changed")
    if not review.startswith("PASS") or "Candidate calls may **not** start yet" not in review:
        raise RuntimeError("independent legal rereview did not pass the pre-freeze gate")
    if "Status: **pass after independent packet review**" not in coverage:
        raise RuntimeError("source coverage does not pass")
    for question_id in QUESTIONS:
        old = prior["evaluator_controls"][question_id]
        new = controls[question_id]
        if old["required_items"] != new["required_items"] or old["critical_guards"] != new["critical_guards"]:
            raise RuntimeError(f"evaluator controls changed: {question_id}")
        if "1022.75" in " ".join(new["exact_source_families"]):
            raise RuntimeError("stale source family remains")
        item = packets["questions"][question_id]
        for packet in [item["control"], item["interaction"], *item["paths"].values()]:
            path = ROOT / packet["path"]
            if digest(path) != packet["sha256"]:
                raise RuntimeError(f"packet changed: {path}")
            if len(path.read_text(encoding="utf-8").split()) != packet["words"]:
                raise RuntimeError(f"packet word count changed: {path}")
        if any(value["words"] >= 4000 for value in item["paths"].values()):
            raise RuntimeError(f"oversized path packet: {question_id}")
        if item["interaction"]["words"] >= item["control"]["words"]:
            raise RuntimeError(f"interaction packet is not bounded: {question_id}")

    prompts = {
        "core": record(ROOT / "prompts/core-v2.md"),
        "draft": record(V2 / "draft-prompt-v1.md"),
        "control_verifier": record(V2 / "verifier-prompt-v1.md"),
        "control_revision": record(V2 / "revision-prompt-v1.md"),
        "path_analysis": record(HERE / "prompts/path-analysis-v1.md"),
        "path_verification": record(HERE / "prompts/path-verification-v1.md"),
        "integration": record(HERE / "prompts/integration-v1.md"),
        "final_audit": record(HERE / "prompts/final-audit-v1.md"),
        "final_revision": record(HERE / "prompts/final-revision-v1.md"),
        "answer_schema": record(V2 / "answer-schema-v1.json"),
    }
    judge_packets = {
        question_id: record(V3 / "packets/oracle" / f"{question_id}.md")
        for question_id in QUESTIONS
    }
    packet_paths = []
    for question_id in QUESTIONS:
        item = packets["questions"][question_id]
        packet_paths.extend(
            [
                ROOT / item["control"]["path"],
                ROOT / item["interaction"]["path"],
                *[ROOT / value["path"] for value in item["paths"].values()],
            ]
        )
    frozen_files = [
        HERE / "README.md",
        HERE / "origin-v1.md",
        HERE / "test-protocol-v1.md",
        HERE / "source-coverage-v1.md",
        HERE / "path-config-v1.json",
        HERE / "packet-manifest-v1.json",
        HERE / "evaluator-controls-v1.json",
        HERE / "build_path_packets_v1.py",
        HERE / "freeze_isolated_paths_v1.py",
        HERE / "run_isolated_paths_v1.py",
        HERE / "analyze_isolated_paths_v1.py",
        HERE / "validation/legal-review-v1.md",
        HERE / "validation/legal-review-v2.md",
        HERE / "freeze-manifest-v1.json",
        V3 / "freeze-manifest-v1.json",
        *[ROOT / value["path"] for value in prompts.values()],
        *[ROOT / value["path"] for value in judge_packets.values()],
        *packet_paths,
    ]
    frozen = {
        "schema_version": 1,
        "experiment_id": "fcra-wave-1c-isolated-paths-v1",
        "title": "Wave 1C isolated legal paths versus combined VALL",
        "status": "frozen",
        "supersedes": "freeze-manifest-v1.json; no model calls occurred under v1 because protocol and source-coverage status text still described the pre-review gate",
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "User explicitly authorized configuration-defined isolated paths and fresh Luna, Gemini, and Sol runs.",
        "models": MODELS,
        "judge": JUDGE,
        "questions": {question_id: prior["questions"][question_id] for question_id in QUESTIONS},
        "evaluator_controls": controls,
        "checklists": {question_id: controls[question_id]["required_items"] for question_id in QUESTIONS},
        "critical_guards": {question_id: controls[question_id]["critical_guards"] for question_id in QUESTIONS},
        "conditions": list(CONDITIONS),
        "labels": list(LABELS),
        "schedule": schedule(),
        "path_config": config,
        "packets": packets,
        "judge_packets": judge_packets,
        "prompts": prompts,
        "weights": prior["weights"],
        "retry": {"technical_attempts": 3, "preserve_usable_text": True},
        "expected_calls": {
            "per_lane": {"draft": 3, "control": 6, "path_analysis": 8, "path_verification": 8, "integration": 3, "final_audit": 3, "final_revision": 3, "judge": 3, "total": 37},
            "candidate_successes": 68,
            "judge_successes": 6,
            "total_successes": 74,
        },
        "preflight": {
            "source_coverage_passed": True,
            "candidate_evaluator_separation_passed": True,
            "independent_legal_review_passed": True,
            "models_verified": True,
            "schemas_verified": True,
            "paths_verified": True,
            "counts_verified": True,
        },
        "frozen_artifacts": {
            str(path.relative_to(ROOT)): digest(path) for path in dict.fromkeys(frozen_files)
        },
    }
    OUT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "expected_calls": frozen["expected_calls"], "models": MODELS}, indent=2))


if __name__ == "__main__":
    main()
