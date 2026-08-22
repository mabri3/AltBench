"""Analyze primary or optional second judgments for the VRP replication."""

from collections import Counter,defaultdict
import json,math,statistics
from pathlib import Path

HERE=Path(__file__).resolve().parent
QUESTIONS=("RB-12","RB-14","RB-15","RB-18","RB-19"); LANES=("luna","gemini")
DIMS=("legal_accuracy","material_issue_coverage","practical_usefulness_actionability","source_support_traceability","communication_quality")

def latest(path):
    out={}
    for line in path.read_text().splitlines():
        if line.strip():
            x=json.loads(line);out[x["cell_key"]]=x
    return out
def mean(v):return round(statistics.fmean(v),3) if v else None
def profile(records,conditions):
    out=[]
    for c in conditions:
        ps=[r["profiles"][c] for r in records]
        out.append({"condition":c,"aggregate":mean([p["aggregate"] for p in ps]),"dimensions":{d:mean([p["dimensions"][d]["score"] for p in ps]) for d in DIMS},"n":len(ps),"headroom":round(100-mean([p["aggregate"] for p in ps]),3)})
    return sorted(out,key=lambda x:x["aggregate"],reverse=True)
def paired(records,a,b):
    ds=[r["profiles"][a]["aggregate"]-r["profiles"][b]["aggregate"] for r in records];m=statistics.fmean(ds);se=statistics.stdev(ds)/math.sqrt(len(ds)) if len(ds)>1 else 0
    return {"contrast":f"{a} - {b}","n":len(ds),"mean_delta":round(m,3),"standard_error":round(se,3),"approx_95_ci":[round(m-1.96*se,3),round(m+1.96*se,3)],"positive":sum(x>0 for x in ds),"zero":sum(x==0 for x in ds),"negative":sum(x<0 for x in ds),"cell_deltas":[round(x,3) for x in ds]}
def main():
    frozen=json.loads((HERE/"freeze-manifest-v1.json").read_text());conditions=frozen["conditions"]
    judgments=[];cells=[]
    for lane in LANES:
        data=latest(HERE/f"judge-manifest-{lane}-v1.jsonl")
        for q in QUESTIONS:
            r=data[f"{lane}:{q}:judge"]
            if r["status"]!="complete":raise RuntimeError("incomplete primary")
            judgments.append(r);cells.append({"lane":lane,"question":q,"preference":r["preference"],"ranking":r["ranking"],"profiles":r["profiles"]})
    pooled=profile(judgments,conditions);gap=round(pooled[0]["aggregate"]-pooled[1]["aggregate"],3);trigger=gap<=0.5
    by_model={lane:profile([r for r in judgments if r["lane"]==lane],conditions) for lane in LANES}
    by_matter={q:profile([r for r in judgments if r["question"]==q],conditions) for q in QUESTIONS}
    states={};findings={}
    transitions={}
    for c in conditions:
        cnt=Counter();mf=[]
        for r in judgments:
            p=r["profiles"][c];cnt.update(x["status"] for x in p["required_issues"])
            mf += [{"lane":r["lane"],"question":r["question"],"finding":x} for x in p["material_findings"]]
        states[c]=dict(cnt);findings[c]=mf
    for c in conditions:
        if c=="oracle:V":continue
        cnt=Counter(); losses=[]
        for r in judgments:
            base_items=r["profiles"]["oracle:V"]["required_issues"]
            arm_items=r["profiles"][c]["required_issues"]
            for before,after in zip(base_items,arm_items,strict=True):
                key=f"{before['status']}_to_{after['status']}";cnt[key]+=1
                if before["status"]=="correct" and after["status"]!="correct":
                    losses.append({"lane":r["lane"],"question":r["question"],"index":after["index"],"to":after["status"],"explanation":after["explanation"]})
        transitions[c]={"counts":dict(cnt),"correct_to_noncorrect":losses}
    candidate={};resources={}
    for lane in LANES:
        lines=[json.loads(x) for x in (HERE/f"candidate-manifest-{lane}-v1.jsonl").read_text().splitlines() if x]
        answered={x["cell_key"]:x for x in lines if x["status"]=="answered"};candidate[lane]={"answered":len(answered),"provider_errors":sum(x["status"]=="provider_error" for x in lines),"retries":sum(x.get("attempt",1)>1 and x["status"]=="answered" for x in lines),"schema_valid":sum(bool(x.get("schema_valid")) for x in answered.values()),"wrapper_deviations":sum(bool(x.get("parse_errors")) for x in answered.values()),"words":sum(x.get("words",0) for x in answered.values()),"latency_ms":round(sum(x.get("latency_ms",0) for x in answered.values()),3)}
        tok=Counter()
        for x in answered.values():
            for k,v in x.get("metrics",{}).items():
                if k.endswith("tokens") and isinstance(v,(int,float)):tok[k]+=v
        resources[lane]={"candidate":candidate[lane],"tokens":dict(tok)}
    result={"schema_version":1,"experiment_id":"oracle-vrp-replication-v1","status":"complete","integrity":{"candidate_successes":sum(x["answered"] for x in candidate.values()),"expected_candidate_successes":130,"primary_judgments":len(judgments),"expected_primary_judgments":10,"provider_errors":sum(x["provider_errors"] for x in candidate.values()),"retries":sum(x["retries"] for x in candidate.values()),"valid":sum(x["answered"] for x in candidate.values())==130 and len(judgments)==10},"primary":{"pooled":pooled,"by_model":by_model,"by_matter":by_matter,"cells":cells,"top_two_gap":gap,"second_judge_triggered":trigger,"required_item_states":states,"required_item_transitions_from_v":transitions,"material_findings":findings,"contrasts":[paired(judgments,"oracle:VRP",b) for b in ("oracle:V","oracle:VR","oracle:VP")]+[paired(judgments,"oracle:VALL","oracle:VRP")]},"resource_use":resources}
    (HERE/"analysis-v1.json").write_text(json.dumps(result,indent=2)+"\n");print(json.dumps({"pooled":pooled,"gap":gap,"trigger":trigger,"integrity":result["integrity"]},indent=2))
if __name__=="__main__":main()
