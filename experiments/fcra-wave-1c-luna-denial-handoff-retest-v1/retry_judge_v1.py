"""Retry the blind judge after removing one unsupported JSON Schema keyword."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import tempfile
import time


HERE = Path(__file__).resolve().parent
ATTEMPT_1 = HERE / "run-v1/judge/W1C-DENIAL/attempt-1"
ATTEMPT_2 = HERE / "run-v1/judge/W1C-DENIAL/attempt-2"
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}
MAPPING = {
    "Candidate A": "repaired_93_5",
    "Candidate B": "current_82_2",
    "Candidate C": "retest",
}


def main() -> None:
    prompt = (ATTEMPT_1 / "input.txt").read_text(encoding="utf-8")
    schema = json.loads((ATTEMPT_1 / "schema.json").read_text(encoding="utf-8"))
    schema["properties"]["ranking"].pop("uniqueItems", None)
    ATTEMPT_2.mkdir(parents=True, exist_ok=False)
    schema_path = ATTEMPT_2 / "schema.json"
    output_path = ATTEMPT_2 / "output.json"
    schema_path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    (ATTEMPT_2 / "input.txt").write_text(prompt, encoding="utf-8")
    command = [
        "codex", "exec", "--model", "gpt-5.6-sol",
        "-c", 'model_reasoning_effort="medium"', "--ephemeral",
        "--skip-git-repo-check", "--sandbox", "read-only",
        "--output-schema", str(schema_path.resolve()),
        "--output-last-message", str(output_path.resolve()), "-",
    ]
    began = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="altbench-denial-retest-judge-") as temporary:
        completed = subprocess.run(
            command, input=prompt, text=True, capture_output=True, cwd=temporary
        )
    (ATTEMPT_2 / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
    (ATTEMPT_2 / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
    if completed.returncode != 0 or not output_path.exists():
        raise RuntimeError(f"judge retry failed: {completed.returncode}")
    raw = json.loads(output_path.read_text(encoding="utf-8"))
    if set(raw["ranking"]) != set(MAPPING):
        raise RuntimeError("judge ranking does not contain every blind label once")
    profiles = {}
    for label, name in MAPPING.items():
        value = raw["candidates"][label]
        value["aggregate"] = round(
            sum(value["dimensions"][key]["score"] * weight for key, weight in WEIGHTS.items()),
            3,
        )
        profiles[name] = value
    normalized = {
        "question_id": "W1C-DENIAL",
        "mapping": MAPPING,
        "profiles": profiles,
        "preference": "tie" if raw["preference"] == "tie" else MAPPING[raw["preference"]],
        "ranking": [MAPPING[label] for label in raw["ranking"]],
        "comparison": raw["comparison"],
        "latency_ms": round((time.monotonic() - began) * 1000, 3),
        "technical_retry": "Removed unsupported uniqueItems from ranking schema; prompt and mapping unchanged.",
    }
    (ATTEMPT_2 / "normalized.json").write_text(
        json.dumps(normalized, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "preference": normalized["preference"],
        "scores": {key: value["aggregate"] for key, value in profiles.items()},
    }))


if __name__ == "__main__":
    main()
