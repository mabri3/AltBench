"""Fail-closed checks for the one-account F(ii) guide repair probe."""
from __future__ import annotations

import importlib.util
import inspect
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/fcra-wave-1c-isolated-question-guide-v2"

spec = importlib.util.spec_from_file_location("repair_runner", HERE / "run_repair_v1.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load repair runner")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
base = runner.base


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    prior = json.loads((PRIOR / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("manifest not frozen")
    if (HERE / "run-v1").exists() or (HERE / "candidate-manifest-luna-v1.jsonl").exists() or (HERE / "judge-manifest-luna-v1.jsonl").exists():
        raise RuntimeError("run outputs already exist")
    if frozen["candidate"] != {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}:
        raise RuntimeError("candidate mismatch")
    if frozen["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge mismatch")
    if frozen["expected_calls"] != {"candidate_successes": 2, "judge_successes": 1, "total_successes": 3}:
        raise RuntimeError("call-count mismatch")
    if frozen["questions"][runner.QID] != prior["questions"][runner.QID]:
        raise RuntimeError("question parity mismatch")
    if frozen["required_items"][runner.QID] != prior["required_items"][runner.QID] or frozen["critical_guards"][runner.QID] != prior["critical_guards"][runner.QID]:
        raise RuntimeError("evaluation parity mismatch")
    if any(frozen["packets"][runner.QID][key] != prior["packets"][runner.QID][key] for key in ("path", "sha256")):
        raise RuntimeError("packet parity mismatch")
    if any(any(frozen["prompts"][name][key] != prior["prompts"][name][key] for key in ("path", "sha256")) for name in frozen["prompts"]) or frozen["control_verifier"] != prior["control_verifier"]:
        raise RuntimeError("prompt parity mismatch")
    for record in [*frozen["prompts"].values(), frozen["packets"][runner.QID], frozen["old_guide"], frozen["repaired_guide"], *frozen["reused"].values()]:
        runner.read_record(record)
    prior_rows = [json.loads(line) for line in (PRIOR / "candidate-manifest-luna-v1.jsonl").read_text().splitlines() if line.strip()]
    prior_answers = {row["cell_key"]: row for row in prior_rows if row.get("status") == "answered"}
    expected_reused_hashes = {
        "draft": prior_answers[f"luna:{runner.QID}:draft"]["answer_sha256"],
        "control_final": prior_answers[f"luna:{runner.QID}:exact:control:revision"]["answer_sha256"],
        "old_guide_final": prior_answers[f"luna:{runner.QID}:exact:isolated:revision"]["answer_sha256"],
    }
    if any(frozen["reused"][name]["sha256"] != digest for name, digest in expected_reused_hashes.items()):
        raise RuntimeError("stored comparator parity mismatch")
    old_guide = runner.read_record(frozen["old_guide"])
    repaired_guide = runner.read_record(frozen["repaired_guide"])
    marker = "Treat the report"
    if old_guide[old_guide.index(marker):] != repaired_guide[repaired_guide.index(marker):]:
        raise RuntimeError("guide changed outside permissible-purpose instruction")
    if "not 1681b(a)(3)(F)(ii)" not in old_guide or "under both" not in repaired_guide:
        raise RuntimeError("expected guide correction missing")
    for required in ("1681b(a)(3)(A)", "1681b(a)(3)(F)(ii)", "1681a(k)(1)(B)(iv)"):
        if required not in repaired_guide:
            raise RuntimeError(f"repaired guide missing {required}")
    expected_verifier = frozen["control_verifier"]["text"].rstrip() + "\n\nQUESTION-SCOPED VERIFIER GUIDE\n" + repaired_guide.rstrip() + "\n"
    if expected_verifier != frozen["repaired_verifier"]["text"] or base.text_digest(expected_verifier) != frozen["repaired_verifier"]["sha256"]:
        raise RuntimeError("resolved verifier mismatch")
    packet = runner.read_record(frozen["packets"][runner.QID])
    required_source_text = (
        "in connection with a credit transaction involving the consumer on whom the information is to be furnished and involving the extension of credit to, or review or collection of an account of, the consumer",
        "to review an account to determine whether the consumer continues to meet the terms of the account",
        "in connection with a review of an account under section 1681b(a)(3)(F)(ii)",
    )
    if any(text not in packet for text in required_source_text):
        raise RuntimeError("operative account source coverage missing")
    draft = runner.read_record(frozen["reused"]["draft"])
    verifier_messages = runner.verifier_messages(frozen, draft)
    revision_messages = runner.clean.revision_messages(frozen, runner.QID, draft, "ACCOUNT VERIFIER SENTINEL")
    answers = {condition: "ACCOUNT ANSWER SENTINEL" for condition in runner.CONDITIONS}
    judge = runner.judge_prompt(frozen, frozen["schedule"]["label_map"], answers)
    joined = "\n".join(m["content"] for m in verifier_messages + revision_messages) + "\n" + judge
    foreign = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01", "$38,000", "$30,000", "$10,000", "overdraft", "debt-to-income")
    if any(token.casefold() in joined.casefold() for token in foreign):
        raise RuntimeError("foreign question context detected")
    if set(frozen["schedule"]["label_map"].values()) != set(runner.CONDITIONS):
        raise RuntimeError("judge map mismatch")
    schema = runner.judge_schema(frozen)
    if set(schema["properties"]["candidates"]["required"]) != set(runner.LABELS) or schema["properties"]["ranking"]["minItems"] != 3:
        raise RuntimeError("judge schema mismatch")
    source = inspect.getsource(runner.run_candidates)
    if source.count("base.build_model_client") != 2:
        raise RuntimeError("new-client-per-logical-call check failed")
    print(json.dumps({"status": "PASS", "question": runner.QID, "packet_parity": True, "prompt_parity": True, "stored_comparator_parity": True, "guide_change_bounded": True, "question_isolated": True, "new_client_per_logical_call": True, "planned_luna_calls": 2, "planned_sol_calls": 1}, indent=2))


if __name__ == "__main__":
    main()
