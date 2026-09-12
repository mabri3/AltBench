#!/usr/bin/env python3
from __future__ import annotations
import importlib.util,json,threading
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
from typing import Any,Mapping

ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("c",HERE/"run_candidates_v1.py");c=importlib.util.module_from_spec(spec);assert spec.loader;spec.loader.exec_module(c)
prior=ROOT/"experiments/iterative-jit-full-loop-model-effort-v1"
jspec=importlib.util.spec_from_file_location("pj",prior/"run_judges_v1.py");pj=importlib.util.module_from_spec(jspec);assert jspec.loader;jspec.loader.exec_module(pj)
MANIFEST=HERE/"judge-manifest-sol-v1.jsonl";LOCK=threading.Lock()

def rows(path:Path)->dict[str,dict[str,Any]]:
 out={}
 if path.exists():
  for line in path.read_text().splitlines():
   if line.strip():x=json.loads(line);out[x["cell_key"]]=x
 return out
def profile_schema(q:Mapping[str,Any],weights:Mapping[str,float])->dict[str,Any]:return pj.score_schema(q,weights)
def schema(q:Mapping[str,Any],weights:Mapping[str,float],labels:list[str])->dict[str,Any]:
 return {"type":"object","properties":{"candidates":{"type":"object","properties":{x:profile_schema(q,weights) for x in labels},"required":labels,"additionalProperties":False},"ranking":{"type":"array","items":{"type":"string","enum":labels},"minItems":3,"maxItems":3},"comparison":{"type":"string"}},"required":["candidates","ranking","comparison"],"additionalProperties":False}
def run_one(f:Mapping[str,Any],qid:str)->None:
 key=f"{qid}:three-way";existing=rows(MANIFEST)
 if existing.get(key,{}).get("status")=="complete":return
 q=f["questions"][qid];labels=list(f["blind_label_maps"][qid]);base=HERE/"run-v1"/qid
 answers={"shared_start":(base/"shared-start.md").read_text(),"direct_control":(base/"direct-final.md").read_text(),"gated_treatment":(base/"gated-final.md").read_text()}
 shown="\n\n".join(label+"\n"+answers[cell] for label,cell in f["blind_label_maps"][qid].items())
 prompt=f"{c.read(f['prompts']['judge']).rstrip()}\n\nScore all three candidates independently before ranking. Identities are hidden. Do not infer model, arm, process, runtime, or cost. Return every required item and guard exactly once in frozen order. Do not reward length.\n\n{c.r.question_block(q)}\n\nSUPPLIED OFFICIAL AUTHORITY\n{c.read(q['evaluator_authority'])}\n\n{pj.private_material(q)}\n\nCANDIDATES\n{shown}"
 client=c.r.build_client(f["judge"],f["timeout_seconds"]);value,metrics=c.r.call(client,[{"role":"user","content":prompt}],schema(q,f["weights"],labels),HERE/"run-v1"/"judge"/qid,{})
 profiles={}
 for label,cell in f["blind_label_maps"][qid].items():
  p=value["candidates"][label]
  if [x["id"] for x in p["required_items"]]!=q["required_item_ids"]:raise RuntimeError("item order")
  if [x["id"] for x in p["critical_guards"]]!=q["critical_guard_ids"]:raise RuntimeError("guard order")
  p["aggregate"]=round(sum(p["dimensions"][k]["score"]*w for k,w in f["weights"].items()),3);profiles[cell]=p
 row={"cell_key":key,"status":"complete","question_id":qid,"profiles":profiles,"ranking":[f["blind_label_maps"][qid][x] for x in value["ranking"]],"comparison":value["comparison"],"label_map":f["blind_label_maps"][qid],"metrics":metrics}
 with LOCK:
  with MANIFEST.open("a") as h:h.write(json.dumps(row,ensure_ascii=False,sort_keys=True)+"\n")
 print("JUDGE_DONE "+json.dumps({"qid":qid,"scores":{k:v["aggregate"] for k,v in profiles.items()}}),flush=True)
def main()->None:
 c.r.load_playmaker_provider_env();f=c.load()
 with ThreadPoolExecutor(max_workers=4) as pool:
  fs=[pool.submit(run_one,f,qid) for qid in f["questions"]]
  for x in as_completed(fs):x.result()
if __name__=="__main__":main()
