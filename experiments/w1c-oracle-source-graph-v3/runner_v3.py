from __future__ import annotations
import argparse, hashlib, json, os, signal, time
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]; HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "v3-config.json").read_text()); IDS = ["W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT"]
SCHEMAS = {k: json.loads((HERE / f"{k}-schema-v3.json").read_text()) for k in ("graph", "audit", "ledger", "final", "judge")}
MODELS = CFG["models"]

def sha(v): return hashlib.sha256(json.dumps(v, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
def load_json(rel): return json.loads((ROOT / rel).read_text())
def packet(q): return (ROOT / CFG["packets"][q]).read_text()
def questions(): return load_json(CFG["questions"])
def attempt_dirs(key):
    base = HERE / "run-v3" / key.replace(":", "__"); base.mkdir(parents=True, exist_ok=True)
    return base, sorted([p for p in base.glob("attempt-*") if p.is_dir()], key=lambda p: int(p.name.split("-")[-1]))
def parse(raw): return json.loads(raw)
def append_event(event):
    with (HERE/"run-log-v1.md").open("a") as f: f.write("\n"+json.dumps(event,ensure_ascii=False)+"\n")
def verify_manifest():
    manifest=json.loads((HERE/"freeze-manifest-v1.json").read_text())
    if manifest.get("status")!="frozen": raise RuntimeError("V3 manifest is not frozen")
    for rel, expected in manifest["artifacts"].items():
        path=(HERE/rel) if not rel.startswith("experiments/") else (ROOT/rel)
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest()!=expected: raise RuntimeError(f"frozen artifact mismatch: {rel}")
    return manifest

class Interrupted(Exception): pass
def alarm_handler(signum, frame): raise Interrupted("emergency timeout")

def strict_graph(g):
    if set(g) != {"nodes", "edges"}: raise ValueError("graph extra or missing top-level field")
    node_req = {"id","node_type","actor","trigger_conditions","regulated_action","object","legal_result","timing","delivery_form","required_content","exceptions","authority_anchors","support_type"}
    edge_req = {"id","edge_type","from_node_id","to_node_id","authority_anchors","justification","support_type"}
    node_types={"definition","trigger","duty","timing","content_group","content_item","alternative_group","exception","scope"}; edge_types={"ACTIVATES","HAS_COMPONENT","ALTERNATIVE_TO","DEFINES","QUALIFIES","EXCEPTION_TO","CROSS_REFERENCES","INDEPENDENT_OF"}
    if len({n.get("id") for n in g["nodes"]}) != len(g["nodes"]): raise ValueError("duplicate node ID")
    if len({e.get("id") for e in g["edges"]}) != len(g["edges"]): raise ValueError("duplicate edge ID")
    ids={n["id"] for n in g["nodes"]}
    for n in g["nodes"]:
        if set(n)!=node_req or n["node_type"] not in node_types: raise ValueError("invalid node shape")
        for a in n["authority_anchors"]:
            if set(a)!={"citation","source_locator","exact_quotation"}: raise ValueError("invalid node anchor")
    for e in g["edges"]:
        if set(e)!=edge_req or e["edge_type"] not in edge_types or e["from_node_id"] not in ids or e["to_node_id"] not in ids: raise ValueError("invalid edge")
        for a in e["authority_anchors"]:
            if set(a)!={"citation","source_locator","exact_quotation"}: raise ValueError("invalid edge anchor")
    return g

def strict_audit(a, g):
    if set(a)!={"node_reviews","edge_reviews","required_additions","overall_status"} or a["overall_status"] not in {"supported","revise","reject"}: raise ValueError("invalid audit shape")
    ids={x["id"] for x in g["nodes"]+g["edges"]}; seen=set(); req={"id","status","finding_id","reason","required_change","authority_anchors"}
    for r in a["node_reviews"]+a["edge_reviews"]:
        if set(r)!=req or r["id"] not in ids or r["status"] not in {"supported","revise","reject"}: raise ValueError("invalid audit review")
        seen.add(r["id"])
        for x in r["authority_anchors"]:
            if set(x)!={"citation","source_locator","exact_quotation"}: raise ValueError("invalid audit anchor")
    if seen != ids: raise ValueError("audit does not review every graph item")
    add_req={"proposed_id","item_kind","reason","authority_anchors","existing_item_id"}
    for x in a["required_additions"]:
        if set(x)!=add_req or x["item_kind"] not in {"node","edge"} or x["existing_item_id"] not in ids: raise ValueError("invalid required addition")
        if any(set(z)!={"citation","source_locator","exact_quotation"} for z in x["authority_anchors"]): raise ValueError("invalid addition anchor")
    return a

def verify_repair(old, new, audit):
    flagged={r["id"] for r in audit["node_reviews"]+audit["edge_reviews"] if r["status"] in {"revise","reject"}}
    additions={x["proposed_id"] for x in audit["required_additions"]};
    for kind in ("nodes","edges"):
        oi={x["id"]:x for x in old[kind]}; ni={x["id"]:x for x in new[kind]}
        for i,x in oi.items():
            if i not in ni and not (i in flagged and any(r["id"]==i and r["status"]=="reject" for r in audit["node_reviews" if kind=="nodes" else "edge_reviews"])): raise ValueError("unsupported removal")
            if i in ni and x != ni[i] and i not in flagged: raise ValueError("silent supported change")
        for i in set(ni)-set(oi):
            if i not in additions: raise ValueError("unauthorized new ID")
    return True

def call(key, messages, schema, model):
    base, attempts=attempt_dirs(key)
    for p in attempts:
        status=(p/"status.json")
        if status.exists() and json.loads(status.read_text()).get("status")=="complete" and (p/"value.json").exists() and not (p/"validation.json").exists():
            try: return json.loads((p/"value.json").read_text()), {"reused":True,"attempt":p.name,"artifact_dir":str(p.relative_to(ROOT))}
            except json.JSONDecodeError: pass
    n=(int(attempts[-1].name.split("-")[-1])+1) if attempts else 1; out=base/f"attempt-{n}"; out.mkdir()
    (out/"messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False)); (out/"schema.json").write_text(json.dumps(schema, indent=2)); (out/"status.json").write_text(json.dumps({"status":"started","attempt":n}))
    began=time.monotonic(); old=signal.signal(signal.SIGALRM, alarm_handler); signal.alarm(CFG["emergency_timeout_seconds"])
    try:
        result=build_model_client(ModelChoice(**model)).call(messages, schema=schema); raw=result.text or ""; (out/"raw-output.txt").write_text(raw)
        if not raw.strip(): raise ValueError("empty output")
        value=parse(raw); (out/"value.json").write_text(json.dumps(value, indent=2, ensure_ascii=False)); meta={"status":"complete","attempt":n,"latency_ms":round((time.monotonic()-began)*1000,2),"metrics":dict(result.metrics),"diagnostics":list(result.diagnostics),"artifact_dir":str(out.relative_to(ROOT))}; (out/"status.json").write_text(json.dumps(meta)); append_event({"key":key,**meta}); return value,meta
    except Interrupted as e:
        meta={"status":"interrupted","error":str(e),"attempt":n}; (out/"status.json").write_text(json.dumps(meta)); append_event({"key":key,**meta})
        if n < CFG["max_attempts"]: return call(key,messages,schema,model)
        raise
    except Exception as e:
        meta={"status":"error","error":f"{type(e).__name__}: {e}","attempt":n}; (out/"status.json").write_text(json.dumps(meta)); append_event({"key":key,**meta})
        if n < CFG["max_attempts"]: return call(key,messages,schema,model)
        raise
    finally: signal.alarm(0); signal.signal(signal.SIGALRM, old)

def invalidate(meta, reason):
    if meta.get("artifact_dir"):
        p=ROOT/meta["artifact_dir"]; (p/"validation.json").write_text(json.dumps({"status":"schema_invalid","reason":reason})); append_event({"key":meta.get("key"),"status":"schema_invalid","reason":reason,"artifact_dir":meta["artifact_dir"]})

def graph_prompt(q, v, old=None, audit=None):
    payload={"question_id":q,"version":v,"authority_packet":packet(q),"schema":SCHEMAS["graph"]}
    if old is not None: payload.update({"prior_graph":old,"prior_graph_hash":sha(old),"prior_audit":audit,"prior_audit_hash":sha(audit),"all_findings":[r for r in audit["node_reviews"]+audit["edge_reviews"] if r["status"]!="supported"]})
    return [{"role":"system","content":(HERE/("graph-builder-prompt-v3.md")).read_text()},{"role":"user","content":json.dumps(payload,ensure_ascii=False)}]

def run_graph(q):
    old=audit=None; defect_counts=[]
    for v in range(1, CFG["max_graph_versions"]+1):
        for _ in range(CFG["max_attempts"]):
            g,gmeta=call(f"graph:{q}:v{v}:build",graph_prompt(q,v,old,audit),SCHEMAS["graph"],MODELS["graph"])
            try: strict_graph(g); break
            except ValueError as e:
                invalidate(gmeta,str(e))
        else: raise ValueError("graph schema invalid after frozen retries")
        ap=[{"role":"system","content":(HERE/"graph-audit-prompt-v3.md").read_text()},{"role":"user","content":json.dumps({"question_id":q,"graph":g,"authority_packet":packet(q),"schema":SCHEMAS["audit"]},ensure_ascii=False)}]
        a,_=call(f"graph:{q}:v{v}:audit",ap,SCHEMAS["audit"],MODELS["graph"]); strict_audit(a,g); bad=sum(r["status"]!="supported" for r in a["node_reviews"]+a["edge_reviews"]); defect_counts.append(bad)
        if a["overall_status"]=="supported" and bad==0: return g
        if old is not None: verify_repair(old,g,audit)
        if len(defect_counts)>=3 and defect_counts[-1]>=defect_counts[-2]>=defect_counts[-3]: break
        old,audit=g,a
    return None

def answer_pair(q,g):
    qs=questions()[q]; base={"question":qs,"authority_packet":packet(q)}
    c,_=call(f"answer:{q}:control:analysis",[{"role":"system","content":(HERE/"control-analysis-prompt-v3.md").read_text()},{"role":"user","content":json.dumps(base,ensure_ascii=False)}],SCHEMAS["ledger"],MODELS["graph"])
    t,_=call(f"answer:{q}:treatment:ledger",[{"role":"system","content":(HERE/"treatment-ledger-prompt-v3.md").read_text()},{"role":"user","content":json.dumps({**base,"graph":g},ensure_ascii=False)}],SCHEMAS["ledger"],MODELS["graph"])
    finals=[]
    for arm,aid in (("control",c),("treatment",t)):
        f,_=call(f"answer:{q}:{arm}:final",[{"role":"system","content":(HERE/"final-prompt-v3.md").read_text()},{"role":"user","content":json.dumps({**base,"analysis_aid":aid},ensure_ascii=False)}],SCHEMAS["final"],MODELS["final"]); finals.append((arm,f))
    controls=load_json(CFG["controls"])["questions"][q]; labels={"Candidate A":finals[0][0],"Candidate B":finals[1][0]}
    jpayload={"question":qs,"authority_packet":packet(q),"private_required_items":controls["required_items"],"private_guards":controls["critical_guards"],"Candidate A":finals[0][1],"Candidate B":finals[1][1]}
    j,_=call(f"judge:{q}",[{"role":"system","content":(HERE/"judge-prompt-v3.md").read_text()},{"role":"user","content":json.dumps(jpayload,ensure_ascii=False)}],SCHEMAS["judge"],MODELS["judge"])
    return {"question":q,"labels":labels,"judgment":j}

def main():
    verify_manifest(); load_playmaker_provider_env(); results={}
    for q in IDS:
        g=run_graph(q)
        if g is not None: results[q]=answer_pair(q,g)
    (HERE/"analysis-v1.json").write_text(json.dumps({"status":"complete","results":results},indent=2,ensure_ascii=False)+"\n")
if __name__=="__main__": main()
