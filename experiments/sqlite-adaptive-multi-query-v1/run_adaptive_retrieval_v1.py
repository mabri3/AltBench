#!/usr/bin/env python3
"""Run four bounded Luna adaptive source-packet retrieval sessions."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import sys
import threading
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from altbench.contracts import ModelChoice
from altbench.providers import build_model_client

INPUTS = HERE / "candidate-inputs-v1.json"
SCHEMA = HERE / "model-action-schema-v1.json"
CONTRACTS = HERE / "tool-contracts-v1.json"
RESOLVED = HERE / "resolved-prompts-v1.json"
SOURCE_MANIFEST = ROOT / "experiments/sqlite-law-level-retrieval-v1/sources-v1.json"
OUTPUT = HERE / "submitted-packets-v1.json"
TRACE_OUTPUT = HERE / "model-trace-v1.json"
EVENTS = HERE / "model-events-v1.jsonl"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
STOP_WORDS = frozenset({"the","and","for","that","with","from","what","when","where","which","this","into","uses","provide"})
LOCK = threading.Lock()


def read(path: Path): return json.loads(path.read_text(encoding="utf-8"))
def digest_text(value: str) -> str: return hashlib.sha256(value.encode("utf-8")).hexdigest()


def append_event(value: dict[str, Any]) -> None:
    line=json.dumps(value,ensure_ascii=False,sort_keys=True)
    with LOCK:
        with EVENTS.open("a",encoding="utf-8") as handle:
            handle.write(line+"\n"); handle.flush()


def chunks(text: str, limit: int = 1800):
    cursor=0
    for separator in re.finditer(r"\n{2,}",text):
        start,end=cursor,separator.start()
        if text[start:end].strip(): yield from split_long(start,end,text,limit)
        cursor=separator.end()
    if text[cursor:].strip(): yield from split_long(cursor,len(text),text,limit)


def split_long(start: int,end: int,text: str,limit: int):
    cursor=start
    while end-cursor>limit:
        hard=cursor+limit; newline=text.rfind("\n",cursor+1,hard+1); piece=newline+1 if newline>=cursor+1 else hard
        yield cursor,piece; cursor=piece
    if cursor<end: yield cursor,end


def expression(query: str) -> str:
    terms=[]; seen=set()
    for token in re.findall(r"[A-Za-z0-9]+",query):
        term=token.lower()
        if len(term)<3 or term in STOP_WORDS or term in seen: continue
        seen.add(term); terms.append(term)
    return " OR ".join(f'"{term}"' for term in terms)


class Tools:
    def __init__(self, item: dict[str,Any], sources: dict[str,str]):
        self.item=item; self.sources={sid:sources[sid] for sid in item["allowed_source_ids"]}
        self.search_count=0; self.read_count=0; self.submission_count=0
        self.db=sqlite3.connect(":memory:",check_same_thread=False)
        self.db.execute("CREATE VIRTUAL TABLE chunks USING fts5(text, source_id UNINDEXED, source_order UNINDEXED, start_offset UNINDEXED, end_offset UNINDEXED, tokenize='unicode61')")
        rows=[]
        for order,sid in enumerate(item["allowed_source_ids"]):
            text=self.sources[sid]
            for start,end in chunks(text): rows.append((text[start:end],sid,order,start,end))
        self.db.executemany("INSERT INTO chunks(text,source_id,source_order,start_offset,end_offset) VALUES (?,?,?,?,?)",rows)

    def close(self): self.db.close()

    def list_sources(self): return {"ok":True,"sources":self.item["source_index"]}

    def search(self, request: dict[str,Any]):
        self.search_count+=1
        if self.search_count>8: return {"ok":False,"error":"search operation limit exceeded"}
        query=request.get("query"); maximum=request.get("max_results")
        if not isinstance(query,str) or not query.strip(): return {"ok":False,"error":"query must be non-empty"}
        if isinstance(maximum,bool) or not isinstance(maximum,int) or maximum<1 or maximum>8: return {"ok":False,"error":"max_results must be 1 through 8"}
        requested=request.get("source_ids",[])
        if not isinstance(requested,list) or any(not isinstance(x,str) for x in requested): return {"ok":False,"error":"source_ids must be an array of strings"}
        allowed=requested or list(self.sources)
        if any(sid not in self.sources for sid in allowed): return {"ok":False,"error":"source_ids include a source outside the supplied subset"}
        exp=expression(query)
        if not exp: rows=[]
        else:
            placeholders=",".join("?" for _ in allowed)
            rows=self.db.execute(f"SELECT source_id,start_offset,end_offset,text,bm25(chunks) AS score FROM chunks WHERE chunks MATCH ? AND source_id IN ({placeholders}) ORDER BY score ASC,source_order ASC,start_offset ASC LIMIT ?",(exp,*allowed,maximum)).fetchall()
        results=[]
        for rank,(sid,start,end,text,score) in enumerate(rows,1):
            results.append({"source_id":sid,"start":int(start),"end":int(end),"text":text,"text_sha256":digest_text(text),"rank":rank,"score":round(-float(score),12)})
        return {"ok":True,"query":query,"source_ids":allowed,"result_count":len(results),"results":results}

    def read_source(self, request: dict[str,Any]):
        self.read_count+=1
        if self.read_count>4: return {"ok":False,"error":"read operation limit exceeded"}
        sid=request.get("source_id"); start=request.get("start"); end=request.get("end")
        if sid not in self.sources: return {"ok":False,"error":"unknown or disallowed source_id"}
        if any(isinstance(x,bool) or not isinstance(x,int) for x in (start,end)): return {"ok":False,"error":"start and end must be integers"}
        text=self.sources[sid]
        if start<0 or end<=start or end>len(text): return {"ok":False,"error":"invalid source offsets"}
        if end-start>4000: return {"ok":False,"error":"read exceeds 4,000 characters"}
        exact=text[start:end]
        return {"ok":True,"source_id":sid,"start":start,"end":end,"text":exact,"text_sha256":digest_text(exact)}

    def submit(self, selections: Any):
        self.submission_count+=1
        if self.submission_count>1: return {"ok":False,"error":"packet submission limit exceeded"}
        if not isinstance(selections,list) or not selections: return {"ok":False,"error":"selections must be a non-empty array"}
        normalized=[]; seen=set()
        for index,item in enumerate(selections):
            if not isinstance(item,dict): return {"ok":False,"error":f"selection {index} must be an object"}
            sid=item.get("source_id"); start=item.get("start"); end=item.get("end")
            if sid not in self.sources: return {"ok":False,"error":f"selection {index} has unknown or disallowed source_id"}
            if any(isinstance(x,bool) or not isinstance(x,int) for x in (start,end)): return {"ok":False,"error":f"selection {index} offsets must be integers"}
            if start<0 or end<=start or end>len(self.sources[sid]): return {"ok":False,"error":f"selection {index} has invalid offsets"}
            key=(sid,start,end)
            if key in seen: continue
            seen.add(key); normalized.append([sid,start,end])
        merged=[]
        for sid,start,end in normalized:
            touching=[i for i,x in enumerate(merged) if x[0]==sid and start<=x[2] and end>=x[1]]
            if not touching: merged.append([sid,start,end]); continue
            first=min(touching); start=min([start]+[merged[i][1] for i in touching]); end=max([end]+[merged[i][2] for i in touching])
            merged[first]=[sid,start,end]
            for i in reversed(touching):
                if i!=first: merged.pop(i)
        total=sum(end-start for _sid,start,end in merged)
        if total>8000: return {"ok":False,"error":f"packet has {total} source characters; maximum is 8000"}
        spans=[]
        for sid,start,end in merged:
            exact=self.sources[sid][start:end]
            spans.append({"source_id":sid,"start":start,"end":end,"text":exact,"text_sha256":digest_text(exact)})
        return {"ok":True,"source_characters":total,"span_count":len(spans),"spans":spans}


def parse_action(raw: str) -> dict[str,Any]:
    value=json.loads(raw)
    if isinstance(value,dict) and isinstance(value.get("answer"),str):
        try: nested=json.loads(value["answer"])
        except json.JSONDecodeError: nested=None
        if isinstance(nested,dict): value=nested
    if not isinstance(value,dict): raise ValueError("model output must be an object")
    required={"action","searches","reads","selections","note"}
    if set(value)!=required: raise ValueError("model output fields do not match the frozen schema")
    if value["action"] not in {"list_sources","search_sources","read_source","submit_packet"}: raise ValueError("unsupported action")
    if not all(isinstance(value[x],list) for x in ("searches","reads","selections")) or not isinstance(value["note"],str): raise ValueError("invalid action field types")
    return value


def load_sources():
    manifest=read(SOURCE_MANIFEST)["sources"]; values={}
    for item in manifest:
        data=(ROOT/item["path"]).read_bytes()
        if hashlib.sha256(data).hexdigest()!=item["sha256"]: raise ValueError(f"source hash changed: {item['id']}")
        values[item["id"]]=data.decode("utf-8")
    return values


def execute_action(tools: Tools, action: dict[str,Any]):
    name=action["action"]
    if name=="list_sources":
        if action["searches"] or action["reads"] or action["selections"]: return {"ok":False,"error":"list_sources requires empty operation arrays"}
        return tools.list_sources()
    if name=="search_sources":
        if not action["searches"] or action["reads"] or action["selections"]: return {"ok":False,"error":"search_sources requires only non-empty searches"}
        return {"ok":True,"operation":"search_sources","results":[tools.search(x) for x in action["searches"]]}
    if name=="read_source":
        if action["searches"] or not action["reads"] or action["selections"]: return {"ok":False,"error":"read_source requires only non-empty reads"}
        return {"ok":True,"operation":"read_source","results":[tools.read_source(x) for x in action["reads"]]}
    if action["searches"] or action["reads"]: return {"ok":False,"error":"submit_packet requires only selections"}
    return tools.submit(action["selections"])


def one_attempt(qid: str,attempt: int,inputs: dict,resolved: dict,sources: dict,schema: dict):
    item=inputs["questions"][qid]; messages=[dict(x) for x in resolved[qid]["messages"]]; tools=Tools(item,sources)
    calls=[]; packet=None; technical=False; began=time.monotonic()
    try:
        model=build_model_client(ModelChoice("chatgpt","gpt-5.6-luna","medium"))
        for call_number in range(1,7):
            if call_number==6:
                messages.append({"role":"user","content":"This is the final available call. Use `submit_packet` now with the best exact spans already identified. Do not answer the legal question."})
            input_messages=[dict(x) for x in messages]; started=time.monotonic(); error=None; raw=""; parsed=None; tool_result=None; metrics={}; diagnostics=[]
            try:
                result=model.call(input_messages,schema=schema); raw=result.text or ""; metrics=dict(result.metrics); diagnostics=list(result.diagnostics)
                if not raw.strip(): raise ValueError("empty model output")
                parsed=parse_action(raw); tool_result=execute_action(tools,parsed)
            except Exception as exc:
                error=f"{type(exc).__name__}: {exc}"; technical=technical or isinstance(exc,(RuntimeError,json.JSONDecodeError)) or "empty model output" in error
            record={"question_id":qid,"attempt":attempt,"call_number":call_number,"provider":"chatgpt","model":"gpt-5.6-luna","effort":"medium",
                    "messages":input_messages,"messages_sha256":digest_text(json.dumps(input_messages,sort_keys=True,ensure_ascii=False)),
                    "raw_output":raw,"raw_output_sha256":digest_text(raw),"parsed_action":parsed,"tool_result":tool_result,
                    "metrics":metrics,"diagnostics":diagnostics,"error":error,"latency_ms":round((time.monotonic()-started)*1000,3)}
            calls.append(record); append_event(record)
            if parsed is not None: messages.append({"role":"assistant","content":raw})
            if tool_result is not None:
                messages.append({"role":"user","content":"TOOL RESULT\n"+json.dumps(tool_result,ensure_ascii=False)+f"\nRemaining after this result: {6-call_number} model calls, {max(0,8-tools.search_count)} searches, {max(0,4-tools.read_count)} reads, and {max(0,1-tools.submission_count)} submissions. Choose the next operation. Do not answer the legal question."})
                if parsed and parsed["action"]=="submit_packet":
                    if tool_result.get("ok") and tool_result.get("spans"): packet=tool_result
                    break
            elif error:
                messages.append({"role":"user","content":f"The prior structured operation failed: {error}. Continue with a valid operation. Do not answer the legal question."})
    finally: tools.close()
    return {"question_id":qid,"attempt":attempt,"status":"valid_packet" if packet else "no_valid_packet",
            "packet":packet,"calls":calls,"model_calls":len(calls),"search_operations":tools.search_count,"read_operations":tools.read_count,
            "packet_submissions":tools.submission_count,"technical_failure_observed":technical,
            "session_latency_ms":round((time.monotonic()-began)*1000,3)}


def main():
    for path in (OUTPUT,TRACE_OUTPUT,EVENTS):
        if path.exists(): raise FileExistsError(f"output already exists: {path.name}")
    inputs=read(INPUTS); schema=read(SCHEMA); resolved_data=read(RESOLVED); sources=load_sources()
    resolved={x["question_id"]:x for x in resolved_data["prompts"]}
    sessions=[]
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures={executor.submit(one_attempt,qid,1,inputs,resolved,sources,schema):qid for qid in ORDER}
        for future in as_completed(futures): sessions.append(future.result())
    sessions.sort(key=lambda x:ORDER.index(x["question_id"]))
    retries=[]
    for session in sessions:
        if session["status"]=="no_valid_packet" and session["technical_failure_observed"]:
            retries.append(one_attempt(session["question_id"],2,inputs,resolved,sources,schema))
    final=[]
    by_retry={x["question_id"]:x for x in retries}
    for session in sessions:
        final.append(by_retry.get(session["question_id"],session) if session["status"]!="valid_packet" else session)
    all_attempts=sessions+retries
    packets=[]
    for session in final:
        packets.append({k:v for k,v in session.items() if k!="calls"})
    OUTPUT.write_text(json.dumps({"schema_version":1,"status":"treatment packets frozen","sessions":packets},indent=2,ensure_ascii=False)+"\n")
    TRACE_OUTPUT.write_text(json.dumps({"schema_version":1,"status":"model trace frozen","attempts":all_attempts},indent=2,ensure_ascii=False)+"\n")
    valid=sum(x["status"]=="valid_packet" for x in final)
    print(f"ADAPTIVE RUN COMPLETE: {valid}/4 valid packets; {sum(x['model_calls'] for x in all_attempts)} model calls")
    if valid<4: raise RuntimeError("one or more questions produced no valid packet")


if __name__=="__main__": main()
