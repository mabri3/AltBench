import json
import pytest

from hostile_outputs_v2 import fake_lifecycle, parse_graph, validate_audit
from repair_loop_v2 import graph_build, verify_repair_preservation
from test_graph_contract_v2 import valid

def test_malformed_builder_json_fails():
    with pytest.raises(json.JSONDecodeError): parse_graph("not json")

@pytest.mark.parametrize("change", ["missing", "extra", "duplicate", "endpoint"])
def test_hostile_builder_shapes_fail(change):
    value = valid()
    if change == "missing": del value["nodes"][0]["object"]
    elif change == "extra": value["nodes"][0]["extra"] = "x"
    elif change == "duplicate": value["nodes"].append(dict(value["nodes"][0]))
    else: value["edges"][0]["to_node_id"] = "no-such-node"
    with pytest.raises(Exception): parse_graph(json.dumps(value))

def test_unknown_audit_status_and_nonexistent_review_fail():
    g = valid()
    with pytest.raises(ValueError): validate_audit({"overall_status": "maybe", "node_reviews": [], "edge_reviews": []}, g)
    with pytest.raises(ValueError): validate_audit({"overall_status": "revise", "node_reviews": [{"id": "nope", "status": "revise"}], "edge_reviews": []}, g)

def test_fake_initial_failed_repair_second_audit_lifecycle():
    initial, failed, repaired, passed = fake_lifecycle()
    assert validate_audit(failed, initial)
    verify_repair_preservation(initial, repaired, failed)
    assert validate_audit(passed, repaired)
    assert passed["overall_status"] == "supported"

def test_v2_repair_message_changes_where_v1_resample_message_did_not():
    old = graph_build("W1C-DENIAL", 1)
    new = graph_build("W1C-DENIAL", 2, fake_lifecycle()[0], fake_lifecycle()[1])
    assert json.dumps(old, sort_keys=True) != json.dumps(new, sort_keys=True)
