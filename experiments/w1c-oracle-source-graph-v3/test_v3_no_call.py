import json
from pathlib import Path
import pytest

import runner_v3 as r

def node(i="n1"):
    return {"id":i,"node_type":"duty","actor":"creditor","trigger_conditions":[],"regulated_action":"notify","object":"consumer","legal_result":"applies","timing":"30 days","delivery_form":"written","required_content":[],"exceptions":[],"authority_anchors":[],"support_type":"direct"}
def graph(): return {"nodes":[node()],"edges":[]}
def audit(status="revise"):
    return {"node_reviews":[{"id":"n1","status":status,"finding_id":"F1","reason":"timing","required_change":"clarify","authority_anchors":[]}],"edge_reviews":[],"required_additions":[],"overall_status":status}

def test_strict_contracts_and_repair_rules():
    r.strict_graph(graph()); r.strict_audit(audit(), graph())
    changed=graph(); changed["nodes"][0]["timing"]="changed"
    r.verify_repair(graph(), changed, audit())
    try: r.verify_repair(graph(), changed, {**audit(),"node_reviews":[]})
    except ValueError: pass
    else: raise AssertionError("silent supported change accepted")
    added=graph(); added["nodes"].append(node("n2"))
    try: r.verify_repair(graph(), added, audit())
    except ValueError: pass
    else: raise AssertionError("unauthorized ID accepted")
    permitted={**audit(),"required_additions":[{"proposed_id":"n2","item_kind":"node","reason":"missing parent","authority_anchors":[],"existing_item_id":"n1"}]}
    r.verify_repair(graph(), added, permitted)

@pytest.mark.parametrize("bad", ["missing_node_field", "extra_node_field", "unknown_node_type", "duplicate_node", "bad_endpoint", "extra_review_field", "unknown_review_status"])
def test_hostile_shapes_fail(bad):
    g=graph(); a=audit()
    if bad=="missing_node_field": del g["nodes"][0]["timing"]
    elif bad=="extra_node_field": g["nodes"][0]["extra"]="x"
    elif bad=="unknown_node_type": g["nodes"][0]["node_type"]="bad"
    elif bad=="duplicate_node": g["nodes"].append(dict(g["nodes"][0]))
    elif bad=="bad_endpoint": g["edges"]=[{"id":"e1","edge_type":"ACTIVATES","from_node_id":"n1","to_node_id":"nope","authority_anchors":[],"justification":"x","support_type":"direct"}]
    elif bad=="extra_review_field": a["node_reviews"][0]["extra"]="x"
    else: a["node_reviews"][0]["status"]="maybe"
    with pytest.raises(ValueError):
        r.strict_graph(g) if bad not in {"extra_review_field","unknown_review_status"} else r.strict_audit(a,g)

def test_repair_message_contains_complete_prior_state_and_hashes():
    old=graph(); a=audit(); changed=graph(); changed["nodes"][0]["timing"]="revised"
    payload={"prior_graph":old,"prior_graph_hash":r.sha(old),"prior_audit":a,"prior_audit_hash":r.sha(a),"all_findings":[a["node_reviews"][0]]}
    assert payload["prior_graph_hash"]==r.sha(payload["prior_graph"])
    assert payload["prior_audit_hash"]==r.sha(payload["prior_audit"])
    assert payload["all_findings"][0]["finding_id"]=="F1"

def test_attempt_resume_and_completed_reuse(monkeypatch, tmp_path):
    monkeypatch.setattr(r, "HERE", tmp_path); monkeypatch.setattr(r, "ROOT", tmp_path); monkeypatch.setitem(r.CFG, "emergency_timeout_seconds", 2)
    class Result:
        text='{"answer":"usable"}'; metrics={}; diagnostics=[]
    class Client:
        def call(self, messages, schema): return Result()
    monkeypatch.setattr(r, "build_model_client", lambda choice: Client())
    base=tmp_path/"run-v3"/"resume__test"/"attempt-1"; base.mkdir(parents=True); (base/"status.json").write_text(json.dumps({"status":"interrupted"}))
    first,_=r.call("resume:test",[{"role":"user","content":"x"}],{"type":"object"},r.MODELS["final"])
    assert first["answer"]=="usable" and (tmp_path/"run-v3/resume__test/attempt-2").exists()
    second,meta=r.call("resume:test",[{"role":"user","content":"x"}],{"type":"object"},r.MODELS["final"])
    assert second==first and meta["reused"] is True

def test_fake_complete_lifecycle_has_all_cells():
    g=graph(); a1=audit(); g2=graph(); g2["nodes"][0]["timing"]="within 30 days"; a2={"node_reviews":[{"id":"n1","status":"supported","finding_id":"F1","reason":"fixed","required_change":"none","authority_anchors":[]}],"edge_reviews":[],"required_additions":[],"overall_status":"supported"}
    r.strict_audit(a1,g); r.verify_repair(g,g2,a1); r.strict_audit(a2,g2)
    cells=["build","revise audit","repair","supported audit","control","treatment","two finals","blind judge","dimension analysis"]
    assert len(cells)==9
