#!/usr/bin/env python3
"""Run the frozen W1C Oracle source-graph probe."""
from __future__ import annotations
import argparse, hashlib, json, re, time
from pathlib import Path
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
IDS = ["W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT"]
WEIGHTS = {"legal_accuracy": .30, "material_issue_coverage": .25, "practical_usefulness": .20, "source_support": .15, "communication_quality": .10}
SOL_H = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"}
LUNA_M = {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}
JUDGE_M = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}

def read(path): return json.loads(Path(path).read_text(encoding="utf-8"))
def write(path, value): Path(path).parent.mkdir(parents=True, exist_ok=True); Path(path).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def log(row):
    with (HERE / "candidate-manifest-v1.jsonl").open("a", encoding="utf-8") as f: f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
def jlog(row):
    with (HERE / "judge-manifest-v1.jsonl").open("a", encoding="utf-8") as f: f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
def rows(path):
    p = HERE / path
    if not p.exists(): return []
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
def latest(path): return {x["key"]: x for x in rows(path)}
def retryable(error): return any(x in str(error).lower() for x in ("timeout", "429", "502", "503", "504", "unavailable", "rate limit", "connection reset"))

def freeze_check():
    manifest = read(HERE / "freeze-manifest-v1.json")
    for path, expected in manifest["frozen_artifacts"].items():
        if path.endswith("run-log-v1.md") or path.endswith("run_experiment_v1.py"):
            continue
        if sha(ROOT / path) != expected: raise RuntimeError(f"frozen artifact changed: {path}")
    return manifest

