from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def load_runner():
    spec=importlib.util.spec_from_file_location("adaptive_runner",HERE/"run_adaptive_retrieval_v1.py")
    module=importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(module); return module


def load_analyzer():
    spec=importlib.util.spec_from_file_location("adaptive_analyzer",HERE/"analyze_adaptive_v1.py")
    module=importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(module); return module


def sources_and_item(qid="W1C-DENIAL"):
    runner=load_runner(); inputs=json.loads((HERE/"candidate-inputs-v1.json").read_text())
    return runner,runner.load_sources(),inputs["questions"][qid]


def test_exact_control_reuse_and_candidate_provenance():
    path=ROOT/"experiments/sqlite-issue-focused-query-v1/raw-results-v1.json"
    assert hashlib.sha256(path.read_bytes()).hexdigest()=="8c69e8644bc10ab9530c9d4450b396404905443eba0d34ad3961b799e30f3091"
    data=json.loads((HERE/"candidate-inputs-v1.json").read_text())
    runner=load_runner(); sources=runner.load_sources()
    for item in data["questions"].values():
        assert item["control"]["packet_characters"]==8000
        for span in item["control"]["selections"]:
            exact=sources[span["source_id"]][span["start"]:span["end"]]
            assert exact==span["text"]
            assert hashlib.sha256(exact.encode()).hexdigest()==span["text_sha256"]


def test_prompt_tools_schedule_and_resolved_prompts_are_frozen():
    contracts=json.loads((HERE/"tool-contracts-v1.json").read_text()); schedule=json.loads((HERE/"schedule-v1.json").read_text())
    resolved=json.loads((HERE/"resolved-prompts-v1.json").read_text())
    assert contracts["status"]=="frozen" and schedule["status"]=="frozen; not run"
    assert schedule["model"]=="gpt-5.6-luna" and schedule["effort"]=="medium"
    assert len(resolved["prompts"])==4
    for row in resolved["prompts"]:
        user=row["messages"][1]["content"]
        assert hashlib.sha256(user.encode()).hexdigest()==row["resolved_prompt_sha256"]
        assert "Do not answer the legal question" in user


def test_candidate_evaluator_separation():
    forbidden=("qrels-v1.json","evaluator package","oracle excerpt","required-item","answer key","prior retrieval score")
    for name in ("prepare_inputs_v1.py","run_adaptive_retrieval_v1.py","adaptive-retrieval-prompt-v1.md"):
        text=(HERE/name).read_text().lower(); ast.parse(text) if name.endswith(".py") else None
        assert not any(term in text for term in forbidden)


def test_search_provenance_and_limits():
    runner,sources,item=sources_and_item(); tools=runner.Tools(item,sources)
    try:
        result=tools.search({"query":"principal reasons","source_ids":[],"max_results":2})
        assert result["ok"] and len(result["results"])<=2
        for hit in result["results"]:
            exact=sources[hit["source_id"]][hit["start"]:hit["end"]]
            assert exact==hit["text"] and runner.digest_text(exact)==hit["text_sha256"]
        for _ in range(7): tools.search({"query":"notice","source_ids":[],"max_results":1})
        assert not tools.search({"query":"notice","source_ids":[],"max_results":1})["ok"]
    finally: tools.close()


def test_read_limits_and_invalid_spans():
    runner,sources,item=sources_and_item(); tools=runner.Tools(item,sources); sid=item["allowed_source_ids"][0]
    try:
        assert tools.read_source({"source_id":sid,"start":0,"end":4000})["ok"]
        assert not tools.read_source({"source_id":sid,"start":0,"end":4001})["ok"]
        tools.read_source({"source_id":sid,"start":0,"end":1}); tools.read_source({"source_id":sid,"start":1,"end":2})
        assert not tools.read_source({"source_id":sid,"start":2,"end":3})["ok"]
    finally: tools.close()


