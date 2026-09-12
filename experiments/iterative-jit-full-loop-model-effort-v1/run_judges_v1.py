#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import random
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any, Mapping

HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]
spec=importlib.util.spec_from_file_location("candidate_v1",HERE/"run_candidates_v1.py")
r=importlib.util.module_from_spec(spec); assert spec.loader; spec.loader.exec_module(r)
JUDGE_MANIFEST=HERE/"judge-manifest-sol-v1.jsonl"


def rows(path: Path) -> dict[str,dict[str,Any]]:
    out={}
    for line in path.read_text().splitlines():
        if line.strip():
            row=json.loads(line); out[row["cell_key"]]=row
    return out


def score_schema(q: Mapping[str,Any], weights: Mapping[str,float]) -> dict[str,Any]:
    score={"type":"object","properties":{"score":{"type":"number","minimum":0,"maximum":100},"rationale":{"type":"string"}},"required":["score","rationale"],"additionalProperties":False}
    item={"type":"object","properties":{"id":{"type":"string","enum":q["required_item_ids"]},"status":{"type":"string","enum":["correct","partial","incorrect","not_addressed"]},"explanation":{"type":"string"}},"required":["id","status","explanation"],"additionalProperties":False}
    guard={"type":"object","properties":{"id":{"type":"string","enum":q["critical_guard_ids"]},"status":{"type":"string","enum":["passed","breached"]},"explanation":{"type":"string"},"exact_answer_text":{"type":"string"}},"required":["id","status","explanation","exact_answer_text"],"additionalProperties":False}
    return {"type":"object","properties":{"dimensions":{"type":"object","properties":{k:score for k in weights},"required":list(weights),"additionalProperties":False},"required_items":{"type":"array","items":item,"minItems":len(q["required_item_ids"]),"maxItems":len(q["required_item_ids"])},"critical_guards":{"type":"array","items":guard,"minItems":len(q["critical_guard_ids"]),"maxItems":len(q["critical_guard_ids"])},"material_legal_errors":{"type":"array","items":{"type":"string"}},"material_omissions":{"type":"array","items":{"type":"string"}},"citation_findings":{"type":"array","items":{"type":"string"}},"invented_or_changed_facts":{"type":"array","items":{"type":"string"}},"overall_rationale":{"type":"string"}},"required":["dimensions","required_items","critical_guards","material_legal_errors","material_omissions","citation_findings","invented_or_changed_facts","overall_rationale"],"additionalProperties":False}


def private_material(q: Mapping[str,Any]) -> str:
    if "reference" in q:
        ref=json.loads(r.read(q["reference"])); items=[]; guards=[]
        for x in ref["items"]:
            line=f"{x['id']}. {x['proposition']}"
            if x.get("boundaries"): line+="\nBOUNDARIES: "+json.dumps(x["boundaries"],ensure_ascii=False)
            items.append(line)
        for x in ref["guards"]:
            line=f"{x['id']}. {x.get('text',x.get('guard',''))}"
            if x.get("breach"): line+="\nBREACH: "+x["breach"]
            guards.append(line)
        return f"PRIVATE REFERENCE\n{ref['reference_answer']}\n\nSOURCE GAPS\n"+"\n".join(f"- {x}" for x in ref["source_gaps"])+"\n\nREQUIRED ITEMS\n"+"\n".join(items)+"\n\nCRITICAL GUARDS\n"+"\n".join(guards)
    return "REQUIRED ITEMS\n"+"\n".join(f"{x['id']}. {x['proposition']}" for x in q["required_items"])+"\n\nCRITICAL GUARDS\n"+"\n".join(f"{x['id']}. {x['text']}" for x in q["critical_guards"])


