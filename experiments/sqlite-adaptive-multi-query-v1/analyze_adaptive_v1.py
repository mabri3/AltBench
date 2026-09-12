#!/usr/bin/env python3
"""Evaluate frozen packets against separate qrels and trace mechanism failures."""

from __future__ import annotations

import json
from pathlib import Path
from statistics import mean

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
RAW=HERE/"raw-results-v1.json"; TRACE=HERE/"model-trace-v1.json"
QRELS=ROOT/"experiments/sqlite-law-level-retrieval-v1/private/qrels-v1.json"
OUTPUT=HERE/"analysis-v1.json"; REVIEW=HERE/"qrel-review-v1.json"
ORDER=("W1C-DENIAL","W1C-COUNTEROFFER","RB-02","FCRA-AN-01")
SPLIT={"W1C-DENIAL:RB-ADVERSE-CONTENT","W1C-COUNTEROFFER:RBP-SCORE-CONTENT","RB-02:RB-ADVERSE-CONTENT"}

def read(path): return json.loads(Path(path).read_text())

def union_length(spans,start,end,source_id):
    clipped=sorted((max(x["start"],start),min(x["end"],end)) for x in spans if x["source_id"]==source_id and max(x["start"],start)<min(x["end"],end))
    total=0; cursor=start
    for left,right in clipped:
        if right<=cursor: continue
        left=max(left,cursor); total+=right-left; cursor=right
    return total

def qcoverage(qrel,spans): return union_length(spans,qrel["start"],qrel["end"],qrel["source_id"])/(qrel["end"]-qrel["start"])

def relevant_characters(spans,qrels):
    total=0
    for span in spans:
        qs=[q for q in qrels if q["source_id"]==span["source_id"]]
        clipped=[]
        for q in qs:
            left=max(span["start"],q["start"]); right=min(span["end"],q["end"])
            if left<right: clipped.append((left,right))
        clipped.sort(); cursor=span["start"]
        for left,right in clipped:
            if right<=cursor: continue
            left=max(left,cursor); total+=right-left; cursor=right
    return total

def intermediate_spans(attempt):
    spans=[]
    for call in attempt["calls"]:
        result=call.get("tool_result") or {}
        if result.get("operation")=="search_sources":
            for operation in result.get("results",[]):
                if operation.get("ok"): spans.extend({k:x[k] for k in ("source_id","start","end")} for x in operation.get("results",[]))
        elif result.get("operation")=="read_source":
            spans.extend({k:x[k] for k in ("source_id","start","end")} for x in result.get("results",[]) if x.get("ok"))
    return spans

def resources(attempts,qid):
    selected=[x for x in attempts if x["question_id"]==qid]; calls=[c for x in selected for c in x["calls"]]
    searches=[]; reads=[]; failures=[]
    for call in calls:
        parsed=call.get("parsed_action") or {}
        searches.extend(x.get("query","") for x in parsed.get("searches",[]))
        reads.extend({k:x.get(k) for k in ("source_id","start","end")} for x in parsed.get("reads",[]))
        if call.get("error"): failures.append(call["error"])
        result=call.get("tool_result") or {}
        if result.get("ok") is False: failures.append(result.get("error","tool failure"))
        for x in result.get("results",[]) if isinstance(result.get("results"),list) else []:
            if isinstance(x,dict) and x.get("ok") is False: failures.append(x.get("error","tool failure"))
    def metric_sum(names):
        values=[]
        for call in calls:
            for name in names:
                value=(call.get("metrics") or {}).get(name)
                if isinstance(value,(int,float)) and not isinstance(value,bool): values.append(value); break
        return sum(values) if values else None
    return {"attempts":len(selected),"model_calls":len(calls),"search_queries":searches,"search_operations":sum(x["search_operations"] for x in selected),
            "source_reads":reads,"read_operations":sum(x["read_operations"] for x in selected),"packet_submissions":sum(x["packet_submissions"] for x in selected),
            "reported_input_tokens":metric_sum(("input_tokens","prompt_tokens")),"reported_output_tokens":metric_sum(("output_tokens","completion_tokens")),
            "reported_total_tokens":metric_sum(("total_tokens",)),"reported_cost":metric_sum(("cost","reported_cost")),
            "call_latency_ms":round(sum(float(c["latency_ms"]) for c in calls),3),"technical_or_tool_failures":failures}

