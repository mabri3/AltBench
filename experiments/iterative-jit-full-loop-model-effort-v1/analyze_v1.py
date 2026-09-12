#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
from collections import defaultdict

HERE=Path(__file__).resolve().parent
QIDS=["W1CCOUNTEROFFER-N4","FC18-N2","CX-17","FC-18"]
MODELS=["luna-medium","terra-medium","terra-high"]

def rows(path):
 out={}
 for line in path.read_text().splitlines():
  if line.strip():
   r=json.loads(line); out[r["cell_key"]]=r
 return out

def main():
 judge=rows(HERE/"judge-manifest-sol-v1.jsonl"); cand=rows(HERE/"candidate-manifest-v1.jsonl"); repair=rows(HERE/"candidate-manifest-w1-source-id-repair-v2.jsonl")
 cells={}; means={}; deltas={}
 for q in QIDS:
  cells[q]={}
  for m in MODELS:
   a=judge[f"final:{q}:{m}:one-pass"]; b=judge[f"final:{q}:{m}:full-loop"]
   source=repair if q==QIDS[0] else cand; loop=source[f"{q}:{m}:full-loop"]
   cells[q][m]={"one_pass":a["aggregate"],"full_loop":b["aggregate"],"delta":round(b["aggregate"]-a["aggregate"],3),"one_pass_guard_breaches":sum(x["status"]=="breached" for x in a["profile"]["critical_guards"]),"full_loop_guard_breaches":sum(x["status"]=="breached" for x in b["profile"]["critical_guards"]),"iterations":loop["iterations"],"verifier_calls":loop["verifier_calls"],"forks":loop["forks"],"completion":loop["completion"]}
 for m in MODELS:
  means[m]={}
  for arm,key in (("one_pass","one_pass"),("full_loop","full_loop")):
   means[m][arm]=round(sum(cells[q][m][key] for q in QIDS)/4,3)
  means[m]["delta"]=round(means[m]["full_loop"]-means[m]["one_pass"],3)
 for q in QIDS: deltas[q]=round(sum(cells[q][m]["delta"] for m in MODELS)/3,3)
 hashes=defaultdict(list)
 for x in judge.values(): hashes[x["answer_sha256"]].append(x["aggregate"])
 repeated=[max(v)-min(v) for v in hashes.values() if len(v)>1]
 out={"final_cells":cells,"model_means":means,"mean_delta_by_question":deltas,"positive_pairs":sum(cells[q][m]["delta"]>0 for q in QIDS for m in MODELS),"negative_pairs":sum(cells[q][m]["delta"]<0 for q in QIDS for m in MODELS),"full_loop_guard_breach_cells":sum(cells[q][m]["full_loop_guard_breaches"]>0 for q in QIDS for m in MODELS),"valid_candidate_calls":{"one_pass":36,"full_loop_main":sum(cells[q][m]["iterations"] for q in QIDS for m in MODELS),"full_loop_verifier":sum(cells[q][m]["verifier_calls"] for q in QIDS for m in MODELS),"full_loop_fork":sum(2*cells[q][m]["forks"] for q in QIDS for m in MODELS)},"invalid_w1_v1_calls_preserved":9,"judge_calls":len(judge),"same_answer_repeat_judge_range":{"minimum":round(min(repeated),3),"maximum":round(max(repeated),3)},"quality_leader":{"configuration":"luna-medium:one-pass","mean":means["luna-medium"]["one_pass"]}}
 (HERE/"analysis-v1.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")

if __name__=="__main__": main()
