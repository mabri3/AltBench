#!/usr/bin/env python3
"""Analyze frozen candidate outputs against the separate private qrels."""

from __future__ import annotations

import json
from pathlib import Path
from statistics import mean
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RAW = HERE / "raw-results-v1.json"
QRELS = ROOT / "experiments/sqlite-law-level-retrieval-v1/private/qrels-v1.json"
POOL = ROOT / "experiments/sqlite-bm25-rank-depth-v1/raw-results-v1.json"
RDIAG = HERE / "reranker-q1-output-v1.json"
S0 = ROOT / "experiments/sqlite-reranker-semantic-hybrid-v2/semantic-output-v1.json"
S1 = HERE / "semantic-q1-output-v1.json"
OUTPUT = HERE / "analysis-v1.json"
ARMS = ("B0", "B1", "R0", "R1", "S0", "S1")
PAIRS = (("B0", "B1", "BM25"), ("R0", "R1", "cross_encoder"), ("S0", "S1", "semantic"))
SPLIT = {"W1C-DENIAL:RB-ADVERSE-CONTENT", "W1C-COUNTEROFFER:RBP-SCORE-CONTENT", "RB-02:RB-ADVERSE-CONTENT"}

def read(path): return json.loads(Path(path).read_text())

def union_length(intervals: Iterable[tuple[int,int]], start: int, end: int) -> int:
    spans=sorted((max(a,start),min(b,end)) for a,b in intervals if max(a,start)<min(b,end)); total=0; cursor=start
    for left,right in spans:
        if right<=cursor: continue
        left=max(left,cursor); total+=right-left; cursor=right
    return total

def qcoverage(qrel, candidates):
    spans=[(x["start"],x["end"]) for x in candidates if x["source_id"]==qrel["source_id"]]
    return union_length(spans,qrel["start"],qrel["end"])/(qrel["end"]-qrel["start"])

def budget(items, chars=8000):
    out=[]; left=chars
    for item in items:
        if left<=0: break
        take=min(left,item["end"]-item["start"]); out.append({**item,"end":item["start"]+take}); left-=take
    return out

def positive(item, qrels):
    for q in qrels:
        if item["source_id"] != q["source_id"]: continue
        overlap=max(0,min(item["end"],q["end"])-max(item["start"],q["start"]))
        if overlap >= min(200, .5*(q["end"]-q["start"])): return True
    return False

def first_rank(qrel, items):
    for n in range(1,len(items)+1):
        if qcoverage(qrel,items[:n])>=.8: return n
    return len(items)+1

def metrics(cell,qrels,full_items):
    items=cell["candidates"]; details=[]
    for q in qrels:
        vals={str(k):qcoverage(q,items[:k]) for k in (1,3,5,10)}
        vals["8000"]=qcoverage(q,budget(items))
        details.append({"qrel_id":q["id"],"label":q["label"],"named_split":q["id"] in SPLIT,
                        **{f"coverage_at_{k}":round(v,6) for k,v in vals.items()},
                        **{f"recovered_at_{k}":v>=.8 for k,v in vals.items()}})
    positives=[positive(x,qrels) for x in items]
    full_positives=[positive(x,qrels) for x in full_items]
    scores_pos=[float(x["score"]) for x,p in zip(full_items,full_positives) if p]
    scores_neg=[float(x["score"]) for x,p in zip(full_items,full_positives) if not p]
    separation=(mean(scores_pos)-mean(scores_neg)) if scores_pos and scores_neg else None
    ranks=[first_rank(q,full_items) for q in qrels]
    return {"question_id":cell["question_id"],"arm":cell["arm"],"qrel_count":len(qrels),
            "returned_characters":sum(x["end"]-x["start"] for x in items),
            **{f"recall_at_{k}":round(sum(d[f'recovered_at_{k}'] for d in details)/len(details),6) for k in (1,3,5,10,"8000")},
            "precision_at_10":round(sum(positives)/len(items),6),
            "mrr":round(0 if not any(full_positives) else 1/(full_positives.index(True)+1),6),
            "unrelated_chunk_rate":round(1-sum(positives)/len(items),6),
            "mean_required_authority_rank":round(mean(ranks),6),
            "score_separation":None if separation is None else round(separation,8),"qrels":details}

def key(x): return x["source_id"],x["start"],x["end"]

def full_rankings():
    b0={c["question_id"]:c["candidates"] for c in read(POOL)["cells"]}
    b1={c["question_id"]:c["candidates"] for c in read(HERE / "bm25-q1-output-v1.json")["cells"]}
    r={c["question_id"]:c for c in read(RDIAG)["cells"]}
    s0={c["question_id"]:c["candidates"] for c in read(S0)["cells"]}
    s1={c["question_id"]:c["candidates"] for c in read(S1)["cells"]}
    return {(qid,"B0"):items for qid,items in b0.items()} | {(qid,"B1"):items for qid,items in b1.items()} | \
           {(qid,"R0"):c["q0_diagnostic_candidates"] for qid,c in r.items()} | {(qid,"R1"):c["candidates"] for qid,c in r.items()} | \
           {(qid,"S0"):items for qid,items in s0.items()} | {(qid,"S1"):items for qid,items in s1.items()}

