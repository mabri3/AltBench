"""No-call contracts for the V2 audit-driven graph repair loop."""
from __future__ import annotations

import hashlib
import json
from typing import Any

HERE = __import__("pathlib").Path(__file__).parent

def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()

def graph_build(qid: str, version: int, previous_graph=None, previous_audit=None):
    if version == 1:
        if previous_graph is not None or previous_audit is not None:
            raise ValueError("initial graph build requires no prior graph or audit")
        payload = {"question_id": qid, "version": version, "mode": "initial", "authority_packet": f"graph-authority/{qid}.md", "authority_packet_text": (HERE / "graph-authority" / f"{qid}.md").read_text(), "strict_schema": "graph-schema-v2.json"}
    else:
        if previous_graph is None or previous_audit is None:
            raise ValueError("repair requires both previous graph and previous audit")
        findings = [x for x in previous_audit.get("node_reviews", []) + previous_audit.get("edge_reviews", []) if x.get("status") in {"revise", "reject"}]
        if not findings:
            raise ValueError("repair requires at least one revise or reject finding")
        payload = {"question_id": qid, "version": version, "mode": "repair", "authority_packet": f"graph-authority/{qid}.md", "authority_packet_text": (HERE / "graph-authority" / f"{qid}.md").read_text(), "strict_schema": "graph-schema-v2.json", "prior_graph_sha256": digest(previous_graph), "complete_prior_graph": previous_graph, "prior_audit_sha256": digest(previous_audit), "prior_revise_reject_findings": findings, "repair_rule": "preserve every supported node and edge byte-for-byte; change only flagged items; add only expressly required missing parent, target, alternative, or component"}
    return [{"role": "system", "content": "Build a source-only graph. Use only the packet and strict schema."}, {"role": "user", "content": json.dumps(payload, sort_keys=True, ensure_ascii=False)}]

def _indexed(items):
    return {x["id"]: x for x in items}

def verify_repair_preservation(previous, repaired, audit):
    flagged = {x["id"] for x in audit.get("node_reviews", []) + audit.get("edge_reviews", []) if x.get("status") in {"revise", "reject"}}
    for key in ("nodes", "edges"):
        old, new = _indexed(previous[key]), _indexed(repaired[key])
        for item_id, item in old.items():
            if item_id not in new:
                if item_id not in flagged or not any(x.get("id") == item_id and x.get("status") == "reject" for x in audit.get(key[:-1] + "_reviews", [])):
                    raise AssertionError(f"unsupported removal: {item_id}")
            elif item != new[item_id] and item_id not in flagged:
                raise AssertionError(f"silent supported change: {item_id}")
        for item_id in set(new) - set(old):
            if item_id not in flagged:
                raise AssertionError(f"unsupported addition: {item_id}")
    return True
