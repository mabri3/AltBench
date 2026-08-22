"""Freeze and verify inputs for the authorized Wave 1C Statement A probe."""
from __future__ import annotations

from hashlib import sha256
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V3 = ROOT / "experiments/fcra-wave-1c-combined-vall-v3"
OLD = ROOT / "experiments/fcra-wave-1c-original-single-law-transfer-v1"
QS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")
STATEMENT_A = "Analyze each applicable law independently under its own trigger, definitions, exceptions, timing, and required content. Similar labels do not make the tests interchangeable, and a result under one law does not decide the result under another."

def digest(path: Path) -> str: return sha256(path.read_bytes()).hexdigest()
def record(path: Path) -> dict: return {"path": str(path.relative_to(ROOT)), "sha256": digest(path), "characters": len(path.read_text(encoding="utf-8"))}
def main() -> None:
    v3 = json.loads((V3 / "freeze-manifest-v1.json").read_text())
    single_q = json.loads((OLD / "questions-v1.json").read_text())["questions"]
    controls = json.loads((OLD / "evaluator-controls-v1.json").read_text())
    authority = {
        "W1C-DENIAL": V3 / "packets/oracle/W1C-DENIAL.md",
        "W1C-COUNTEROFFER": V3 / "packets/oracle/W1C-COUNTEROFFER.md",
        "W1C-ACCOUNT": V3 / "packets/oracle/W1C-ACCOUNT.md",
        "RB-02": ROOT / "experiments/answerable-now-verifier-aids-transfer-v1/sources-v1/oracle/RB-02.txt",
        "FCRA-AN-01": OLD / "packets/judge/FCRA-AN-01.md",
    }
    for path in authority.values():
        if not path.exists() or not path.read_text(encoding="utf-8").strip(): raise RuntimeError(f"missing authority: {path}")
    questions = {q: v3["questions"][q] for q in QS[:3]} | {q: single_q[q] for q in QS[3:]}
    required = {q: v3["evaluator_controls"][q]["required_items"] for q in QS[:3]} | {q: controls["checklists"][q] for q in QS[3:]}
    guards = {q: v3["critical_guards"][q] for q in QS[:3]} | {q: controls["critical_guards"][q] for q in QS[3:]}
    stored = {}
    for q in QS[:3]:
        base = V3 / "run-v1/luna" / q
        draft = base / "draft/attempt-1/answer.md"
        final = base / "oracle/V/revision/attempt-1/answer.md"
        verifier = base / "oracle/V/verifier/attempt-1/messages.json"
        revision = base / "oracle/V/revision/attempt-1/messages.json"
        for path in (draft, final, verifier, revision):
            if not path.exists(): raise RuntimeError(f"missing stored control: {path}")
        stored[q] = {"draft": record(draft), "final": record(final), "verifier_messages": record(verifier), "revision_messages": record(revision)}
    prompts = {name: v3["prompts"][name] for name in ("core", "draft", "verifier", "revision", "answer_schema")}
    control_verifier = (ROOT / prompts["verifier"]["path"]).read_text(encoding="utf-8")
    treatment_verifier = control_verifier.rstrip() + "\n\n" + STATEMENT_A + "\n"
    if treatment_verifier.replace(STATEMENT_A, "").rstrip() != control_verifier.rstrip(): raise RuntimeError("verifier diff is not Statement A")
    manifest = {
        "schema_version": 1, "experiment_id": HERE.name, "status": "frozen", "candidate": {"provider":"chatgpt","model":"gpt-5.6-luna","effort":"medium"}, "judge": {"provider":"chatgpt","model":"gpt-5.6-sol","effort":"medium"},
        "questions": questions, "required_items": required, "critical_guards": guards, "authority": {q: record(path) for q,path in authority.items()}, "prompts": prompts,
        "control_verifier": {"text": control_verifier, "sha256": sha256(control_verifier.encode()).hexdigest()}, "treatment_verifier": {"text": treatment_verifier, "sha256": sha256(treatment_verifier.encode()).hexdigest()}, "statement_a": STATEMENT_A,
        "stored_combined_controls": stored, "conditions": ["control", "statement_a"],
        "schedule": {q: {"Candidate A": "control", "Candidate B": "statement_a"} if i % 2 == 0 else {"Candidate A": "statement_a", "Candidate B": "control"} for i,q in enumerate(QS)},
        "expected_calls": {"combined_treatment":6,"single_law":10,"judges":5,"total":21},
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status":"PASS","questions":list(questions),"authority_parity":True,"stored_controls":3,"calls":21}, indent=2))
if __name__ == "__main__": main()
