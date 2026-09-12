import copy
from pathlib import Path

import pytest

HERE = Path(__file__).parent
NODE = {"id": "n1", "node_type": "duty", "actor": "creditor", "trigger_conditions": ["report used"], "regulated_action": "notify", "object": "consumer", "legal_result": "duty applies", "timing": "within 30 days", "delivery_form": "written", "required_content": ["reasons"], "exceptions": [], "authority_anchors": [{"citation": "15 U.S.C. § 1681m(a)(1)", "source_locator": "FCRA-clean", "exact_quotation": "provide notice"}], "support_type": "direct"}
EDGE = {"id": "e1", "edge_type": "ACTIVATES", "from_node_id": "n1", "to_node_id": "n1", "authority_anchors": [], "justification": "shared trigger", "support_type": "direct"}

def valid():
    return {"nodes": [copy.deepcopy(NODE)], "edges": [copy.deepcopy(EDGE)]}

def validate(value):
    errors = []
    node_required = {"id", "node_type", "actor", "trigger_conditions", "regulated_action", "object", "legal_result", "timing", "delivery_form", "required_content", "exceptions", "authority_anchors", "support_type"}
    edge_required = {"id", "edge_type", "from_node_id", "to_node_id", "authority_anchors", "justification", "support_type"}
    anchor_required = {"citation", "source_locator", "exact_quotation"}
    node_types = {"definition", "trigger", "duty", "timing", "content_group", "content_item", "alternative_group", "exception", "scope"}
    edge_types = {"ACTIVATES", "HAS_COMPONENT", "ALTERNATIVE_TO", "DEFINES", "QUALIFIES", "EXCEPTION_TO", "CROSS_REFERENCES", "INDEPENDENT_OF"}
    if set(value) != {"nodes", "edges"} or not isinstance(value["nodes"], list) or not isinstance(value["edges"], list):
        errors.append("graph shape")
    for node in value.get("nodes", []):
        if set(node) != node_required or node.get("node_type") not in node_types or any(set(a) != anchor_required for a in node.get("authority_anchors", [])):
            errors.append("node shape")
    for edge in value.get("edges", []):
        if set(edge) != edge_required or edge.get("edge_type") not in edge_types or any(set(a) != anchor_required for a in edge.get("authority_anchors", [])):
            errors.append("edge shape")
    if not errors:
        ids = [n["id"] for n in value["nodes"]]
        assert len(ids) == len(set(ids)), "duplicate node ID"
        node_ids = set(ids)
        assert all(e["from_node_id"] in node_ids and e["to_node_id"] in node_ids for e in value["edges"]), "invalid endpoint"
        edge_ids = [e["id"] for e in value["edges"]]
        assert len(edge_ids) == len(set(edge_ids)), "duplicate edge ID"
    return errors

def test_valid_graph_passes():
    assert validate(valid()) == []

@pytest.mark.parametrize("mutation", ["missing_key", "extra_key", "unknown_edge", "missing_endpoint", "duplicate_node"])
def test_hostile_graph_fixtures_fail(mutation):
    graph = valid()
    if mutation == "missing_key": del graph["nodes"][0]["legal_result"]
    elif mutation == "extra_key": graph["nodes"][0]["surprise"] = "bad"
    elif mutation == "unknown_edge": graph["edges"][0]["edge_type"] = "REQUIRES"
    elif mutation == "missing_endpoint": graph["edges"][0]["to_node_id"] = "missing"
    else: graph["nodes"].append(copy.deepcopy(NODE))
    with pytest.raises((AssertionError, Exception)):
        errors = validate(graph)
        assert not errors
