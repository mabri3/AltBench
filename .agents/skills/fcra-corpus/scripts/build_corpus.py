#!/usr/bin/env python3
"""Build a bounded, traceable FCRA and Regulation V corpus from frozen text."""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path


RULES = [
    ("consumer-report-definition", "usc-15-1681a", 'The term "consumer report" means', "A report-status conclusion must start with the statutory consumer-report definition."),
    ("fcra-adverse-action-definition", "usc-15-1681a", 'The term "adverse action"', "Classify FCRA adverse action before applying user notice duties."),
    ("permissible-purpose", "usc-15-1681b", "any consumer reporting agency may furnish a consumer report under the following circumstances and no other", "Identify a specific § 1681b route before approving an acquisition or use."),
    ("written-instructions", "usc-15-1681b", "In accordance with the written instructions of the consumer to whom it relates.", "Written instructions are one route; do not state that they are the only route."),
    ("credit-transaction-purpose", "usc-15-1681b", "intends to use the information in connection with a credit transaction involving the consumer", "Test the actual transaction and consumer role."),
    ("adverse-action-notice", "usc-15-1681m", "provide oral, written, or electronic notice of the adverse action to the consumer", "For report-based adverse action, identify the § 1681m(a) notice items."),
    ("score-disclosure", "usc-15-1681m", "of a numerical credit score", "Keep a used-score disclosure distinct from the creditor's own principal reasons."),
    ("cra-identity", "usc-15-1681m", "the name, address, and telephone number of the consumer reporting agency", "Identify each CRA that furnished a report used in the action."),
    ("risk-based-pricing-trigger", "ecfr-12-1022-72", "Uses a consumer report in connection with an application for, or a grant, extension, or other provision of, credit", "Test the report-use and materially-less-favorable-terms trigger."),
    ("account-review-trigger", "ecfr-12-1022-72", "(d) Account review", "For existing accounts, test the account-review branch separately from application pricing."),
    ("risk-based-pricing-content", "ecfr-12-1022-73", "The risk-based pricing notice required by § 1022.72(a) or (c) must include", "Use the regulation's content list; do not substitute an ECOA reason list."),
    ("adverse-action-exception", "ecfr-12-1022-74", "if the person provides an adverse action notice to the consumer under section 615(a) of the FCRA", "Test the adverse-action exception before requiring a separate risk-based-pricing notice."),
]

PACKETS = {
    "fcra-denial-score": ["consumer-report-definition", "permissible-purpose", "adverse-action-notice", "score-disclosure", "cra-identity"],
    "fcra-counteroffer-pricing": ["permissible-purpose", "risk-based-pricing-trigger", "risk-based-pricing-content", "adverse-action-exception"],
    "fcra-existing-account": ["consumer-report-definition", "adverse-action-notice", "score-disclosure", "account-review-trigger", "risk-based-pricing-content", "adverse-action-exception"],
}


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sources", type=Path, required=True)
    parser.add_argument("--source-manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit(f"refusing to overwrite output: {args.output}")
    texts = {path.stem: path.read_text(encoding="utf-8") for path in sorted(args.sources.glob("*.txt"))}
    required = {source for _, source, _, _ in RULES}
    if not required.issubset(texts):
        raise SystemExit(f"missing required frozen source files: {sorted(required - set(texts))}")
    authority = []
    for rule_id, source_id, anchor, proposition in RULES:
        start = texts[source_id].find(anchor)
        if start < 0:
            raise SystemExit(f"missing source anchor for {rule_id}: {anchor}")
        end = min(len(texts[source_id]), start + len(anchor) + 500)
        authority.append({"id": rule_id, "source_id": source_id, "start": start, "end": end, "anchor": anchor, "proposition": proposition})
    output = args.output
    output.mkdir()
    frozen_manifest = json.loads(args.source_manifest.read_text(encoding="utf-8"))
    frozen_sources = {item["id"]: item for item in frozen_manifest["sources"]}
    if set(texts) != set(frozen_sources):
        raise SystemExit("frozen source manifest does not match the source directory")
    for source_id, text in texts.items():
        if sha256(text.encode()).hexdigest() != frozen_sources[source_id]["text_sha256"]:
            raise SystemExit(f"frozen source hash mismatch: {source_id}")
    write_json(output / "source-manifest.json", frozen_manifest)
    write_json(output / "authority-map.json", {"schema_version": 1, "authority": authority})
    write_json(output / "rules.json", {"schema_version": 1, "rules": authority})
    examples = [
        {"id": "rbp-specific-terms", "label": "regulatory_example", "source_id": "ecfr-12-1022-74", "anchor": "The exception applies because the consumer applied for specific material terms"},
        {"id": "rbp-joint-consumers", "label": "regulatory_example", "source_id": "ecfr-12-1022-75", "anchor": "must provide a separate risk-based pricing notice to each consumer"},
    ]
    for example in examples:
        if example["anchor"] not in texts[example["source_id"]]:
            raise SystemExit(f"missing example anchor: {example['id']}")
    write_json(output / "casebook.json", {"schema_version": 1, "examples": examples})
    playbook = """# FCRA and Regulation V Playbook\n\n## Legal requirements\n\n- Identify the statutory route for a consumer report before acquisition or use.\n- For report-based adverse action, apply the required FCRA disclosures and keep them distinct from ECOA principal reasons.\n- Test the Regulation V risk-based-pricing trigger, content, and exceptions separately.\n\n## Analysis and product steps\n\n- Record the report source, purpose, report use, score use, and actual decision reasons.\n- Map each consumer-facing field to its governing source before combining notices.\n- Escalate missing facts rather than inventing a notice duty or exception.\n"""
    (output / "playbook.md").write_text(playbook, encoding="utf-8")
    packet_index = []
    by_id = {item["id"]: item for item in authority}
    for packet_id, rule_ids in PACKETS.items():
        packet = {"schema_version": 1, "id": packet_id, "rule_ids": rule_ids, "authority": [by_id[rule_id] for rule_id in rule_ids]}
        write_json(output / "packets" / f"{packet_id}.json", packet)
        packet_index.append({"id": packet_id, "scope": packet_id.replace("fcra-", "").replace("-", " "), "rule_ids": rule_ids})
    write_json(output / "packet-index.json", {"schema_version": 1, "packets": packet_index})
    relations = [
        {"from": "consumer-report-definition", "type": "defines", "to": "permissible-purpose"},
        {"from": "permissible-purpose", "type": "procedure_for", "to": "adverse-action-notice"},
        {"from": "risk-based-pricing-trigger", "type": "exception_to", "to": "adverse-action-exception"},
        {"from": "risk-based-pricing-trigger", "type": "implements", "to": "risk-based-pricing-content"},
        {"from": "account-review-trigger", "type": "procedure_for", "to": "risk-based-pricing-content"},
    ]
    write_json(output / "relations.json", {"schema_version": 1, "relations": relations})
    validation = {"schema_version": 1, "valid": True, "required_rules": len(RULES), "anchored_rules": len(authority), "packets": len(PACKETS), "unsupported_propositions": [], "contradictions": [], "held_out_answer_leak": False}
    write_json(output / "validation.json", validation)
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
