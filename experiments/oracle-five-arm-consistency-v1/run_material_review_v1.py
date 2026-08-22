"""Run an independent neutral-directory legal-material review before freeze."""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile
import time


REPO = Path(__file__).resolve().parents[2]
ROOT = Path(__file__).resolve().parent
PREFLIGHT = ROOT / "preflight" / "independent-material-review-v1"
QUESTIONS = tuple(f"RB-{number:02d}" for number in range(6, 11))


def digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


def schema() -> dict[str, object]:
    finding = {
        "type": "object",
        "properties": {
            "severity": {"type": "string", "enum": ["material", "minor"]},
            "file": {"type": "string"},
            "issue": {"type": "string"},
            "authority": {"type": "string"},
            "required_change": {"type": "string"},
        },
        "required": ["severity", "file", "issue", "authority", "required_change"],
        "additionalProperties": False,
    }
    coverage = {
        "type": "object",
        "properties": {
            "question": {"type": "string", "enum": list(QUESTIONS)},
            "oracle_complete": {"type": "boolean"},
            "aid_conflict_free": {"type": "boolean"},
            "current_rule_applied": {"type": "boolean"},
            "answerable_now": {"type": "boolean"},
            "explanation": {"type": "string"},
        },
        "required": [
            "question",
            "oracle_complete",
            "aid_conflict_free",
            "current_rule_applied",
            "answerable_now",
            "explanation",
        ],
        "additionalProperties": False,
    }
    return {
        "type": "object",
        "properties": {
            "status": {"type": "string", "enum": ["pass", "repair_required"]},
            "coverage": {"type": "array", "items": coverage, "minItems": 5, "maxItems": 5},
            "findings": {"type": "array", "items": finding},
            "summary": {"type": "string"},
        },
        "required": ["status", "coverage", "findings", "summary"],
        "additionalProperties": False,
    }


def section(label: str, path: Path) -> str:
    return f"\n\n===== {label}: {path.name} =====\n{path.read_text(encoding='utf-8')}"


def build_prompt() -> str:
    parts = [
        """You are an independent legal-material reviewer. No candidate answers exist yet. Review this proposed Regulation B experiment before any candidate call.

Use the supplied current CFPB text as controlling authority. You may search only official primary sources when a current-status check is necessary. Review every one of the 40 private items, all critical guards, all exact oracle excerpts, and every aid statement. Look for missing operative text, definitions, exceptions, wrong triggers, old law, false precision, internal conflicts, reopened fixed facts, answer-key leakage, or wording likely to cause a wrong answer.

The current fetched § 1002.6(a) says the Act does not provide that the effects test applies and limits facially neutral proxy treatment to criteria designed or applied with protected-basis intent. Apply that current text exactly. Do not import a superseded effects-test formulation. Also distinguish a legal requirement from a prudent product control.

Each oracle packet must independently cover every scored item and critical guard for its question. The question must be answerable now from fixed facts. The rules, synthetic casebook, and playbook are non-authority teaching aids. Analogies are expected, but they may not contain private item IDs, grading language, or the exact scored matter facts.

Return repair_required for any material legal, coverage, answerability, current-law, separation, conflict, or leakage problem. Record minor findings even if status is pass. Model availability, schema probes, hashes, and call counts are separate later gates."""
    ]
    for name in ("1002.2.txt", "1002.4.txt", "1002.6.txt", "1002.9.txt"):
        parts.append(section(f"CLEAN CURRENT CFPB SOURCE {name}", ROOT / "sources-v1" / "clean" / name))
    for question in QUESTIONS:
        parts.append(section(f"ORACLE AUTHORITY {question}", ROOT / "sources-v1" / "oracle" / f"{question}.txt"))
    for name in (
        "questions-v1.md",
        "evaluator-controls-v1.md",
        "source-coverage-v1.md",
        "rules-v1.md",
        "casebook-v1.md",
        "playbook-v1.md",
        "verifier-topics-v1.md",
        "draft-prompt-v1.md",
        "verifier-prompt-v1.md",
        "revision-prompt-v1.md",
        "audit-instructions-v1.md",
    ):
        parts.append(section("EXPERIMENT MATERIAL", ROOT / name))
    return "".join(parts)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--attempt", type=int, required=True)
    args = parser.parse_args()
    if args.attempt < 1:
        raise SystemExit("attempt must be positive")
    attempt_dir = PREFLIGHT / f"attempt-{args.attempt}"
    attempt_dir.mkdir(parents=True, exist_ok=False)
    prompt = build_prompt()
    schema_value = schema()
    prompt_path = attempt_dir / "input.txt"
    schema_path = attempt_dir / "schema.json"
    output_path = attempt_dir / "output.json"
    prompt_path.write_text(prompt, encoding="utf-8")
    schema_path.write_text(json.dumps(schema_value, indent=2) + "\n", encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="altbench-material-review-") as temporary:
        command = [
            "codex",
            "--search",
            "exec",
            "--model",
            "gpt-5.6-sol",
            "-c",
            'model_reasoning_effort="medium"',
            "--ephemeral",
            "--skip-git-repo-check",
            "--sandbox",
            "read-only",
            "--output-schema",
            str(schema_path.resolve()),
            "--output-last-message",
            str(output_path.resolve()),
            "-",
        ]
        began = time.monotonic()
        completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
    (attempt_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
    (attempt_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
    record = {
        "attempt": args.attempt,
        "model": "gpt-5.6-sol",
        "effort": "medium",
        "neutral_directory": True,
        "prompt_sha256": digest(prompt),
        "schema_sha256": sha256(schema_path.read_bytes()).hexdigest(),
        "returncode": completed.returncode,
        "latency_ms": round((time.monotonic() - began) * 1000, 3),
        "output_exists": output_path.exists(),
    }
    if output_path.exists():
        record["output_sha256"] = sha256(output_path.read_bytes()).hexdigest()
        record["review_status"] = json.loads(output_path.read_text(encoding="utf-8"))["status"]
    (attempt_dir / "result.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(record, indent=2))
    if completed.returncode != 0 or not output_path.exists():
        raise SystemExit(1)


if __name__ == "__main__":
    main()
