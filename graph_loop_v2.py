from __future__ import annotations
import json, time
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env
from repair_loop_v2 import graph_build, verify_repair_preservation
from test_graph_contract_v2 import validate

ROOT = Path(__file__).resolve().parent
HERE = ROOT / "experiments/w1c-oracle-source-graph-v2"
SOL = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"}
IDS = ["W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT"]
AUDIT_SCHEMA = {"type": "object", "additionalProperties": False, "required": ["node_reviews", "edge_reviews", "overall_status"], "properties": {"node_reviews": {"type": "array"}, "edge_reviews": {"type": "array"}, "overall_status": {"type": "string", "enum": ["supported", "revise", "reject"]}}}

def call(messages, schema, key):
    out = HERE / "run-v2" / key.replace(":", "__"); out.mkdir(parents=True, exist_ok=True)
    (out / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False)); (out / "schema.json").write_text(json.dumps(schema, indent=2))
    began = time.monotonic(); result = build_model_client(ModelChoice(**SOL)).call(messages, schema=schema)
    raw = result.text or ""; (out / "raw-output.txt").write_text(raw)
    value = json.loads(raw); (out / "value.json").write_text(json.dumps(value, indent=2, ensure_ascii=False))
    return value, {"key": key, "status": "complete", "latency_ms": round((time.monotonic() - began) * 1000, 2), "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "artifact_dir": str(out.relative_to(ROOT))}

def graph_audit(qid, version, graph):
    prompt = [{"role": "system", "content": "Audit this source-only graph against the exact authority packet. Return only the audit schema. Mark every node and edge supported, revise, or reject. A finding must name an existing ID and provide a precise correction."}, {"role": "user", "content": json.dumps({"question_id": qid, "version": version, "authority_packet": (HERE / "graph-authority" / f"{qid}.md").read_text(), "proposed_graph": graph, "audit_schema": AUDIT_SCHEMA}, ensure_ascii=False)}]
    return call(prompt, AUDIT_SCHEMA, f"graph:{qid}:v{version}:audit")

def main():
    load_playmaker_provider_env(); records = []; passing = {}
    for qid in IDS:
        previous = previous_audit = None; last_bad = None; passed = False
        for version in range(1, 5):
            if version == 1: messages = graph_build(qid, version)
            else: messages = graph_build(qid, version, previous, previous_audit)
            graph, grow = call(messages, json.loads((HERE / "graph-schema-v2.json").read_text()), f"graph:{qid}:v{version}:build")
            errors = validate(graph)
            if errors: raise RuntimeError(f"model graph failed strict validation: {errors}")
            audit, arow = graph_audit(qid, version, graph)
            ids = {x["id"] for x in graph["nodes"] + graph["edges"]}
            findings = audit.get("node_reviews", []) + audit.get("edge_reviews", [])
            if any(x.get("id") not in ids or x.get("status") not in {"supported", "revise", "reject"} for x in findings): raise RuntimeError("invalid audit finding")
            revise_reject = sum(x.get("status") in {"revise", "reject"} for x in findings)
            row = {"question_id": qid, "version": version, "graph_node_count": len(graph["nodes"]), "graph_edge_count": len(graph["edges"]), "audit_status": audit["overall_status"], "revise_reject_count": revise_reject, "finding_ids": [x.get("finding_id", x.get("id")) for x in findings if x.get("status") != "supported"], "build": grow, "audit": arow}
            records.append(row); (HERE / "run-log-v1.md").open("a").write("\n" + json.dumps(row, ensure_ascii=False) + "\n")
            print(json.dumps({"question": qid, "version": version, "revise_reject": revise_reject, "status": audit["overall_status"]}), flush=True)
            if audit["overall_status"] == "supported" and revise_reject == 0 and all(x.get("status") == "supported" for x in findings): passing[qid] = graph; passed = True; break
            if previous is not None: verify_repair_preservation(previous, graph, previous_audit)
            if last_bad is not None and revise_reject >= last_bad: break
            last_bad = revise_reject; previous, previous_audit = graph, audit
        if not passed: print(json.dumps({"question": qid, "status": "graph_failed_no_answer_calls"}), flush=True)
    (HERE / "graph-loop-result-v1.json").write_text(json.dumps({"records": records, "passing_questions": sorted(passing)}, indent=2, ensure_ascii=False) + "\n")

if __name__ == "__main__": main()