def prompt(frozen: Mapping[str,Any],qid:str,answer:str,label:str) -> str:
    q=frozen["questions"][qid]
    return f"{r.read(frozen['prompts']['judge']).rstrip()}\n\nScore this candidate independently. Candidate identity is hidden. Do not infer model, effort, treatment, iteration, runtime, or cost. Return every required-item and guard ID exactly once in the supplied order. Do not reward length.\n\n{r.question_block(q)}\n\nSUPPLIED OFFICIAL AUTHORITY\n{r.read(q['evaluator_authority']).rstrip()}\n\n{private_material(q)}\n\n{label}\n{answer}"


def answer_path(row: Mapping[str,Any],arm:str) -> Path:
    base=ROOT/row["artifact_dir"]
    return base/("answer.md" if arm=="one-pass" else "final-answer.md")


def build_jobs(frozen: Mapping[str,Any]) -> list[dict[str,Any]]:
    primary=rows(HERE/"candidate-manifest-v1.jsonl"); repair=rows(HERE/"candidate-manifest-w1-source-id-repair-v2.jsonl")
    jobs=[]
    for qid,q in frozen["questions"].items():
        reverse={cell:label for label,cell in frozen["blind_label_maps"][qid].items()}
        for cfg in frozen["configs"]:
            for arm in ("one-pass","full-loop"):
                cell=f"{cfg['id']}:{arm}"; source=repair if qid=="W1CCOUNTEROFFER-N4" and arm=="full-loop" else primary
                row=source[f"{qid}:{cell}"]; answer=answer_path(row,arm).read_text()
                jobs.append({"key":f"final:{qid}:{cell}","kind":"final","qid":qid,"cell":cell,"label":reverse[cell],"answer":answer})
            full=(repair if qid=="W1CCOUNTEROFFER-N4" else primary)[f"{qid}:{cfg['id']}:full-loop"]
            for snap in full["snapshots"]:
                answer=(ROOT/snap["artifact_dir"]/"state.json").read_text(); answer=json.loads(answer)["current_answer"]
                jobs.append({"key":f"snapshot:{qid}:{cfg['id']}:{snap['iteration']}","kind":"snapshot","qid":qid,"cell":cfg["id"],"iteration":snap["iteration"],"label":"Candidate A","answer":answer})
    return jobs


def judge_one(frozen: Mapping[str,Any],job: Mapping[str,Any]) -> None:
    prior=r.latest.__globals__.get("unused")
    existing=rows(JUDGE_MANIFEST) if JUDGE_MANIFEST.exists() else {}
    if job["key"] in existing and existing[job["key"]].get("status")=="complete": return
    q=frozen["questions"][job["qid"]]; client=r.build_client(frozen["judge"],1200)
    value,metrics=r.call(client,[{"role":"user","content":prompt(frozen,job["qid"],job["answer"],job["label"])}],score_schema(q,frozen["weights"]),HERE/"run-v1"/"judge"/job["key"].replace(":","__"),{})
    if [x["id"] for x in value["required_items"]]!=q["required_item_ids"]: raise RuntimeError("required-item order changed")
    if [x["id"] for x in value["critical_guards"]]!=q["critical_guard_ids"]: raise RuntimeError("guard order changed")
    aggregate=round(sum(value["dimensions"][k]["score"]*w for k,w in frozen["weights"].items()),3)
    row={"cell_key":job["key"],"status":"complete",**{k:v for k,v in job.items() if k!="answer"},"answer_sha256":r.text_digest(job["answer"]),"aggregate":aggregate,"profile":value,**metrics}
    with r.LOCK:
        with JUDGE_MANIFEST.open("a") as f: f.write(json.dumps(row,ensure_ascii=False,sort_keys=True)+"\n")
    print("JUDGE_DONE "+json.dumps({"key":job["key"],"aggregate":aggregate}),flush=True)


def main() -> None:
    r.load_playmaker_provider_env(); frozen=r.load_frozen(); jobs=build_jobs(frozen)
    random.Random(8142).shuffle(jobs)
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures=[pool.submit(judge_one,frozen,j) for j in jobs]
        for f in as_completed(futures): f.result()
    print(f"JUDGING_COMPLETE {len(jobs)}")


if __name__=="__main__": main()
