"""Fail-closed no-call gate for the question-specific guide."""
from __future__ import annotations

from hashlib import sha256
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/fcra-wave-1c-independent-law-verifier-v1"
V3 = ROOT / "experiments/fcra-wave-1c-combined-vall-v3"
QUESTIONS = ("W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT", "RB-02", "FCRA-AN-01")


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


def same_json(left: object, right: object) -> bool:
    encode = lambda value: json.dumps(value, sort_keys=True, ensure_ascii=False).encode()
    return sha256(encode(left)).hexdigest() == sha256(encode(right)).hexdigest()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    prior_frozen = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    if frozen["status"] != "frozen" or frozen["expected_calls"] != {"candidate_successes": 10, "judge_successes": 5, "total_successes": 15}:
        raise RuntimeError("freeze or call count invalid")
    if frozen["candidate"] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"} or frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("model identity changed")
    guide = (ROOT / frozen["guide"]["path"]).read_text()
    expected = frozen["control_verifier"]["text"].rstrip() + "\n\n" + guide.rstrip() + "\n"
    if frozen["treatment_verifier"]["text"] != expected:
        raise RuntimeError("treatment differs by more than guide")
    if "Statement A" in guide or "Statement B" in guide or "VALL" in guide:
        raise RuntimeError("excluded treatment leaked into guide")
    for qid in QUESTIONS:
        authority = ROOT / frozen["authority"][qid]["path"]
        if sha256(authority.read_bytes()).hexdigest() != frozen["authority"][qid]["sha256"]:
            raise RuntimeError(f"authority changed: {qid}")
        for item in frozen["reused"][qid].values():
            path = ROOT / item["path"]
            if sha256(path.read_bytes()).hexdigest() != item["sha256"]:
                raise RuntimeError(f"reused artifact changed: {qid}:{path.name}")
        mapping = frozen["schedule"][qid]
        if set(mapping) != {"Candidate A", "Candidate B"} or set(mapping.values()) != {"control", "guide"}:
            raise RuntimeError(f"label map invalid: {qid}")
    v3 = load_module("guide_v3", V3 / "run_wave1c_v3.py")
    old_v3 = json.loads((V3 / "freeze-manifest-v1.json").read_text())
    for qid in QUESTIONS[:3]:
        base = V3 / "run-v1/luna" / qid
        draft = (base / "draft/attempt-1/answer.md").read_text()
        ledger = (base / "oracle/V/verifier/attempt-1/answer.md").read_text()
        if not same_json(v3.verifier_messages(old_v3, qid, "oracle", "V", draft), json.loads((base / "oracle/V/verifier/attempt-1/messages.json").read_text())):
            raise RuntimeError(f"combined verifier parity failed: {qid}")
        if not same_json(v3.revision_messages(old_v3, qid, "oracle", "V", draft, ledger), json.loads((base / "oracle/V/revision/attempt-1/messages.json").read_text())):
            raise RuntimeError(f"combined revision parity failed: {qid}")
    prior_run = load_module("guide_prior_run", PRIOR / "run_independent_law_v1.py")
    for qid in QUESTIONS[3:]:
        draft = (ROOT / frozen["reused"][qid]["draft"]["path"]).read_text()
        ledger_path = PRIOR / "run-v1/luna" / qid / "exact/control/verifier/attempt-1/answer.md"
        actual_v = prior_run.verifier_messages(prior_frozen, qid, "control", draft)
        actual_r = prior_run.revision_messages(prior_frozen, qid, draft, ledger_path.read_text())
        expected_v = json.loads((ROOT / frozen["reused"][qid]["control_verifier_messages"]["path"]).read_text())
        expected_r = json.loads((ROOT / frozen["reused"][qid]["control_revision_messages"]["path"]).read_text())
        if not same_json(actual_v, expected_v) or not same_json(actual_r, expected_r):
            raise RuntimeError(f"single-law control parity failed: {qid}")
    if any((HERE / name).exists() for name in ("candidate-manifest-luna-v1.jsonl", "judge-manifest-luna-v1.jsonl")):
        raise RuntimeError("run outputs already exist")
    print(json.dumps({"status": "PASS", "source_coverage": True, "candidate_judge_authority_parity": True, "stored_control_parity": True, "treatment_diff": "guide only", "revision_template_parity": True, "balanced_labels": True, "planned_successful_calls": 15}, indent=2))


if __name__ == "__main__":
    main()
