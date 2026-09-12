#!/usr/bin/env python3
"""Merge frozen controls and treatment packets without evaluator access."""

import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
OUTPUT=HERE/"raw-results-v1.json"

def read(path): return json.loads(Path(path).read_text())

def main():
    if OUTPUT.exists(): raise FileExistsError(OUTPUT.name)
    inputs=read(HERE/"candidate-inputs-v1.json")["questions"]
    treatments=read(HERE/"submitted-packets-v1.json")["sessions"]
    by_q={x["question_id"]:x for x in treatments}; cells=[]
    for qid,item in inputs.items():
        control=item["control"]
        cells.append({"question_id":qid,"arm":"B0","status":"valid_packet","packet_characters":control["packet_characters"],"spans":control["selections"]})
        session=by_q[qid]
        packet=session.get("packet") or {}
        cells.append({"question_id":qid,"arm":"A1","status":session["status"],"attempt":session["attempt"],
                      "packet_characters":packet.get("source_characters",0),"spans":packet.get("spans",[])})
    OUTPUT.write_text(json.dumps({"schema_version":1,"status":"control and treatment packets frozen","cell_count":len(cells),
                                  "model":"chatgpt/gpt-5.6-luna/medium","cells":cells},indent=2,ensure_ascii=False)+"\n")
    print("MERGE PASS: froze eight control/treatment packet cells")

if __name__=="__main__": main()
