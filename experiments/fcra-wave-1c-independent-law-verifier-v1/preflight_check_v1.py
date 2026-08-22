"""Fail-closed preflight for the frozen Statement A experiment."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
V3 = ROOT / "experiments/fcra-wave-1c-combined-vall-v3"


def hash_json(value: object) -> str:
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    old_frozen = json.loads((V3 / "freeze-manifest-v1.json").read_text())
    if frozen["status"] != "frozen":
        raise RuntimeError("experiment is not frozen")
    if frozen["candidate"] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}:
        raise RuntimeError("candidate identity changed")
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge identity changed")
    if frozen["expected_calls"] != {"combined_treatment": 6, "single_law": 10, "judges": 5, "total": 21}:
        raise RuntimeError("expected call count is not 21")
    if set(frozen["schedule"]) != set(frozen["questions"]):
        raise RuntimeError("schedule/question mismatch")
    for mapping in frozen["schedule"].values():
        if set(mapping) != {"Candidate A", "Candidate B"} or set(mapping.values()) != {"control", "statement_a"}:
            raise RuntimeError("invalid blind label map")
    statement = frozen["statement_a"]
    control = frozen["control_verifier"]["text"]
    treatment = frozen["treatment_verifier"]["text"]
    if treatment != control.rstrip() + "\n\n" + statement + "\n":
        raise RuntimeError("verifier prompts differ by more than Statement A")
    for qid, item in frozen["authority"].items():
        path = ROOT / item["path"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
            raise RuntimeError(f"authority changed: {qid}")
    spec = importlib.util.spec_from_file_location("wave1c_v3", V3 / "run_wave1c_v3.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load prior runner")
    prior = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prior)
    for qid in ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT"):
        base = V3 / "run-v1/luna" / qid
        draft = (base / "draft/attempt-1/answer.md").read_text()
        ledger = (base / "oracle/V/verifier/attempt-1/answer.md").read_text()
        expected_v = json.loads((base / "oracle/V/verifier/attempt-1/messages.json").read_text())
        expected_r = json.loads((base / "oracle/V/revision/attempt-1/messages.json").read_text())
        actual_v = prior.verifier_messages(old_frozen, qid, "oracle", "V", draft)
        actual_r = prior.revision_messages(old_frozen, qid, "oracle", "V", draft, ledger)
        if hash_json(actual_v) != hash_json(expected_v):
            raise RuntimeError(f"stored control verifier parity failed: {qid}")
        if hash_json(actual_r) != hash_json(expected_r):
            raise RuntimeError(f"stored control revision parity failed: {qid}")
        for name in ("draft", "final", "verifier_messages", "revision_messages"):
            record = frozen["stored_combined_controls"][qid][name]
            if hashlib.sha256((ROOT / record["path"]).read_bytes()).hexdigest() != record["sha256"]:
                raise RuntimeError(f"stored control artifact changed: {qid}:{name}")
    if any((HERE / name).exists() for name in ("candidate-manifest-luna-v1.jsonl", "judge-manifest-luna-v1.jsonl")):
        raise RuntimeError("run outputs already exist")
    print(json.dumps({"status": "PASS", "source_coverage": True, "authority_parity": True, "stored_control_parity": True, "verifier_diff": "Statement A only", "revision_template_parity": True, "balanced_labels": True, "planned_successful_calls": 21}, indent=2))


if __name__ == "__main__":
    main()
