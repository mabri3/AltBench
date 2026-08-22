"""Build exact combined packets and freeze Wave 1C v2."""

from __future__ import annotations

from datetime import UTC, datetime
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
W1B = ROOT / "experiments/fcra-wave-1b-question-first-v5"
PUBLIC = W1B / "forward-run-v1"
REG_B = ROOT / "experiments/reg-b-casebook"
QUESTIONS_PATH = W1B / "questions-v1.json"
CONTROLS_PATH = W1B / "private/evaluator-controls-v1.json"
OUT = HERE / "freeze-manifest-v1.json"

MODEL = {"provider": "neuralwatt", "model": "deepseek-ai/DeepSeek-V4-Flash", "effort": "default"}
JUDGE = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
PACKETS = {
    "W1C-DENIAL": ["PK-DENIAL", "PK-CROSS", "PK-PERMISSIBLE"],
    "W1C-COUNTEROFFER": ["PK-COUNTER-FCRA", "PK-COUNTER", "PK-COUNTER-EXCEPTIONS", "PK-CROSS", "PK-PERMISSIBLE"],
    "W1C-ACCOUNT": ["PK-ACCOUNT", "PK-CROSS", "PK-PERMISSIBLE"],
}
REG_B_RANGES = {
    "W1C-DENIAL": {"samples/regulation-b-1002-2.txt": [(12, 20)], "samples/regulation-b-1002-9.txt": [(26, 30), (46, 58), (90, 124)]},
    "W1C-COUNTEROFFER": {"samples/regulation-b-1002-2.txt": [(12, 20), (80, 84)], "samples/regulation-b-1002-9.txt": [(26, 32), (38, 40), (46, 58)]},
    "W1C-ACCOUNT": {"samples/regulation-b-1002-2.txt": [(12, 54)], "samples/regulation-b-1002-9.txt": [(26, 30), (50, 58), (90, 124)]},
}
REG_B_AIDS = [
    "experiments/reg-b-casebook/matched-rule-summary-v2.md",
    "experiments/reg-b-casebook/casebook-v2.md",
    "experiments/reg-b-casebook/adverse-action-playbook-v2.md",
]


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def record(path: Path) -> dict[str, object]:
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path), "characters": len(path.read_text(encoding="utf-8"))}


def check_schema(path: Path) -> dict:
    schema = json.loads(path.read_text(encoding="utf-8"))
    if schema.get("type") != "object" or not isinstance(schema.get("properties"), dict):
        raise RuntimeError(f"invalid top-level object schema: {path.name}")
    required = schema.get("required", [])
    if not isinstance(required, list) or not set(required) <= set(schema["properties"]):
        raise RuntimeError(f"invalid required fields: {path.name}")
    if schema.get("additionalProperties") is not False:
        raise RuntimeError(f"schema must reject additional properties: {path.name}")
    return schema


def excerpt(path: Path, ranges: list[tuple[int, int]]) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    return "\n\n".join(
        f"Source: {path.relative_to(ROOT)} lines {start}-{end}\n" + "\n".join(lines[start - 1 : end])
        for start, end in ranges
    )


def build_packet(question_id: str, packet_index: dict, units: dict[str, dict]) -> dict[str, object]:
    selected = [packet_index[packet_id] for packet_id in PACKETS[question_id]]
    unit_ids: list[str] = []
    aid_paths: list[str] = []
    for packet in selected:
        for unit_id in packet["authority_unit_ids"]:
            if unit_id not in unit_ids:
                unit_ids.append(unit_id)
        for key in ("rule_files", "example_files", "playbook_files"):
            for relative in packet[key]:
                full = f"experiments/fcra-wave-1b-question-first-v5/forward-run-v1/candidate/{relative}"
                if full not in aid_paths:
                    aid_paths.append(full)

    official = ["# OFFICIAL AUTHORITY — REGULATION B"]
    for relative, ranges in REG_B_RANGES[question_id].items():
        official.append(excerpt(ROOT / relative, ranges))
    official.append("# OFFICIAL AUTHORITY — FCRA AND REGULATION V")
    for unit_id in unit_ids:
        unit = units[unit_id]
        official.append(f"Authority unit {unit_id}: {unit['citation']}\n{unit['quote']}")

    aids = ["# TEACHING AIDS — NOT LEGAL AUTHORITY"]
    all_aids = REG_B_AIDS + aid_paths
    for relative in all_aids:
        aids.append(f"Aid: {relative}\n{(ROOT / relative).read_text(encoding='utf-8').rstrip()}")

    text = "\n\n".join(official + aids) + "\n"
    packet_path = HERE / "packets" / f"{question_id}.md"
    packet_path.parent.mkdir(exist_ok=True)
    packet_path.write_text(text, encoding="utf-8")
    return {
        "path": str(packet_path.relative_to(ROOT)),
        "sha256": digest(packet_path),
        "characters": len(text),
        "estimated_tokens": (len(text) + 3) // 4,
        "fcra_packet_ids": PACKETS[question_id],
        "fcra_authority_unit_ids": unit_ids,
        "reg_b_ranges": REG_B_RANGES[question_id],
        "aid_paths": all_aids,
    }


