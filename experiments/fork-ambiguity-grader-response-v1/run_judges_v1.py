#!/usr/bin/env python3
from __future__ import annotations
import argparse,importlib.util,json,threading,time
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor,as_completed
from hashlib import sha256
from pathlib import Path
from typing import Any

ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;FREEZE=HERE/"freeze-manifest-v1.json";MANIFEST=HERE/"judge-manifest-sol-v1.jsonl";LOCK=threading.Lock()
BASE=ROOT/"experiments/terra-evidence-first-disputed-branch-gate-v1"
spec=importlib.util.spec_from_file_location("c",BASE/"run_candidates_v1.py");c=importlib.util.module_from_spec(spec);assert spec.loader;spec.loader.exec_module(c)
jspec=importlib.util.spec_from_file_location("pj",BASE/"run_judges_v1.py");pj=importlib.util.module_from_spec(jspec);assert jspec.loader;jspec.loader.exec_module(pj)
def digest(p):return sha256(p.read_bytes()).hexdigest()
def read(x):
 p=ROOT/x["path"]
 if digest(p)!=x["sha256"]:raise RuntimeError(f"frozen artifact changed: {p}")
 return p.read_text()
def load():
 f=json.loads(FREEZE.read_text())
 if f.get("status")!="frozen":raise RuntimeError("not frozen")
 for p,h in f["frozen_artifacts"].items():
  if digest(ROOT/p)!=h:raise RuntimeError(f"frozen artifact changed: {p}")
 return f
def rows():
 out={}
 if MANIFEST.exists():
  for line in MANIFEST.read_text().splitlines():
   if line.strip():x=json.loads(line);out[x["cell_key"]]=x
 return out
def schema(q:Mapping[str,Any],weights:Mapping[str,float],labels:list[str]):
 return {"type":"object","properties":{"candidates":{"type":"object","properties":{x:pj.profile_schema(q,weights) for x in labels},"required":labels,"additionalProperties":False},"ranking":{"type":"array","items":{"type":"string","enum":labels},"minItems":4,"maxItems":4},"comparison":{"type":"string"}},"required":["candidates","ranking","comparison"],"additionalProperties":False}
def run_one(f,qid):
 if rows().get(qid,{}).get("status")=="complete":return
 q=f["questions"][qid];labels=list(f["blind_label_maps"][qid]);shown="\n\n".join(label+"\n"+read(q["answers"][arm]) for label,arm in f["blind_label_maps"][qid].items())
 prompt=f"{read(f['judge_prompt']).rstrip()}\n\nScore all four candidates independently before ranking. Candidate identities are hidden. Do not infer process, model, arm, or experiment. Assess calibrated uncertainty as part of accuracy, usefulness, and communication; do not reward or punish uncertainty merely because it is present. Return every required item and guard exactly once in frozen order.\n\n{c.r.question_block(q)}\n\nSUPPLIED OFFICIAL AUTHORITY\n{read(q['evaluator_authority'])}\n\n{pj.pj.private_material(q)}\n\nCANDIDATES\n{shown}"
 client=c.r.build_client(f["judge"],f["timeout_seconds"]);last=None
 for attempt in range(1,f["maximum_attempts"]+1):
  art=HERE/"run-v1"/"judge"/qid/f"attempt-{attempt}"
  try:
   value,metrics=c.r.call(client,[{"role":"user","content":prompt}],schema(q,f["weights"],labels),art,{})
   break
  except Exception as exc:
   last=exc
   if attempt==f["maximum_attempts"] or not c.r.retryable(exc):raise
   time.sleep(2**attempt)
 profiles={}
 for label,arm in f["blind_label_maps"][qid].items():
  p=value["candidates"][label]
  if [x["id"] for x in p["required_items"]]!=q["required_item_ids"]:raise RuntimeError("item order")
  if [x["id"] for x in p["critical_guards"]]!=q["critical_guard_ids"]:raise RuntimeError("guard order")
  p["aggregate"]=round(sum(p["dimensions"][k]["score"]*w for k,w in f["weights"].items()),3);profiles[arm]=p
 row={"cell_key":qid,"status":"complete","question_id":qid,"profiles":profiles,"ranking":[f["blind_label_maps"][qid][x] for x in value["ranking"]],"comparison":value["comparison"],"label_map":f["blind_label_maps"][qid],"metrics":metrics}
 with LOCK:
  with MANIFEST.open("a") as h:h.write(json.dumps(row,ensure_ascii=False,sort_keys=True)+"\n")
 print("JUDGE_DONE "+json.dumps({"qid":qid,"scores":{a:p["aggregate"] for a,p in profiles.items()}}),flush=True)
def main():
 p=argparse.ArgumentParser();p.add_argument("phase",choices=["preflight","run"]);a=p.parse_args();c.r.load_playmaker_provider_env();f=load()
 assert len(f["questions"])==4 and all(len(q["answers"])==4 for q in f["questions"].values())
 if a.phase=="preflight":print("PREFLIGHT_OK 4 matters; 16 frozen answers; 4 balanced blind judgments; 0 candidate calls");return
 with ThreadPoolExecutor(max_workers=4) as pool:
  fs=[pool.submit(run_one,f,qid) for qid in f["questions"]]
  for x in as_completed(fs):x.result()
if __name__=="__main__":main()