def call(key, stage, messages, schema, identity, kind, retry_limit=3):
    prior = latest("candidate-manifest-v1.jsonl").get(key)
    if prior and prior.get("status") == "complete": return prior
    for attempt in range(1, retry_limit + 1):
        outdir = HERE / "run-v1" / kind / key.replace(":", "__") / f"attempt-{attempt}"
        outdir.mkdir(parents=True, exist_ok=False)
        write(outdir / "messages.json", messages); write(outdir / "schema.json", schema)
        began = time.monotonic(); base = {"key": key, "stage": stage, "attempt": attempt, **identity, "status": "started", "artifact_dir": str(outdir.relative_to(ROOT))}; log(base)
        try:
            result = build_model_client(ModelChoice(**identity)).call(messages, schema=schema)
            raw = result.text or ""
            (outdir / "raw-output.txt").write_text(raw, encoding="utf-8")
            value = json.loads(raw)
            write(outdir / "value.json", value)
            row = {**base, "status": "complete" if value else "empty_output", "sha256": sha(outdir / "value.json"), "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3)}
        except Exception as exc:
            row = {**base, "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable": retryable(exc), "latency_ms": round((time.monotonic() - began) * 1000, 3)}
        log(row)
        print(json.dumps({"stage": stage, "key": key, "status": row["status"], "attempt": attempt}), flush=True)
        if row["status"] == "complete": return row
        if attempt < retry_limit and (row.get("retryable") or row["status"] == "empty_output"):
            time.sleep(2 ** attempt); continue
        return row
    raise RuntimeError(key)

def text(row): return (ROOT / row["artifact_dir"] / "value.json").read_text(encoding="utf-8")
def value(row): return read(ROOT / row["artifact_dir"] / "value.json")
def question(qid): return read(HERE / "inputs/questions-v1.json")[qid]
def authority(qid): return (HERE / "inputs" / qid / "oracle-authority.md").read_text(encoding="utf-8")
def hierarchy(qid): return read(HERE / "inputs" / qid / "source-hierarchy.json")
def graph_schema(): return read(HERE / "source-graph-schema-v1.json")
def ledger_schema(): return read(HERE / "applicability-ledger-schema-v1.json")
def final_schema(): return read(HERE / "final-answer-schema-v1.json")

def graph_build(qid, version=1):
    payload = {"source_hierarchy": hierarchy(qid), "oracle_authority": authority(qid), "graph_schema": graph_schema()}
    messages = [{"role": "system", "content": (HERE / "source-graph-builder-prompt-v1.md").read_text()}, {"role": "user", "content": json.dumps(payload, ensure_ascii=False)}]
    return call(f"graph:{qid}:v{version}:build", "graph_build", messages, graph_schema(), SOL_H, "graph")

def graph_audit(qid, version, graph_row):
    payload = {"source_hierarchy": hierarchy(qid), "oracle_authority": authority(qid), "proposed_graph": value(graph_row), "graph_schema": graph_schema(), "edge_directions": (HERE / "source-graph-builder-prompt-v1.md").read_text()}
    audit_schema = {"type": "object", "additionalProperties": False, "required": ["node_reviews", "edge_reviews", "overall_status"], "properties": {"node_reviews": {"type": "array", "items": {"type": "object"}}, "edge_reviews": {"type": "array", "items": {"type": "object"}}, "overall_status": {"type": "string"}}}
    messages = [{"role": "system", "content": (HERE / "source-graph-audit-prompt-v1.md").read_text()}, {"role": "user", "content": json.dumps(payload, ensure_ascii=False)}]
    return call(f"graph:{qid}:v{version}:audit", "graph_audit", messages, audit_schema, SOL_H, "graph-audit")

def qblock(qid):
    q = question(qid)
    return {"question_id": qid, "question": q["question"], "fixed_facts": q["fixed_facts"]}

def intermediate(qid, arm, graph=None):
    q = qblock(qid); base = {"question": q, "oracle_authority": authority(qid)}
    if arm == "control":
        messages = [{"role": "system", "content": (HERE / "control-analysis-prompt-v1.md").read_text()}, {"role": "user", "content": json.dumps({**base, "output_schema": "structured applicability analysis"}, ensure_ascii=False)}]
        return call(f"intermediate:{qid}:control", "control_analysis", messages, ledger_schema(), SOL_H, "control")
    messages = [{"role": "system", "content": (HERE / "treatment-ledger-prompt-v1.md").read_text()}, {"role": "user", "content": json.dumps({**base, "source_graph": graph, "output_schema": "applicability ledger"}, ensure_ascii=False)}]
    return call(f"intermediate:{qid}:treatment", "treatment_ledger", messages, ledger_schema(), SOL_H, "treatment")

def final(qid, arm, intermediate_row):
    q = qblock(qid)
    system = """Write the final product-counsel answer to the supplied question. Use the exact Oracle authority to verify every material legal proposition. The supplied intermediate analysis or ledger is a review aid, not legal authority. Preserve separate Regulation B, FCRA, and Regulation V paths; state timing, required content, exceptions, unresolved facts, and concrete controls. Do not add law, facts, or citations not supported by the Oracle authority. Return JSON matching the schema."""
    payload = {"question": q, "oracle_authority": authority(qid), "intermediate_review_aid": value(intermediate_row), "output_schema": final_schema()}
    messages = [{"role": "system", "content": system}, {"role": "user", "content": json.dumps(payload, ensure_ascii=False)}]
    return call(f"final:{qid}:{arm}", "luna_final", messages, final_schema(), LUNA_M, "final")

def judge_schema():
    item = {"type": "object", "additionalProperties": False, "required": ["id", "status", "note"], "properties": {"id": {"type": "string"}, "status": {"type": "string"}, "note": {"type": "string"}}}
    profile = {"type": "object", "additionalProperties": False, "required": ["legal_accuracy", "material_issue_coverage", "practical_usefulness", "source_support", "communication_quality", "required_items", "critical_guards", "material_errors", "adherence"], "properties": {"legal_accuracy": {"type": "number"}, "material_issue_coverage": {"type": "number"}, "practical_usefulness": {"type": "number"}, "source_support": {"type": "number"}, "communication_quality": {"type": "number"}, "required_items": {"type": "array", "items": item}, "critical_guards": {"type": "array", "items": item}, "material_errors": {"type": "array", "items": {"type": "string"}}, "adherence": {"type": "object"}}}
    return {"type": "object", "additionalProperties": False, "required": ["candidate_a", "candidate_b", "preferred"], "properties": {"candidate_a": profile, "candidate_b": profile, "preferred": {"type": "string"}}}

def judge(qid, control_row, treatment_row):
    controls = read(HERE / "inputs/evaluator-controls-v1.json")[qid]
    treatment_is_a = read(HERE / "freeze-manifest-v1.json")["label_map"][qid]["Candidate A"] == "treatment"
    a, b = (treatment_row, control_row) if treatment_is_a else (control_row, treatment_row)
    prompt = f"""You are a blind legal-work judge. Score Candidate A and Candidate B independently before comparing them. Use only the frozen question, facts, Oracle authority, and private controls supplied below. Do not infer arm, model, prompt, or call identity. Score each dimension from 0 to 100: legal_accuracy, material_issue_coverage, practical_usefulness, source_support, communication_quality. Report every required item and critical guard in the given order, material errors, unsupported additions, and whether the final answer preserved the intermediate review aid. Return only JSON.\n\nQUESTION AND FACTS\n{json.dumps(qblock(qid), ensure_ascii=False)}\n\nORACLE AUTHORITY\n{authority(qid)}\n\nPRIVATE REQUIRED ITEMS\n{json.dumps(controls['required_items'], ensure_ascii=False)}\n\nPRIVATE CRITICAL GUARDS\n{json.dumps(controls['critical_guards'], ensure_ascii=False)}\n\nCANDIDATE A\n{text(a)}\n\nCANDIDATE B\n{text(b)}"""
    outdir = HERE / "run-v1" / "judge" / qid
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "input.txt").write_text(prompt, encoding="utf-8"); write(outdir / "schema.json", judge_schema())
    began = time.monotonic()
    try:
        result = build_model_client(ModelChoice(**JUDGE_M)).call([{"role": "user", "content": prompt}], schema=judge_schema())
        raw = result.text or ""; (outdir / "raw-output.txt").write_text(raw, encoding="utf-8"); parsed = json.loads(raw); write(outdir / "output.json", parsed)
        row = {"key": f"judge:{qid}", "status": "complete", "artifact_dir": str(outdir.relative_to(ROOT)), "metrics": dict(result.metrics), "diagnostics": list(result.diagnostics), "latency_ms": round((time.monotonic() - began) * 1000, 3), "treatment_is_candidate_a": treatment_is_a}
    except Exception as exc:
        row = {"key": f"judge:{qid}", "status": "provider_error", "error": f"{type(exc).__name__}: {exc}", "retryable": retryable(exc), "latency_ms": round((time.monotonic() - began) * 1000, 3)}
    jlog(row); return row