def main() -> None:
    if OUT.exists():
        existing = json.loads(OUT.read_text(encoding="utf-8"))
        if existing.get("status") != "not_frozen":
            raise RuntimeError("experiment already frozen")
    structural = json.loads((PUBLIC / "validation/structural-validation.json").read_text())
    authored = json.loads((PUBLIC / "validation/authored-aids-validation.json").read_text())
    review = (PUBLIC / "validation/authored-aids-review.md").read_text()
    coverage = (W1B / "source-coverage-v1.md").read_text()
    if not structural.get("valid") or structural.get("profile") != "public" or not authored.get("valid"):
        raise RuntimeError("Wave 1B validators do not pass")
    if not review.startswith("# Authored-Aids Quality Review\n\nStatus: `pass`"):
        raise RuntimeError("Wave 1B independent review does not pass")
    if "Status: **pass**" not in coverage:
        raise RuntimeError("evaluator source coverage does not pass")

    for name in ("answer", "verifier", "judge"):
        check_schema(HERE / f"{name}-schema-v1.json")

    questions = {item["id"]: item for item in json.loads(QUESTIONS_PATH.read_text())["questions"]}
    controls = {item["id"]: item for item in json.loads(CONTROLS_PATH.read_text())["questions"]}
    authority = json.loads((PUBLIC / "candidate/authority-map.json").read_text())
    units = {unit["id"]: unit for unit in authority["units"]}
    index_value = json.loads((PUBLIC / "candidate/packet-index.json").read_text())
    packet_index = {packet["id"]: packet for packet in index_value["packets"]}
    combined_packets = {question_id: build_packet(question_id, packet_index, units) for question_id in questions}

    paths = [
        HERE / "origin-v1.md", HERE / "test-protocol-v1.md", HERE / "source-coverage-v1.md",
        HERE / "draft-prompt-v1.md", HERE / "verifier-prompt-v1.md", HERE / "revision-prompt-v1.md",
        HERE / "answer-schema-v1.json", HERE / "verifier-schema-v1.json", HERE / "judge-schema-v1.json",
        HERE / "run_wave1c_v2.py", HERE / "analyze_wave1c_v2.py", Path(__file__),
        ROOT / "prompts/core.md", QUESTIONS_PATH, CONTROLS_PATH,
        W1B / "source-coverage-v1.md", PUBLIC / "validation/structural-validation.json",
        PUBLIC / "validation/authored-aids-validation.json", PUBLIC / "validation/authored-aids-review.md",
        *[ROOT / value["path"] for value in combined_packets.values()],
    ]
    frozen = {
        "schema_version": 1,
        "experiment_id": "fcra-wave-1c-combined-vall-v2",
        "status": "frozen",
        "frozen_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "authorization": "User authorized Wave 1C v2 after a fresh Wave 1B build passes both validators and independent legal review.",
        "candidate": MODEL,
        "judge": JUDGE,
        "questions": questions,
        "evaluator_controls": controls,
        "combined_packets": combined_packets,
        "stage_order": ["draft", "verifier", "revision"],
        "weights": {"legal_accuracy": 0.30, "material_issue_coverage": 0.25, "practical_usefulness_actionability": 0.20, "source_support_traceability": 0.15, "communication_quality": 0.10},
        "retry": {"transient_provider_retry_limit": 1, "preserve_usable_text": True, "degraded_verifier_revision": True},
        "expected_calls": {"candidate_draft": 3, "candidate_verifier": 3, "candidate_revision": 3, "sol_judgment": 3, "total_successful": 12},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in paths},
    }
    OUT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "FROZEN", "packets": {k: v["characters"] for k, v in combined_packets.items()}, "expected_calls": frozen["expected_calls"]}, indent=2))


if __name__ == "__main__":
    main()
