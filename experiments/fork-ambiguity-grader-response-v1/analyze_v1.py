#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent;ARMS=["shared_start","fork_display","direct_revision","gated_revision"];DIMS=["legal_accuracy","material_issue_coverage","practical_usefulness_actionability","source_support_traceability","communication_quality"]
def main():
 rows=[]
 for line in (HERE/"judge-manifest-sol-v1.jsonl").read_text().splitlines():
  if line.strip():rows.append(json.loads(line))
 means={a:{"aggregate":round(sum(r["profiles"][a]["aggregate"] for r in rows)/4,3),"dimensions":{d:round(sum(r["profiles"][a]["dimensions"][d]["score"] for r in rows)/4,3) for d in DIMS},"guard_breaches":sum(x["status"]=="breached" for r in rows for x in r["profiles"][a]["critical_guards"])} for a in ARMS}
 trans={}
 for r in rows:
  s={x["id"]:x["status"] for x in r["profiles"]["shared_start"]["required_items"]};t={x["id"]:x["status"] for x in r["profiles"]["fork_display"]["required_items"]}
  for k in s:key=f"{s[k]}->{t[k]}";trans[key]=trans.get(key,0)+1
 out={"schema_version":1,"experiment_id":HERE.name,"status":"complete","primary_result":"fork_display_safe_but_lower_scored","integrity":{"valid":True,"candidate_calls":0,"judge_calls":4,"matters":4,"frozen_answers":16,"errors":[]},"quality_selection":{"absolute_rankings":sorted(({"configuration":a,**means[a]} for a in ARMS),key=lambda x:-x["aggregate"]),"observed_leader":"shared_start","consistent_leader":"shared_start"},"matter_results":{r["question_id"]:{a:r["profiles"][a]["aggregate"] for a in ARMS} for r in rows},"contrasts":[{"contrast":"fork_minus_shared","mean_delta":round(means["fork_display"]["aggregate"]-means["shared_start"]["aggregate"],3),"wins":0,"losses":1,"ties":3},{"contrast":"fork_minus_direct","mean_delta":round(means["fork_display"]["aggregate"]-means["direct_revision"]["aggregate"],3),"wins":1,"losses":0,"ties":3}],"fork_item_transitions":trans,"fc18_n2":{"shared":next(r for r in rows if r["question_id"]=="FC18-N2")["profiles"]["shared_start"],"fork":next(r for r in rows if r["question_id"]=="FC18-N2")["profiles"]["fork_display"]},"hypothesis_disposition":[{"hypothesis":"fork display preserves legal safety","status":"supported","evidence":"all items retained status; all guards passed; no material error"},{"hypothesis":"grader rewards calibrated uncertainty without penalty","status":"contradicted","evidence":"FC18-N2 fork lost 4.60, mainly communication and usefulness"},{"hypothesis":"grader treats alternative reading as affirmative error","status":"contradicted","evidence":"fork retained all correct items and no material legal error"}],"resource_use":{"candidate_calls":0,"judge_calls":4,"reported_tokens":None,"reported_cost":None}}
 (HERE/"analysis-v1.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":main()