def test_packet_merge_duplicate_budget_and_exact_reconstruction():
    runner,sources,item=sources_and_item(); tools=runner.Tools(item,sources); sid=item["allowed_source_ids"][0]
    result=tools.submit([{"source_id":sid,"start":0,"end":100},{"source_id":sid,"start":0,"end":100},
                         {"source_id":sid,"start":100,"end":200},{"source_id":sid,"start":150,"end":250}])
    try:
        assert result["ok"] and result["source_characters"]==250 and result["span_count"]==1
        span=result["spans"][0]; assert span["text"]==sources[sid][:250]
        assert runner.digest_text(span["text"])==span["text_sha256"]
    finally: tools.close()


def test_packet_rejects_invalid_or_over_budget_submission():
    runner,sources,item=sources_and_item(); sid=item["allowed_source_ids"][0]
    tools=runner.Tools(item,sources)
    try: assert not tools.submit([{"source_id":sid,"start":-1,"end":2}])["ok"]
    finally: tools.close()
    tools=runner.Tools(item,sources)
    try: assert not tools.submit([{"source_id":sid,"start":0,"end":4001},{"source_id":sid,"start":5000,"end":9000}])["ok"]
    finally: tools.close()


def test_outputs_are_new_before_run_or_complete_after_run():
    outputs=[HERE/"submitted-packets-v1.json",HERE/"model-trace-v1.json"]
    if not any(path.exists() for path in outputs): return
    assert all(path.exists() for path in outputs)
    packets=json.loads(outputs[0].read_text()); trace=json.loads(outputs[1].read_text())
    assert len(packets["sessions"])==4
    logged=sum(len(attempt["calls"]) for attempt in trace["attempts"])
    assert logged==sum(attempt["model_calls"] for attempt in trace["attempts"])
    assert all(call["provider"]=="chatgpt" and call["model"]=="gpt-5.6-luna" and call["effort"]=="medium" for attempt in trace["attempts"] for call in attempt["calls"])


def test_exact_metrics_and_transitions_recompute_after_analysis():
    analysis_path=HERE/"analysis-v1.json"
    if not analysis_path.exists(): return
    analyzer=load_analyzer(); analysis=json.loads(analysis_path.read_text())
    raw=json.loads((HERE/"raw-results-v1.json").read_text())
    qrels=json.loads(analyzer.QRELS.read_text())["questions"]
    by_cell={(cell["question_id"],cell["arm"]):cell for cell in analysis["cells"]}
    for raw_cell in raw["cells"]:
        key=(raw_cell["question_id"],raw_cell["arm"]); saved=by_cell[key]
        qs=qrels[key[0]]; spans=raw_cell["spans"]
        coverages=[analyzer.qcoverage(q,spans) for q in qs]
        relevant=analyzer.relevant_characters(spans,qs); total=raw_cell["packet_characters"]
        assert saved["recall"]==round(sum(value>=.8 for value in coverages)/len(qs),6)
        assert saved["relevant_characters"]==relevant
        assert saved["span_precision"]==round(relevant/total,6) if total else saved["span_precision"]==0.0
        for q,saved_qrel,coverage in zip(qs,saved["qrels"],coverages,strict=True):
            assert saved_qrel["qrel_id"]==q["id"]
            assert saved_qrel["coverage"]==round(coverage,6)
            assert saved_qrel["recovered"]==(coverage>=.8)
    recomputed=[]
    for qid in analyzer.ORDER:
        control=by_cell[(qid,"B0")]; treatment=by_cell[(qid,"A1")]
        for control_qrel,treatment_qrel in zip(control["qrels"],treatment["qrels"],strict=True):
            c=control_qrel["recovered"]; t=treatment_qrel["recovered"]
            label="recovered_to_recovered" if c and t else "recovered_to_missed" if c else "missed_to_recovered" if t else "missed_to_missed"
            recomputed.append((qid,control_qrel["qrel_id"],label))
    saved_transitions=[(row["question_id"],row["qrel_id"],row["transition"]) for row in analysis["transitions"]]
    assert saved_transitions==recomputed and len(recomputed)==47
    review=json.loads((HERE/"qrel-review-v1.json").read_text())
    assert review["row_count"]==94 and len(review["rows"])==94
