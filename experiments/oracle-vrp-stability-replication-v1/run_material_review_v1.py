"""Run a neutral-directory independent legal-material review."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "preflight" / "independent-material-review-v1"
QUESTIONS = ("RB-21", "RB-22", "RB-23", "RB-24", "RB-25")


def schema() -> dict:
    return {
        "type": "object",
        "properties": {
            "status": {"type": "string", "enum": ["pass", "repair_required"]},
            "coverage": {
                "type": "array",
                "minItems": 5,
                "maxItems": 5,
                "items": {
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
                },
            },
            "findings": {
                "type": "array",
                "items": {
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
                },
            },
            "summary": {"type": "string"},
        },
        "required": ["status", "coverage", "findings", "summary"],
        "additionalProperties": False,
    }


def prompt() -> str:
    intro = """You are an independent legal-material reviewer. No candidate answers exist. Review this Regulation B experiment before calls. The supplied current CFPB text controls. Review all 40 private items, five guards, oracle excerpts, and aid statements. Find missing operative text, definitions, exceptions, wrong triggers, internal conflict, reopened fixed facts, leakage, or wording likely to cause error. Each oracle must independently cover its question, and each question must be answerable now. Rules may summarize governing rules and the casebook may give remote method analogies; those are treatments, not leakage by themselves. Leakage means private item IDs, scoring states, exact scored facts, or question-specific conclusions. Pay special attention to § 1002.15 tester correction and relief, § 1002.5(d)(1)-(2), § 1002.6(b)(5), the earlier-of timing in § 1002.14, and the oral-versus-written paths in § 1002.9(c). Return repair_required for any material legal, coverage, answerability, separation, conflict, or leakage problem. Record minor findings even if pass."""
    files = [
        ROOT / "questions-v1.md",
        ROOT / "evaluator-controls-v1.md",
        ROOT / "source-coverage-v1.md",
        ROOT / "rules-v1.md",
        ROOT / "casebook-v1.md",
        ROOT / "playbook-v1.md",
        ROOT / "verifier-topics-v1.md",
        ROOT / "draft-prompt-v1.md",
        ROOT / "verifier-prompt-v1.md",
        ROOT / "revision-prompt-v1.md",
        ROOT / "audit-instructions-v1.md",
    ]
    files += sorted((ROOT / "sources-v1" / "clean").glob("*.txt"))
    files += sorted((ROOT / "sources-v1" / "oracle").glob("*.txt"))
    return intro + "".join(f"\n\n===== {path} =====\n{path.read_text()}" for path in files)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--attempt", type=int, required=True)
    number = parser.parse_args().attempt
    directory = OUT / f"attempt-{number}"
    directory.mkdir(parents=True, exist_ok=False)
    request = prompt()
    output_schema = schema()
    (directory / "input.txt").write_text(request)
    (directory / "schema.json").write_text(json.dumps(output_schema, indent=2) + "\n")
    with tempfile.TemporaryDirectory(prefix="altbench-vrp2-review-") as temporary:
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
            str((directory / "schema.json").resolve()),
            "--output-last-message",
            str((directory / "output.json").resolve()),
            "-",
        ]
        began = time.monotonic()
        result = subprocess.run(
            command, input=request, text=True, capture_output=True, cwd=temporary
        )
    (directory / "stdout.txt").write_text(result.stdout)
    (directory / "stderr.txt").write_text(result.stderr)
    record = {
        "attempt": number,
        "model": "gpt-5.6-sol",
        "effort": "medium",
        "neutral_directory": True,
        "prompt_sha256": sha256(request.encode()).hexdigest(),
        "returncode": result.returncode,
        "latency_ms": round((time.monotonic() - began) * 1000, 3),
        "output_exists": (directory / "output.json").exists(),
    }
    if (directory / "output.json").exists():
        record["review_status"] = json.loads((directory / "output.json").read_text())["status"]
    (directory / "result.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))
    if result.returncode or not (directory / "output.json").exists():
        raise SystemExit(1)


if __name__ == "__main__":
    main()
