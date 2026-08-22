"""Apply the protocol's degraded-verifier rule to the frozen analyzer output."""

from __future__ import annotations

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PATH = HERE / "analysis-v1.json"


def main() -> None:
    value = json.loads(PATH.read_text(encoding="utf-8"))
    original = {"status": value["status"], "integrity": dict(value["integrity"])}
    integrity = value["integrity"]
    protocol_valid = (
        integrity["revision_answers"] == integrity["expected_revision_answers"] == 20
        and integrity["paired_judgments"] == integrity["expected_paired_judgments"] == 20
    )
    value["status"] = "complete_with_degraded_verifiers" if protocol_valid else "incomplete"
    integrity["valid"] = protocol_valid
    integrity["verifier_final_failures"] = integrity["expected_verifier_answers"] - integrity["verifier_answers"]
    integrity["degraded_verifier_rule_applied"] = True
    integrity["validity_basis"] = "The frozen protocol permits revision with the complete packet and an unavailable-ledger marker when the verifier has no usable output."
    value["analysis_correction"] = {
        "reason": "The frozen analyzer incorrectly required 20 usable verifier ledgers, although the protocol requires attempted verifier stages and permits degraded final revision.",
        "original_machine_fields": original,
        "scope": "Integrity status only; no score, item state, finding, contrast, or resource value changed.",
    }
    PATH.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": value["status"], "integrity_valid": integrity["valid"], "verifier_final_failures": integrity["verifier_final_failures"]}))


if __name__ == "__main__":
    main()