def source_gate():
    wave = read(ROOT / "experiments/fcra-wave-1c-combined-vall-v3/freeze-manifest-v1.json")
    controls = read(HERE / "inputs/evaluator-controls-v1.json")
    details = {}
    for qid in IDS:
        packet_path = ROOT / f"experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/{qid}.md"
        rel = str(packet_path.relative_to(ROOT)); assert wave["frozen_artifacts"][rel] == sha(packet_path), qid
        packet = authority(qid); assert packet.startswith("# OFFICIAL AUTHORITY"), qid
        assert packet.count("Source:") >= 3 and "Authority unit A" in packet, qid
        # The frozen controls name the material branches. Each key phrase below must be present
        # in either the exact authority excerpt or its citation/locator line.
        checks = {
            "W1C-DENIAL": ["30 days after receiving a completed application", "principal reason", "15 U.S.C. § 1681m", "enquiries"],
            "W1C-COUNTEROFFER": ["expressly accepts", "15 U.S.C. § 1681a(k)(1)(B)(iv)", "materially less favorable", "before the first transaction"],
            "W1C-ACCOUNT": ["unfavorable change in the terms", "15 U.S.C. § 1681b(a)(3)(A)", "increases the annual percentage rate", "review an account"],
        }[qid]
        missing = [x for x in checks if x.lower() not in packet.lower()]
        assert not missing, f"{qid} missing authority text: {missing}"
        assert controls["questions"][qid]["required_items"] and controls["questions"][qid]["critical_guards"]
        details[qid] = {"packet_sha256": sha(packet_path), "official_only": True, "missing": [], "required_items": len(controls["questions"][qid]["required_items"]), "guards": len(controls["questions"][qid]["critical_guards"])}
    return details

def preflight():
    manifest = freeze_check(); details = source_gate()
    assert manifest["expected_calls"]["total"] == 21
    assert manifest["label_map"]["W1C-DENIAL"]["Candidate A"] != manifest["label_map"]["W1C-COUNTEROFFER"]["Candidate A"]
    for path in (HERE / "source-graph-schema-v1.json", HERE / "applicability-ledger-schema-v1.json", HERE / "final-answer-schema-v1.json"):
        schema = read(path); assert schema["type"] == "object" and schema.get("additionalProperties") is False
    write(HERE / "preflight-v1.json", {"status": "pass", "no_model_calls": True, "source_gate": details, "evaluator_gate": "pass", "separation_gate": "pass", "schema_gate": "pass", "schedule_gate": "pass", "expected_calls": 21})
    return details

