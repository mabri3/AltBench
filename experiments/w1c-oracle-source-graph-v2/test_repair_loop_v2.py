import copy
import hashlib
import json
import pytest

from repair_loop_v2 import graph_build, verify_repair_preservation

def graph():
    node = {"id": "n1", "legal_result": "supported"}
    return {"nodes": [node], "edges": []}

def audit(status="revise"):
    return {"node_reviews": [{"id": "n1", "status": status, "finding_id": "F1", "finding": "change legal_result"}], "edge_reviews": [], "overall_status": "revise"}

def test_initial_and_repair_messages_are_distinct_and_complete():
    initial = graph_build("W1C-DENIAL", 1)
    repair = graph_build("W1C-DENIAL", 2, graph(), audit())
    assert hashlib.sha256(json.dumps(initial, sort_keys=True).encode()).hexdigest() != hashlib.sha256(json.dumps(repair, sort_keys=True).encode()).hexdigest()
    payload = json.loads(repair[1]["content"])
    assert payload["prior_graph_sha256"]
    assert payload["prior_audit_sha256"]
    assert payload["prior_revise_reject_findings"][0]["finding_id"] == "F1"

@pytest.mark.parametrize("kwargs", [{"previous_graph": graph()}, {"previous_audit": audit()}])
def test_repair_requires_both_prior_artifacts(kwargs):
    with pytest.raises(ValueError): graph_build("W1C-DENIAL", 2, **kwargs)

def test_initial_rejects_prior_artifacts():
    with pytest.raises(ValueError): graph_build("W1C-DENIAL", 1, graph(), audit())

def test_supported_item_is_byte_preserved():
    assert verify_repair_preservation(graph(), graph(), audit())

def test_silent_supported_change_fails():
    repaired = graph(); repaired["nodes"][0]["legal_result"] = "changed"
    with pytest.raises(AssertionError): verify_repair_preservation(graph(), repaired, {"node_reviews": [], "edge_reviews": []})

def test_flagged_change_is_allowed():
    repaired = graph(); repaired["nodes"][0]["legal_result"] = "revised"
    assert verify_repair_preservation(graph(), repaired, audit())
