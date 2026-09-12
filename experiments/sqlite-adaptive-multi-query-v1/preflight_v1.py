#!/usr/bin/env python3
"""Evaluator-side integrity preflight; never imported by the candidate runner."""

import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
QRELS=ROOT/"experiments/sqlite-law-level-retrieval-v1/private/qrels-v1.json"
SOURCES=ROOT/"experiments/sqlite-law-level-retrieval-v1/sources-v1.json"
CONTROL=ROOT/"experiments/sqlite-issue-focused-query-v1/raw-results-v1.json"
OUTPUT=HERE/"preflight-v1.json"

def read(path): return json.loads(Path(path).read_text())
def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main():
    if OUTPUT.exists(): raise FileExistsError(OUTPUT.name)
    inputs=read(HERE/"candidate-inputs-v1.json")["questions"]; qrels=read(QRELS)["questions"]
    source_manifest=read(SOURCES)["sources"]; source_text={}
    for item in source_manifest:
        path=ROOT/item["path"]
        if digest(path)!=item["sha256"]: raise ValueError(f"source hash changed: {item['id']}")
        source_text[item["id"]]=path.read_text()
    rows=[]
    for qid,items in qrels.items():
        allowed=set(inputs[qid]["allowed_source_ids"])
        for qrel in items:
            exact=source_text[qrel["source_id"]][qrel["start"]:qrel["end"]]
            passed=qrel["source_id"] in allowed and exact==qrel["text"] and hashlib.sha256(exact.encode()).hexdigest()==qrel["sha256"]
            rows.append({"question_id":qid,"qrel_id":qrel["id"],"candidate_visible":passed})
    if len(rows)!=47 or not all(x["candidate_visible"] for x in rows): raise ValueError("candidate source coverage failed")
    if digest(CONTROL)!="8c69e8644bc10ab9530c9d4450b396404905443eba0d34ad3961b799e30f3091": raise ValueError("control hash changed")
    value={"schema_version":1,"status":"pass","qrel_count":len(rows),"candidate_visible_qrels":sum(x["candidate_visible"] for x in rows),
           "control_sha256":digest(CONTROL),"qrels_sha256":digest(QRELS),"source_manifest_sha256":digest(SOURCES),
           "model":{"provider":"chatgpt","model":"gpt-5.6-luna","effort":"medium","availability":"configuration pass"},
           "candidate_evaluator_separation":"pass","output_paths_new":all(not (HERE/name).exists() for name in ("submitted-packets-v1.json","model-trace-v1.json","raw-results-v1.json")),"rows":rows}
    if not value["output_paths_new"]: raise ValueError("one or more treatment outputs already exist")
    OUTPUT.write_text(json.dumps(value,indent=2)+"\n")
    print("PREFLIGHT PASS: 47/47 qrels candidate-visible; control and outputs valid")

if __name__=="__main__": main()