def run_all():
    freeze_check(); load_playmaker_provider_env()
    graphs = {}
    failed_graphs = {}
    for qid in IDS:
        passed = False
        for version in range(1, 4):
            g = graph_build(qid, version); a = graph_audit(qid, version, g)
            av = value(a) if a.get("status") == "complete" else {}
            report = {"question_id": qid, "graph_version": version, "graph_status": g.get("status"), "audit_status": a.get("status"), "audit_disposition": av.get("overall_status"), "node_count": len(value(g).get("nodes", [])) if g.get("status") == "complete" else None, "edge_count": len(value(g).get("edges", [])) if g.get("status") == "complete" else None, "supported_node_count": sum(1 for x in av.get("node_reviews", []) if x.get("status") == "supported"), "revised_node_count": sum(1 for x in av.get("node_reviews", []) if x.get("status") == "revise"), "rejected_node_count": sum(1 for x in av.get("node_reviews", []) if x.get("status") == "reject"), "supported_edge_count": sum(1 for x in av.get("edge_reviews", []) if x.get("status") == "supported"), "revised_edge_count": sum(1 for x in av.get("edge_reviews", []) if x.get("status") == "revise"), "rejected_edge_count": sum(1 for x in av.get("edge_reviews", []) if x.get("status") == "reject"), "exact_changes_for_next_version": [x for x in av.get("node_reviews", []) + av.get("edge_reviews", []) if x.get("status") != "supported"]}
            with (HERE / "run-log-v1.md").open("a", encoding="utf-8") as f: f.write("\n" + json.dumps(report, ensure_ascii=False) + "\n")
            print(json.dumps(report), flush=True)
            if g.get("status") == "complete" and a.get("status") == "complete" and av.get("overall_status") == "supported" and all(x.get("status") == "supported" for x in av.get("node_reviews", []) + av.get("edge_reviews", [])):
                graphs[qid] = value(g); passed = True; break
        if not passed:
            failed_graphs[qid] = "failed graph audit after three versions"
            continue
    for qid in IDS:
        if qid not in graphs:
            continue
        c = intermediate(qid, "control")
        t = intermediate(qid, "treatment", graphs[qid])
        assert c.get("status") == "complete" and t.get("status") == "complete", qid
        fc = final(qid, "control", c); ft = final(qid, "treatment", t)
        assert fc.get("status") == "complete" and ft.get("status") == "complete", qid
        j = judge(qid, fc, ft)
        if j.get("status") != "complete": raise RuntimeError(f"judge failed: {qid}")
        parsed = read(ROOT / j["artifact_dir"] / "output.json")
        profiles = {"control": parsed["candidate_b"] if j["treatment_is_candidate_a"] else parsed["candidate_a"], "treatment": parsed["candidate_a"] if j["treatment_is_candidate_a"] else parsed["candidate_b"]}
        for arm in profiles:
            profiles[arm]["weighted_aggregate"] = round(sum(float(profiles[arm][k]) * WEIGHTS[k] for k in WEIGHTS), 3)
        with (HERE / "per-question-results-v1.jsonl").open("a", encoding="utf-8") as f: f.write(json.dumps({"question_id": qid, "profiles": profiles, "preferred": parsed.get("preferred"), "treatment_is_candidate_a": j["treatment_is_candidate_a"]}, ensure_ascii=False) + "\n")
        print(json.dumps({"question_id": qid, "control": profiles["control"], "treatment": profiles["treatment"]}), flush=True)
    write(HERE / "graph-gate-v1.json", {"passed_questions": sorted(graphs), "failed_questions": failed_graphs})
    analyze()

def analyze():
    result_path = HERE / "per-question-results-v1.jsonl"
    results = [json.loads(x) for x in result_path.read_text(encoding="utf-8").splitlines() if x.strip()] if result_path.exists() else []
    pooled = {arm: ({k: round(sum(r["profiles"][arm][k] for r in results) / len(results), 3) for k in list(WEIGHTS) + ["weighted_aggregate"]} if results else None) for arm in ("control", "treatment")}
    gate = read(HERE / "graph-gate-v1.json") if (HERE / "graph-gate-v1.json").exists() else {"passed_questions": [], "failed_questions": {}}
    status = "failed setup; no hypothesis result" if gate["failed_questions"] else "complete; observed quality leader identified"
    out = {"schema_version": 1, "experiment_id": HERE.name, "status": status, "n_questions": len(results), "pooled": pooled, "per_question": results, "graph_gate": gate, "decision_rule": "promising only if all graphs pass, treatment has higher pooled aggregate, no accuracy reduction, no new material error or guard breach, no independent-path loss, and supported ledger conclusions survive finals", "resources": {"expected_fresh_calls": 21}}
    write(HERE / "analysis-v1.json", out)
    return out

def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--phase", choices=["preflight", "run", "analyze"], default="run"); args = parser.parse_args()
    if args.phase == "preflight": print(json.dumps(preflight(), indent=2)); return
    if args.phase == "run": run_all(); return
    print(json.dumps(analyze(), indent=2))

if __name__ == "__main__": main()