def main():
    if OUTPUT.exists() or REVIEW.exists(): raise FileExistsError("analysis output already exists")
    raw=read(RAW); qrels=read(QRELS)["questions"]; trace=read(TRACE); attempts=trace["attempts"]
    cells=[]; rows=[]
    for cell in raw["cells"]:
        qs=qrels[cell["question_id"]]; spans=cell["spans"]; details=[]
        for q in qs:
            coverage=qcoverage(q,spans); detail={"qrel_id":q["id"],"label":q["label"],"coverage":round(coverage,6),"recovered":coverage>=.8,"named_split":q["id"] in SPLIT}
            details.append(detail); rows.append({"question_id":cell["question_id"],"arm":cell["arm"],**detail})
        relevant=relevant_characters(spans,qs); total=cell["packet_characters"]
        cells.append({"question_id":cell["question_id"],"arm":cell["arm"],"valid_packet":cell["status"]=="valid_packet","qrel_count":len(qs),
                      "recall":round(sum(x["recovered"] for x in details)/len(details),6),"packet_characters":total,"relevant_characters":relevant,
                      "span_precision":round(relevant/total,6) if total else 0.0,"unrelated_text_rate":round(1-relevant/total,6) if total else 1.0,
                      "source_diversity":len({x["source_id"] for x in spans}),"qrels":details})
    transitions=[]
    latest={qid:max((x for x in attempts if x["question_id"]==qid),key=lambda x:x["attempt"]) for qid in ORDER}
    intermediate={qid:intermediate_spans(latest[qid]) for qid in ORDER}
    for qid in ORDER:
        control=next(c for c in cells if c["question_id"]==qid and c["arm"]=="B0"); treatment=next(c for c in cells if c["question_id"]==qid and c["arm"]=="A1")
        for q in qrels[qid]:
            c=next(x for x in control["qrels"] if x["qrel_id"]==q["id"]); t=next(x for x in treatment["qrels"] if x["qrel_id"]==q["id"])
            transition=("recovered_to_recovered" if c["recovered"] and t["recovered"] else "recovered_to_missed" if c["recovered"] else "missed_to_recovered" if t["recovered"] else "missed_to_missed")
            inter=qcoverage(q,intermediate[qid]);
            failure="none" if t["recovered"] else "intermediate_to_final_transfer" if inter>=.8 else "query_to_retriever_or_planning" if inter==0 else "partial_retrieval_or_selection"
            transitions.append({"question_id":qid,"qrel_id":q["id"],"label":q["label"],"transition":transition,"control_coverage":c["coverage"],
                                "treatment_coverage":t["coverage"],"intermediate_coverage":round(inter,6),"failure_stage":failure,"named_split":q["id"] in SPLIT})
    summaries={arm:{"arm":arm,"mean_recall":round(mean(c["recall"] for c in cells if c["arm"]==arm),6),
                    "mean_precision":round(mean(c["span_precision"] for c in cells if c["arm"]==arm),6),
                    "mean_unrelated_text_rate":round(mean(c["unrelated_text_rate"] for c in cells if c["arm"]==arm),6),
                    "mean_packet_characters":round(mean(c["packet_characters"] for c in cells if c["arm"]==arm),3)} for arm in ("B0","A1")}
    paired=[]
    for qid in ORDER:
        c=next(x for x in cells if x["question_id"]==qid and x["arm"]=="B0"); t=next(x for x in cells if x["question_id"]==qid and x["arm"]=="A1")
        paired.append({"question_id":qid,"control_recall":c["recall"],"treatment_recall":t["recall"],"delta":round(t["recall"]-c["recall"],6)})
    gains=[x for x in transitions if x["transition"]=="missed_to_recovered"]; losses=[x for x in transitions if x["transition"]=="recovered_to_missed"]
    delta=round(summaries["A1"]["mean_recall"]-summaries["B0"]["mean_recall"],6); ds=[x["delta"] for x in paired]
    numeric_gate=delta>=.10 and sum(x>0 for x in ds)>=3 and not any(x<0 for x in ds) and any(not x["named_split"] for x in gains) and all(c["valid_packet"] for c in cells if c["arm"]=="A1")
    result={"schema_version":1,"status":"complete","cell_count":len(cells),"qrel_cell_evaluations":len(rows),"transition_count":len(transitions),
            "cells":cells,"summaries":summaries,"paired":paired,"mean_recall_delta":delta,"transitions":transitions,
            "gained_qrels":[x["qrel_id"] for x in gains],"lost_qrels":[x["qrel_id"] for x in losses],
            "named_split_units":[x for x in transitions if x["named_split"]],"resources":{qid:resources(attempts,qid) for qid in ORDER},
            "numeric_advancement_gate":numeric_gate,"manual_no_material_loss_gate":"pending","observed_leader":"A1" if summaries["A1"]["mean_recall"]>summaries["B0"]["mean_recall"] else "B0"}
    OUTPUT.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    REVIEW.write_text(json.dumps({"schema_version":1,"status":"complete qrel-cell review","row_count":len(rows),"rows":rows},indent=2,ensure_ascii=False)+"\n")
    print(f"ANALYSIS PASS: {result['observed_leader']} leads; delta {delta:+.6f}; {len(rows)} qrel-cell evaluations")

if __name__=="__main__": main()
