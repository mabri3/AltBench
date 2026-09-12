#!/usr/bin/env python3
from __future__ import annotations
import argparse, importlib.util, json, threading, time
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor,as_completed
from hashlib import sha256
from pathlib import Path
from typing import Any
from altbench.jit_branch_map import BranchMapFact,BranchMapInput,BranchMapSource,reference_warnings,validate_branch_map

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent; PRIOR=ROOT/"experiments/iterative-jit-full-loop-model-effort-v1"
spec=importlib.util.spec_from_file_location("prior_runner",PRIOR/"run_candidates_v1.py"); r=importlib.util.module_from_spec(spec);assert spec.loader;spec.loader.exec_module(r)
FREEZE=HERE/"freeze-manifest-v1.json"; RUN=HERE/"run-v1"; MANIFEST=HERE/"candidate-manifest-v1.jsonl"; LOCK=threading.Lock()

def digest(p:Path)->str:return sha256(p.read_bytes()).hexdigest()
def td(s:str)->str:return sha256(s.encode()).hexdigest()
def read(x:Mapping[str,Any])->str:
 p=ROOT/x["path"]
 if digest(p)!=x["sha256"]:raise RuntimeError(f"frozen artifact changed: {p}")
 return p.read_text()
def load()->dict[str,Any]:
 f=json.loads(FREEZE.read_text())
 if f.get("status")!="frozen":raise RuntimeError("not frozen")
 for p,h in f["frozen_artifacts"].items():
  if digest(ROOT/p)!=h:raise RuntimeError(f"frozen artifact changed: {p}")
 return f
def append(x:Mapping[str,Any])->None:
 with LOCK:
  with MANIFEST.open("a") as h:h.write(json.dumps(dict(x),ensure_ascii=False,sort_keys=True)+"\n")
def latest()->dict[str,dict[str,Any]]:
 out={}
 if MANIFEST.exists():
  for line in MANIFEST.read_text().splitlines():
   if line.strip():x=json.loads(line);out[x["cell_key"]]=x
 return out
def request(q:Mapping[str,Any])->BranchMapInput:
 return BranchMapInput(question=q["question"]+" "+q["decision_requested"],facts=tuple(BranchMapFact(id=f"F{i}",text=x) for i,x in enumerate(q["facts"],1)),sources=tuple(BranchMapSource(id=s["id"],law_family=s["law_family"],authority_type=s["authority_type"],citation=s["citation"],locator=s["locator"],text=read(s)) for s in q["map_sources"]),source_boundary="Use only supplied frozen authority.")
def source_block(req:BranchMapInput)->str:
 return json.dumps([{"id":s.id,"citation":s.citation,"locator":s.locator,"text":s.text} for s in req.sources],ensure_ascii=False)
def norm(x:str)->str:return " ".join(x.split())
def evidence_valid(x:Mapping[str,Any],req:BranchMapInput)->bool:
 sources={s.id:s.text for s in req.sources};facts={f.id for f in req.facts};sid=x.get("source_id");quote=x.get("exact_quote","")
 return sid in sources and bool(norm(quote)) and norm(quote) in norm(sources[sid]) and bool(x.get("fact_ids")) and set(x["fact_ids"])<=facts
def critic_schema()->dict[str,Any]:
 return {"type":"object","properties":{"verdict":{"type":"string","enum":["supported_material_objection","no_supported_material_objection"]},"disputed_claim":{"type":"string"},"source_id":{"type":"string"},"exact_quote":{"type":"string"},"locator":{"type":"string"},"fact_ids":{"type":"array","items":{"type":"string"}},"claimed_contradiction":{"type":"string"},"proposed_correction":{"type":"string"}},"required":["verdict","disputed_claim","source_id","exact_quote","locator","fact_ids","claimed_contradiction","proposed_correction"],"additionalProperties":False}
def advocate_schema()->dict[str,Any]:
 return {"type":"object","properties":{"side":{"type":"string"},"disposition":{"type":"string","enum":["support_assigned_side","concede_assigned_side","mixed"]},"source_id":{"type":"string"},"exact_quote":{"type":"string"},"fact_ids":{"type":"array","items":{"type":"string"}},"analysis":{"type":"string"}},"required":["side","disposition","source_id","exact_quote","fact_ids","analysis"],"additionalProperties":False}
def adjud_schema()->dict[str,Any]:
 return {"type":"object","properties":{"decision":{"type":"string","enum":["uphold_current","accept_objection","unresolved"]},"source_id":{"type":"string"},"exact_quote":{"type":"string"},"fact_ids":{"type":"array","items":{"type":"string"}},"reasoning":{"type":"string"}},"required":["decision","source_id","exact_quote","fact_ids","reasoning"],"additionalProperties":False}
def call(f:Mapping[str,Any],key:str,messages:list[dict[str,str]],schema:dict[str,Any],path:Path)->tuple[dict[str,Any],dict[str,Any]]:
 client=r.build_client(f["candidate"],f["timeout_seconds"]);last=None
 for attempt in range(1,f["maximum_attempts"]+1):
  art=path/f"attempt-{attempt}"
  try:
   value,metrics=r.call(client,messages,schema,art,{})
   return value,{"attempt":attempt,"metrics":metrics,"artifact_dir":str(art.relative_to(ROOT))}
  except Exception as exc:
   last=exc;append({"cell_key":f"{key}:attempt:{attempt}","status":"error","error":f"{type(exc).__name__}: {exc}"})
   if attempt==f["maximum_attempts"] or not r.retryable(exc):raise
   time.sleep(2**attempt)
 raise last
