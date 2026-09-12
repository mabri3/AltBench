#!/usr/bin/env python3
"""Create and freeze this experiment's local inputs without model calls."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
QUESTIONS = ROOT / "experiments/fcra-wave-1c-isolated-paths-v1/questions-v1.md"
CONTROLS = ROOT / "experiments/fcra-wave-1c-isolated-paths-v1/evaluator-controls-v1.json"
WAVE_FREEZE = ROOT / "experiments/fcra-wave-1c-combined-vall-v3/freeze-manifest-v1.json"
ORACLE_DIR = ROOT / "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle"
IDS = ["W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT"]

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def parse_questions(text: str) -> dict:
    out = {}
    for i, qid in enumerate(IDS):
        start = text.index(f"## {qid}")
        end = text.find("\n## ", start + 4)
        block = text[start:] if end < 0 else text[start:end]
        q = re.search(r"### Question\n\n(.*?)\n\n### Fixed facts", block, re.S).group(1).strip()
        facts_text = re.search(r"### Fixed facts\n\n(.*?)(?:\n\n## |\Z)", block, re.S).group(1)
        facts = [x[2:].strip() for x in facts_text.splitlines() if x.startswith("- ")]
        out[qid] = {"id": qid, "question": q, "fixed_facts": facts}
    return out

def source_metadata(packet: str) -> list[dict]:
    rows = []
    for line in packet.splitlines():
        if line.startswith("Source: "):
            value = line[len("Source: "):]
            m = re.match(r"(.+?) lines (.+)$", value)
            rows.append({"source": m.group(1), "locator": m.group(2) if m else "", "kind": "official"})
        elif line.startswith("Authority unit "):
            rows.append({"authority_unit": line.split(":", 1)[0].replace("Authority unit ", ""), "citation": line.split(":", 1)[1].strip(), "kind": "official"})
    return rows

def main() -> None:
    questions = parse_questions(QUESTIONS.read_text(encoding="utf-8"))
    controls = json.loads(CONTROLS.read_text(encoding="utf-8"))
    wave = json.loads(WAVE_FREEZE.read_text(encoding="utf-8"))
    assert set(questions) == set(IDS)
    assert all(qid in wave["questions"] for qid in IDS)
    for qid in IDS:
        assert questions[qid]["question"] == wave["questions"][qid]["question"], qid
        assert questions[qid]["fixed_facts"] == wave["questions"][qid]["facts"], qid
    write(HERE / "inputs/questions-v1.json", questions)
    write(HERE / "inputs/evaluator-controls-v1.json", controls)
    for qid in IDS:
        packet = ORACLE_DIR / f"{qid}.md"
        out = HERE / "inputs" / qid
        out.mkdir(parents=True, exist_ok=True)
        (out / "oracle-authority.md").write_text(packet.read_text(encoding="utf-8"), encoding="utf-8")
        write(out / "source-hierarchy.json", source_metadata(packet.read_text(encoding="utf-8")))
    artifacts = {}
    for path in sorted(HERE.rglob("*")):
        if path.is_file() and path.name not in {"freeze-manifest-v1.json", "preflight-v1.json"}:
            artifacts[str(path.relative_to(ROOT))] = sha(path)
    manifest = {
        "schema_version": 1,
        "experiment_id": HERE.name,
        "title": "Wave 1C Oracle Source Graph Applicability Probe",
        "status": "frozen",
        "authorization": "User authorized design, freeze, run, and analysis after preflight; no application or prior-artifact changes.",
        "questions": IDS,
        "graph_builder": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"},
        "graph_auditor": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"},
        "intermediate_control": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"},
        "intermediate_treatment": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"},
        "final": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "weights": {"legal_accuracy": 0.30, "material_issue_coverage": 0.25, "practical_usefulness": 0.20, "source_support": 0.15, "communication_quality": 0.10},
        "expected_calls": {"graph_builders": 3, "graph_auditors": 3, "control_analyses": 3, "treatment_ledgers": 3, "finals": 6, "judges": 3, "total": 21},
        "label_map": {qid: {"Candidate A": ("treatment" if i % 2 == 0 else "control"), "Candidate B": ("control" if i % 2 == 0 else "treatment")} for i, qid in enumerate(IDS)},
        "max_graph_versions_per_question": 3,
        "frozen_artifacts": artifacts,
    }
    write(HERE / "freeze-manifest-v1.json", manifest)
    preflight = {"status": "ready for no-call preflight", "source_gate": "pending", "evaluator_gate": "pending", "schema_gate": "pending", "model_gate": "pending", "leakage_gate": "pending"}
    write(HERE / "preflight-v1.json", preflight)
    (HERE / "run-log-v1.md").write_text("# Run log, Version 1\n\nStatus: **ready for no-call preflight**\n\nPreparation completed without model calls.\n", encoding="utf-8")
    print(json.dumps({"status": "prepared", "questions": IDS, "expected_calls": 21}, indent=2))

if __name__ == "__main__":
    main()