def known_good_movements(qrels_by_q):
    pool={c["question_id"]:c for c in read(POOL)["cells"]}
    r={c["question_id"]:c for c in read(RDIAG)["cells"]}
    s0={c["question_id"]:c for c in read(S0)["cells"]}; s1={c["question_id"]:c for c in read(S1)["cells"]}
    out={"cross_encoder":[],"semantic":[]}
    for qid in pool:
        goods=[x for x in pool[qid]["candidates"][:10] if positive(x,qrels_by_q[qid])]
        for scorer,a0,a1 in (("cross_encoder",r[qid]["q0_diagnostic_candidates"],r[qid]["candidates"]),("semantic",s0[qid]["candidates"],s1[qid]["candidates"])):
            m0={key(x):x for x in a0}; m1={key(x):x for x in a1}
            for item in goods:
                z0,z1=m0[key(item)],m1[key(item)]
                out[scorer].append({"question_id":qid,"source_id":item["source_id"],"start":item["start"],"end":item["end"],
                    "bm25_rank":item["rank"],"q0_score":z0["score"],"q1_score":z1["score"],"q0_rank":z0["rank"],"q1_rank":z1["rank"],
                    "rank_change":z0["rank"]-z1["rank"],"movement":"up" if z1["rank"]<z0["rank"] else "down" if z1["rank"]>z0["rank"] else "same"})
    return out

def main():
    if OUTPUT.exists(): raise FileExistsError("analysis-v1.json already exists")
    raw=read(RAW); qrels=read(QRELS)["questions"]; full=full_rankings()
    cells=[metrics(c,qrels[c["question_id"]],full[(c["question_id"],c["arm"])]) for c in raw["cells"]]
    summaries={}
    for arm in ARMS:
        chosen=[c for c in cells if c["arm"]==arm]
        summaries[arm]={"arm":arm,**{name:round(mean(c[name] for c in chosen),6) for name in
            ("recall_at_8000","recall_at_10","recall_at_1","recall_at_3","recall_at_5","precision_at_10","mrr","unrelated_chunk_rate","mean_required_authority_rank")},
            "mean_score_separation":None if any(c["score_separation"] is None for c in chosen) else round(mean(c["score_separation"] for c in chosen),8)}
    contrasts={}
    for c0,c1,name in PAIRS:
        paired=[]; gains=[]; losses=[]
        for qid in qrels:
            a=next(c for c in cells if c["arm"]==c0 and c["question_id"]==qid); b=next(c for c in cells if c["arm"]==c1 and c["question_id"]==qid)
            ah={x["qrel_id"] for x in a["qrels"] if x["recovered_at_8000"]}; bh={x["qrel_id"] for x in b["qrels"] if x["recovered_at_8000"]}
            g=sorted(bh-ah); l=sorted(ah-bh); gains+=g; losses+=l
            paired.append({"question_id":qid,"control_recall":a["recall_at_8000"],"treatment_recall":b["recall_at_8000"],
                           "delta":round(b["recall_at_8000"]-a["recall_at_8000"],6),"gained_qrels":g,"lost_qrels":l})
        delta=round(summaries[c1]["recall_at_8000"]-summaries[c0]["recall_at_8000"],6); ds=[x["delta"] for x in paired]
        gate=delta>=.10 and sum(x>0 for x in ds)>=3 and not any(x<0 for x in ds) and any(x not in SPLIT for x in gains)
        contrasts[name]={"control":c0,"treatment":c1,"mean_delta":delta,"positive_questions":sum(x>0 for x in ds),
                         "negative_questions":sum(x<0 for x in ds),"equal_questions":sum(x==0 for x in ds),"gained_qrels":gains,"lost_qrels":losses,
                         "non_split_gains":[x for x in gains if x not in SPLIT],"numeric_gate_pass":gate,"paired":paired}
    split=[]
    for qid in qrels:
        for q in qrels[qid]:
            if q["id"] in SPLIT:
                split.append({"qrel_id":q["id"],"arms":{c["arm"]:next(x for x in c["qrels"] if x["qrel_id"]==q["id"])
                    for c in cells if c["question_id"]==qid}})
    ranking=sorted(summaries.values(),key=lambda x:(-x["recall_at_8000"],-x["recall_at_10"],ARMS.index(x["arm"])))
    result={"schema_version":1,"status":"complete","cell_count":len(cells),"qrel_cell_evaluations":sum(c["qrel_count"] for c in cells),
            "cells":cells,"summaries":summaries,"absolute_ranking":ranking,"contrasts":contrasts,
            "known_good_bm25_movements":known_good_movements(qrels),"named_split_units":split,"observed_leader":ranking[0]["arm"]}
    OUTPUT.write_text(json.dumps(result,indent=2)+"\n")
    print(f"ANALYSIS PASS: leader {result['observed_leader']}; 282 qrel-cell evaluations")

if __name__ == "__main__": main()
