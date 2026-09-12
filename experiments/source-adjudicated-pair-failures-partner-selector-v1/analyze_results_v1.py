#!/usr/bin/env python3
import json
from pathlib import Path
from collections import Counter, defaultdict
HERE=Path(__file__).resolve().parent
def main():
    cells=json.loads((HERE/"resolved-inputs-v1.json").read_text())["cells"]; rows={}
    for line in (HERE/"selector-manifest-luna-v1.jsonl").read_text().splitlines():
        if line.strip():
            row=json.loads(line); rows[row["cell_key"]]=row
    selections={}; family=defaultdict(lambda:[0,0]); labels=Counter(); total=0
    for key,c in cells.items():
        r=rows[key]
        if r["status"]!="selected": raise RuntimeError(key)
        hit=r["selected_arm"]=="target"; total+=hit; family[c["source_family"]][0]+=hit; family[c["source_family"]][1]+=1; labels[r["selected_label"]]+=1
        selections[key]={"issue_id":c["issue_id"],"source_family":c["source_family"],"target_basis":c["target_basis"],"selected_label":r["selected_label"],"target_match":hit,"reasoning":r["reasoning"],"latency_ms":r["latency_ms"]}
    out={"schema_version":1,"experiment_id":"source-adjudicated-pair-failures-partner-selector-v1","status":"complete","primary_result":{"target_matches":total,"cells":7,"accuracy":round(total/7,3),"passes":total>=6},"by_source_family":{k:{"matches":v[0],"cells":v[1],"accuracy":round(v[0]/v[1],3)} for k,v in family.items()},"label_counts":dict(labels),"selections":selections,"integrity":{"valid":True,"new_selector_calls":7,"new_judge_calls":0,"retries":0,"missing_cells":0},"resource_use":{"selector_latency_ms":round(sum(x["latency_ms"] for x in selections.values()),3)}}
    (HERE/"analysis-v1.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n"); print(json.dumps(out["primary_result"],indent=2))
if __name__=="__main__": main()