def revision(f,qid,q,req,state,obj,arm,disposition=None):
 extra="DIRECT OBJECTION\n"+json.dumps(obj,ensure_ascii=False) if disposition is None else "ADJUDICATED DISPOSITION\n"+json.dumps(disposition,ensure_ascii=False)+"\nOBJECTION\n"+json.dumps(obj,ensure_ascii=False)
 user=f"{r.question_block(q)}\n\nAUTHORITY\n{read(q['packet'])}\n\nCURRENT STATE\n{json.dumps(state,ensure_ascii=False)}\n\n{extra}"
 val,meta=call(f,f"{qid}:{arm}:revision",[{"role":"system","content":read(f['prompts']['revision-prompt-v1.md'])},{"role":"user","content":user}],r.loop_schema(),RUN/qid/arm/"revision")
 errors=validate_branch_map(val["branch_map"],req);warnings=reference_warnings(val["branch_map"],req)
 if errors:raise RuntimeError("invalid revised map: "+"; ".join(errors))
 return val,meta,list(warnings)
def run_question(f:Mapping[str,Any],qid:str)->None:
 if latest().get(f"{qid}:complete",{}).get("status")=="complete":return
 q=f["questions"][qid];req=request(q);state=json.loads(read(q["shared_state"]));base=RUN/qid
 critic_user=f"{r.question_block(q)}\n\nSOURCE RECORDS\n{source_block(req)}\n\nCURRENT STATE\n{json.dumps(state,ensure_ascii=False)}"
 obj,cm=call(f,f"{qid}:critic",[{"role":"system","content":read(f['prompts']['critic-prompt-v1.md'])},{"role":"user","content":critic_user}],critic_schema(),base/"critic")
 admitted=obj["verdict"]=="supported_material_objection" and evidence_valid(obj,req)
 (base/"objection.json").write_text(json.dumps({"objection":obj,"admitted":admitted},indent=2,ensure_ascii=False)+"\n")
 direct_state=state;direct_meta=None;direct_warn=[]
 if admitted:direct_state,direct_meta,direct_warn=revision(f,qid,q,req,state,obj,"direct-control")
 direct_answer=direct_state["current_answer"].strip();(base/"direct-final.md").write_text(direct_answer)
 decision={"decision":"no_admitted_objection","reasoning":"rollback to shared state"};advocates=[];gated_state=state;gated_meta=None;gated_warn=[]
 if admitted:
  for side,instruction in (("current","Defend the current answer against the objection."),("objection","Defend the objection against the current answer.")):
   u=f"{r.question_block(q)}\n\nAUTHORITY\n{read(q['packet'])}\n\nCURRENT STATE\n{json.dumps(state,ensure_ascii=False)}\n\nOBJECTION\n{json.dumps(obj,ensure_ascii=False)}\n\nASSIGNMENT\n{instruction}"
   av,am=call(f,f"{qid}:advocate:{side}",[{"role":"system","content":read(f['prompts']['advocate-prompt-v1.md'])},{"role":"user","content":u}],advocate_schema(),base/f"advocate-{side}")
   advocates.append({"side":side,"value":av,"evidence_valid":evidence_valid(av,req),"meta":am})
  u=f"{r.question_block(q)}\n\nAUTHORITY\n{read(q['packet'])}\n\nCURRENT STATE\n{json.dumps(state,ensure_ascii=False)}\n\nOBJECTION\n{json.dumps(obj,ensure_ascii=False)}\n\nADVOCATES\n{json.dumps(advocates,ensure_ascii=False)}"
  decision,dm=call(f,f"{qid}:adjudicator",[{"role":"system","content":read(f['prompts']['adjudicator-prompt-v1.md'])},{"role":"user","content":u}],adjud_schema(),base/"adjudicator")
  decision_valid=evidence_valid(decision,req)
  decision={**decision,"evidence_valid":decision_valid,"meta":dm}
  if decision_valid and decision["decision"]=="accept_objection":gated_state,gated_meta,gated_warn=revision(f,qid,q,req,state,obj,"gated-treatment",decision)
 gated_answer=gated_state["current_answer"].strip();(base/"gated-final.md").write_text(gated_answer);(base/"shared-start.md").write_text(state["current_answer"].strip())
 row={"cell_key":f"{qid}:complete","status":"complete","question_id":qid,"objection":obj,"objection_admitted":admitted,"critic_meta":cm,"direct":{"answer_sha256":td(direct_answer),"changed":td(direct_answer)!=td(state['current_answer'].strip()),"meta":direct_meta,"map_warnings":direct_warn},"gated":{"answer_sha256":td(gated_answer),"changed":td(gated_answer)!=td(state['current_answer'].strip()),"adjudication":decision,"advocates":advocates,"meta":gated_meta,"map_warnings":gated_warn},"shared_answer_sha256":td(state["current_answer"].strip()),"artifact_dir":str(base.relative_to(ROOT))}
 append(row);print("QUESTION_DONE "+json.dumps({"qid":qid,"admitted":admitted,"decision":decision.get("decision"),"direct_changed":row["direct"]["changed"],"gated_changed":row["gated"]["changed"]}),flush=True)
def main()->None:
 p=argparse.ArgumentParser();p.add_argument("phase",choices=["preflight","run"]);a=p.parse_args();r.load_playmaker_provider_env();f=load()
 for q in f["questions"].values():
  req=request(q);state=json.loads(read(q["shared_state"]));assert not validate_branch_map(state["branch_map"],req)
 if a.phase=="preflight":print("PREFLIGHT_OK 4 shared states; 4 matched objection packets; 8 final arms; 4 judges; no model calls");return
 with ThreadPoolExecutor(max_workers=4) as pool:
  fs=[pool.submit(run_question,f,qid) for qid in f["questions"]]
  for x in as_completed(fs):x.result()
if __name__=="__main__":main()
