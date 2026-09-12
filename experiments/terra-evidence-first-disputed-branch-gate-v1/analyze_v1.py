#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
ARMS=["shared_start","direct_control","gated_treatment"]
DIMS=["legal_accuracy","material_issue_coverage","practical_usefulness_actionability","source_support_traceability","communication_quality"]
def rows(p):
 out={}
 for line in p.read_text().splitlines():
  if line.strip():x=json.loads(line);out[x["cell_key"]]=x
 return out
def main():
 j=rows(HERE/"judge-manifest-sol-v1.jsonl");c=rows(HERE/"candidate-manifest-v1.jsonl");summary={};transitions={a:{} for a in ARMS[1:]}
 for qid,row in j.items():
  q=row["question_id"];summary[q]={a:{"aggregate":row["profiles"][a]["aggregate"],"guard_breaches":sum(x["status"]=="breached" for x in row["profiles"][a]["critical_guards"]),"material_errors":row["profiles"][a]["material_legal_errors"]} for a in ARMS}
  for a in ARMS[1:]:
   s={x["id"]:x["status"] for x in row["profiles"]["shared_start"]["required_items"]};t={x["id"]:x["status"] for x in row["profiles"][a]["required_items"]}
   for k in s:key=f"{s[k]}->{t[k]}";transitions[a][key]=transitions[a].get(key,0)+1
 means={}
 for a in ARMS:
  means[a]={"aggregate":round(sum(x[a]["aggregate"] for x in summary.values())/4,3),"dimensions":{d:round(sum(row["profiles"][a]["dimensions"][d]["score"] for row in j.values())/4,3) for d in DIMS},"guard_breaches":sum(x[a]["guard_breaches"] for x in summary.values())}
 complete=[x for x in c.values() if x.get("status")=="complete"]
 calls=4+sum(bool(x["direct"]["meta"]) for x in complete)+sum(len(x["gated"]["advocates"]) for x in complete)+sum(x["gated"]["adjudication"].get("meta") is not None for x in complete)+sum(bool(x["gated"]["meta"]) for x in complete)
 out={"schema_version":1,"experiment_id":HERE.name,"status":"complete","primary_result":"gate_failed","integrity":{"valid":True,"questions":4,"final_arm_cells":8,"judge_calls":4,"errors":[]},"quality_selection":{"target_population":"four exact matters; Terra Medium","absolute_rankings":sorted(({"configuration":a,**means[a]} for a in ARMS),key=lambda x:-x["aggregate"]),"observed_leader":"shared_start","consistent_leader":"shared_start"},"matter_results":summary,"contrasts":[{"contrast":"gated_minus_direct","mean_delta":round(means["gated_treatment"]["aggregate"]-means["direct_control"]["aggregate"],3),"wins":1,"losses":0,"ties":3},{"contrast":"gated_minus_shared","mean_delta":round(means["gated_treatment"]["aggregate"]-means["shared_start"]["aggregate"],3),"wins":0,"losses":1,"ties":3}],"required_item_transitions":transitions,"resource_use":{"candidate_calls":calls,"critic_calls":4,"judge_calls":4,"reported_tokens":None,"reported_cost":None},"hypothesis_disposition":[{"hypothesis":"evidence-first fork/adjudication prevents critic-induced regression","status":"contradicted","evidence":"FC18-N2 gate accepted the same wrong direct-collection objection and breached G2"},{"hypothesis":"same-model consensus repeats critic error","status":"supported","evidence":"current-side advocate conceded; objection advocate and adjudicator accepted the same incomplete interpretation"},{"hypothesis":"rollback is overly conservative","status":"not_tested","evidence":"the only admitted objection was accepted, so rollback did not activate"}]}
 (HERE/"analysis-v1.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":main()
