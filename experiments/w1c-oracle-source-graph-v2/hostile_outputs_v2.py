import json

from test_graph_contract_v2 import validate

AUDIT_STATUSES = {"supported", "revise", "reject"}

def parse_graph(raw):
    value = json.loads(raw)
    errors = validate(value)
    if errors:
        raise ValueError("invalid graph: " + ", ".join(errors))
    return value

def validate_audit(audit, graph):
    if audit.get("overall_status") not in AUDIT_STATUSES:
        raise ValueError("unknown audit status")
    ids = {x["id"] for x in graph["nodes"]} | {x["id"] for x in graph["edges"]}
    for review in audit.get("node_reviews", []) + audit.get("edge_reviews", []):
        if review.get("id") not in ids:
            raise ValueError("nonexistent review ID")
        if review.get("status") not in AUDIT_STATUSES:
            raise ValueError("unknown review status")
    return True

def fake_lifecycle():
    graph = {"nodes": [{"id": "n1", "node_type": "duty", "actor": "creditor", "trigger_conditions": [], "regulated_action": "notify", "object": "consumer", "legal_result": "supported", "timing": "30 days", "delivery_form": "written", "required_content": [], "exceptions": [], "authority_anchors": [], "support_type": "direct"}], "edges": []}
    first = {"node_reviews": [{"id": "n1", "status": "revise", "finding_id": "F1", "finding": "clarify timing"}], "edge_reviews": [], "overall_status": "revise"}
    repaired = json.loads(json.dumps(graph)); repaired["nodes"][0]["timing"] = "within 30 days after completed application"
    second = {"node_reviews": [{"id": "n1", "status": "supported", "finding_id": "F1", "finding": "resolved"}], "edge_reviews": [], "overall_status": "supported"}
    return graph, first, repaired, second
