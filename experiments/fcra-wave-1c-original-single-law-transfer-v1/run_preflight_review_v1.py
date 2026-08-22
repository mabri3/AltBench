"""Run an isolated two-step source-grounded review of FCRA-AN-01."""
from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "preflight/fcra-an-01-review-v4"


def run_call(name: str, prompt: str, schema: dict) -> dict:
    path = OUT / name
    path.mkdir(parents=True, exist_ok=False)
    schema_path = path / "schema.json"
    output_path = path / "output.json"
    schema_path.write_text(json.dumps(schema, indent=2) + "\n")
    (path / "input.txt").write_text(prompt)
    with tempfile.TemporaryDirectory(prefix="altbench-fcra-review-") as temporary:
        command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
        completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
    (path / "stdout.txt").write_text(completed.stdout)
    (path / "stderr.txt").write_text(completed.stderr)
    if completed.returncode != 0 or not output_path.exists():
        raise RuntimeError(f"review call {name} failed: {completed.returncode}")
    return json.loads(output_path.read_text())


def main() -> None:
    questions = json.loads((HERE / "questions-v1.json").read_text())["questions"]
    controls = json.loads((HERE / "evaluator-controls-v1.json").read_text())
    q = questions["FCRA-AN-01"]
    official = (HERE / "packets/judge/FCRA-AN-01.md").read_text()
    candidate = (HERE / "packets/FCRA-AN-01/fcra.md").read_text()
    map_schema = {
        "type": "object", "additionalProperties": False,
        "properties": {
            "answerable_now": {"type": "boolean"},
            "issues": {"type": "array", "items": {"type": "object", "additionalProperties": False, "properties": {"issue": {"type": "string"}, "controlling_facts": {"type": "array", "items": {"type": "string"}}, "authority": {"type": "array", "items": {"type": "string"}}}, "required": ["issue", "controlling_facts", "authority"]}},
            "path_changing_unknowns": {"type": "array", "items": {"type": "string"}},
            "summary": {"type": "string"}
        }, "required": ["answerable_now", "issues", "path_changing_unknowns", "summary"]
    }
    map_prompt = f"""You are an independent legal-material reviewer. No candidate answer exists. Using only the frozen public question, fixed facts, and supplied official FCRA authority, create a fresh issue map. Decide whether the FCRA-only question is answerable now. Identify any missing fact or source that opens a different duty, exception, or notice path. Do not use outside law or research.\n\nQUESTION\n{q['question']}\n\nFIXED FACTS\n""" + "\n".join(f"- {x}" for x in q["facts"]) + f"\n\nOFFICIAL AUTHORITY\n{official}"
    issue_map = run_call("issue-map", map_prompt, map_schema)
    review_schema = {
        "type": "object", "additionalProperties": False,
        "properties": {
            "status": {"type": "string", "enum": ["pass", "repair_required"]},
            "answerable_now": {"type": "boolean"},
            "source_complete": {"type": "boolean"},
            "candidate_packet_conflict_free": {"type": "boolean"},
            "candidate_evaluator_aligned": {"type": "boolean"},
            "coverage": {"type": "array", "items": {"type": "object", "additionalProperties": False, "properties": {"index": {"type": "integer"}, "supported": {"type": "boolean"}, "authority": {"type": "array", "items": {"type": "string"}}, "explanation": {"type": "string"}}, "required": ["index", "supported", "authority", "explanation"]}},
            "guard_coverage": {"type": "array", "items": {"type": "object", "additionalProperties": False, "properties": {"index": {"type": "integer"}, "supported": {"type": "boolean"}, "explanation": {"type": "string"}}, "required": ["index", "supported", "explanation"]}},
            "findings": {"type": "array", "items": {"type": "object", "additionalProperties": False, "properties": {"severity": {"type": "string", "enum": ["material", "minor"]}, "issue": {"type": "string"}, "required_change": {"type": "string"}}, "required": ["severity", "issue", "required_change"]}},
            "summary": {"type": "string"}
        }, "required": ["status", "answerable_now", "source_complete", "candidate_packet_conflict_free", "candidate_evaluator_aligned", "coverage", "guard_coverage", "findings", "summary"]
    }
    required = "\n".join(f"{i}. {x}" for i, x in enumerate(controls["checklists"]["FCRA-AN-01"], 1))
    guards = "\n".join(f"{i}. {x}" for i, x in enumerate(controls["critical_guards"]["FCRA-AN-01"], 1))
    review_prompt = f"""You are the independent source-grounded reviewer. No candidate answer exists. Use the already completed fresh issue map below. Review the candidate packet against the exact official authority, all private required items, and all guards. Fail for a missing operative rule, definition, exception, limiting cross-reference, unsupported teaching claim, path-changing unknown, leakage of private controls into candidate text, or evaluator requirement unsupported by candidate-visible authority. Do not research or use outside law. Return every required item and guard once in index order.\n\nFRESH ISSUE MAP\n{json.dumps(issue_map, indent=2)}\n\nQUESTION\n{q['question']}\n\nFIXED FACTS\n""" + "\n".join(f"- {x}" for x in q["facts"]) + f"\n\nOFFICIAL AUTHORITY\n{official}\n\nCANDIDATE PACKET\n{candidate}\n\nPRIVATE REQUIRED ITEMS\n{required}\n\nPRIVATE GUARDS\n{guards}"
    review = run_call("full-review", review_prompt, review_schema)
    (OUT / "review-result.json").write_text(json.dumps({"issue_map": issue_map, "review": review}, indent=2) + "\n")
    print(json.dumps(review, indent=2))
    if review["status"] != "pass":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
