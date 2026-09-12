#!/usr/bin/env python3
"""Freeze candidate-visible inputs and matched BM25 control packets."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRIOR = ROOT / "experiments/sqlite-law-level-retrieval-v1"
CONTROL = ROOT / "experiments/sqlite-issue-focused-query-v1/raw-results-v1.json"
OUTPUT = HERE / "candidate-inputs-v1.json"
RESOLVED = HERE / "resolved-prompts-v1.json"
ORDER = ("W1C-DENIAL", "W1C-COUNTEROFFER", "RB-02", "FCRA-AN-01")
LAW_LABELS = {"reg_b": "Regulation B", "fcra": "FCRA", "reg_v": "Regulation V"}


def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_new(path: Path, value) -> None:
    if path.exists():
        raise FileExistsError(path.name)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def budget_packet(candidates: list[dict], maximum: int = 8000) -> tuple[list[dict], int]:
    selections=[]; remaining=maximum
    for item in candidates:
        if remaining <= 0: break
        take=min(remaining,item["end"]-item["start"])
        selections.append({"source_id":item["source_id"],"start":item["start"],"end":item["start"]+take,
                           "text":item["text"][:take],"text_sha256":digest_bytes(item["text"][:take].encode())})
        remaining-=take
    return selections,maximum-remaining


def initial_user(prompt: str, question: str, index: list[dict], contracts: dict) -> str:
    source_lines="\n".join(f"- {x['source_id']}: {x['title']} | {x['law_label']} | {x['available_characters']} characters" for x in index)
    limits=contracts["session_limits"]
    return f"""{prompt.rstrip()}

QUESTION
{question}

SUPPLIED KNOWN-LAW SOURCE INDEX
{source_lines}

AVAILABLE OPERATIONS
- list_sources: return the supplied source index.
- search_sources: SQLite FTS5 BM25 over 1,800-character chunks; at most 8 results per search.
- read_source: exact neighboring source text; at most 4,000 characters per read.
- submit_packet: ordered exact source spans; at most 8,000 source characters after validation and merging.

SESSION LIMITS
- At most {limits['model_calls']} model calls, {limits['search_operations']} searches, {limits['read_operations']} reads, and {limits['packet_submissions']} packet submission.
- No network research, semantic search, reranking, graph use, legal answer, or judge.

This is call 1. Choose the most useful next operation. Use only fields that match the selected action and leave the other arrays empty."""


def main() -> None:
    questions=read(PRIOR/"questions-v1.json"); routes=read(PRIOR/"routes-v1.json")
    source_manifest=read(PRIOR/"sources-v1.json")["sources"]
    source_by_id={}; source_meta=[]
    for item in source_manifest:
        path=ROOT/item["path"]; data=path.read_bytes()
        if digest_bytes(data)!=item["sha256"]: raise ValueError(f"source hash changed: {item['id']}")
        text=data.decode("utf-8")
        if len(text)!=item["characters"]: raise ValueError(f"source length changed: {item['id']}")
        source_by_id[item["id"]]=text
        source_meta.append({**item,"title":Path(item["path"]).stem,"law_label":LAW_LABELS[item["law"]]})
    controls=read(CONTROL)
    b0={c["question_id"]:c for c in controls["cells"] if c["arm"]=="B0"}
    if tuple(b0)!=ORDER: raise ValueError("control question order changed")
    items={}; prompt=(HERE/"adaptive-retrieval-prompt-v1.md").read_text(); contracts=read(HERE/"tool-contracts-v1.json")
    resolved=[]
    for qid in ORDER:
        laws=set(routes[qid]); index=[]
        for meta in source_meta:
            if meta["law"] in laws:
                index.append({"source_id":meta["id"],"title":meta["title"],"law_label":meta["law_label"],
                              "available_characters":meta["characters"],"source_sha256":meta["sha256"]})
        for candidate in b0[qid]["candidates"]:
            source=source_by_id[candidate["source_id"]]; exact=source[candidate["start"]:candidate["end"]]
            if exact!=candidate["text"] or digest_bytes(exact.encode())!=candidate["text_sha256"]:
                raise ValueError(f"control provenance failed: {qid}")
        packet,chars=budget_packet(b0[qid]["candidates"])
        items[qid]={"question":questions[qid]["question"],"known_laws":routes[qid],
                    "allowed_source_ids":[x["source_id"] for x in index],"source_index":index,
                    "control":{"arm":"B0","query":b0[qid]["query"],"candidate_count":10,
                               "packet_characters":chars,"selections":packet}}
        user=initial_user(prompt,questions[qid]["question"],index,contracts)
        resolved.append({"question_id":qid,"messages":[{"role":"system","content":"You are a bounded source-packet retrieval agent. Follow the supplied operation contract exactly."},{"role":"user","content":user}],
                         "resolved_prompt_sha256":digest_bytes(user.encode()),"resolved_prompt_characters":len(user)})
    write_new(OUTPUT,{"schema_version":1,"status":"frozen candidate-visible inputs","questions":items})
    write_new(RESOLVED,{"schema_version":1,"status":"reviewed initial resolved prompts","prompts":resolved})
    print("INPUT FREEZE PASS: four candidate inputs and control packets")


if __name__ == "__main__": main()
