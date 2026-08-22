"""Run an independent neutral-directory legal and packet review before freeze."""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile
import time


ROOT = Path(__file__).resolve().parent
PREFLIGHT = ROOT / "preflight" / "independent-material-review-v1"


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
            "question": {"type": "string", "enum": [f"RB-0{i}" for i in range(1, 6)]},
            "clean_complete": {"type": "boolean"},
            "oracle_complete": {"type": "boolean"},
            "aid_conflict_free": {"type": "boolean"},
            "explanation": {"type": "string"},
        },
        "required": ["question", "clean_complete", "oracle_complete", "aid_conflict_free", "explanation"],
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
        """You are an independent legal-material reviewer. No candidate answers exist yet. Review the proposed Regulation B experiment materials before any candidate call.

Use the supplied current CFPB regulation text as controlling authority. You may search only official primary sources if a current-status check is necessary. Check each of the 40 private items, each critical guard, and each aid statement. Look for missing authority, a wrong trigger, incomplete procedure, false precision, internal conflict, fixed-fact reopening, answer-key leakage, or sloppy wording likely to change a model answer.

The clean packet must cover every scored item. Each question-specific oracle packet must independently cover every scored item for that question. A practical control may be recommended when it is clearly identified as a control and logically implements a supplied legal duty; do not demand a separate regulation for every operational step.

The rule summary, casebook, and playbook are non-authority teaching aids. They may explain and analogize, but may not contradict the current authority or state withdrawn guidance as current law. The casebook is expected to contain analogies. Similar legal outcomes are not leakage by themselves; private item IDs, grading terms, or exact scored-question facts would be leakage.

Return repair_required if any material legal, coverage, packet-separation, or material-validity problem exists. Return pass when the legal materials themselves are safe to freeze. Model availability, schema probes, hashes, and the final execution freeze are separate later preflight steps and are not part of this review. Record minor findings even when status is pass."""
    ]
    for name in ("1002.2.txt", "1002.9.txt", "1002.12.txt", "appendix-c.txt"):
        parts.append(section(f"CLEAN OFFICIAL AUTHORITY {name}", ROOT / "sources-v1" / "clean" / name))
    for name in ("RB-01.txt", "RB-02.txt", "RB-03.txt", "RB-04.txt", "RB-05.txt"):
        parts.append(section(f"ORACLE AUTHORITY {name}", ROOT / "sources-v1" / "oracle" / name))
    for name in (
        "questions-v1.md",
        "evaluator-controls-v1.md",
        "source-coverage-v1.md",
        "rules-v1.md",
        "casebook-v1.md",
        "playbook-v1.md",
        "verifier-prompt-v1.md",
        "revision-prompt-v1.md",
        "audit-instructions-v1.md",
        "verifier-topics-v1.md",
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
