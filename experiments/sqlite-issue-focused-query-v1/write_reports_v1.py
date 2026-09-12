#!/usr/bin/env python3
"""Render the frozen analysis into the manual review and results record."""

import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
A=json.loads((HERE/"analysis-v1.json").read_text()); Q=json.loads((HERE/"queries-v1.json").read_text())
labels={x["qrel_id"]:x["label"] for c in A["cells"] for x in c["qrels"]}

def table(headers,rows):
    return "| " + " | ".join(headers) + " |\n|" + "|".join("---" for _ in headers) + "|\n" + "\n".join("| " + " | ".join(map(str,r)) + " |" for r in rows)

manual="""# SQLite Issue-Focused Query Comparison V1 — Manual Review

Status: `complete`

## Integrity review

The query-construction record states that all four Q1 queries were drafted and
reviewed from public questions only, then frozen before evaluator access. The
stored B0, R0, and S0 hashes passed. Q0 BM25 reproduced all four complete
rankings. The local cross-encoder reproduced every stored R0 top-ten order and
score. The treatment scorers used the exact frozen pools. B1, R1, and S1 ran
concurrently. The outputs contain 24 cells and 240 returned candidates. There
were no network, model API, legal-answer, judge, retry, replacement, or
exclusion events.

## Material-loss review

Every loss below is a frozen required-authority unit that addresses a requested
legal issue. The cross-encoder lost the FCRA score-fields unit for W1C-DENIAL
and the general risk-based-pricing rule for W1C-COUNTEROFFER. Both losses are
material. The semantic arm lost the specific-terms exception for
W1C-COUNTEROFFER, which is material to that question. BM25 lost five units,
including principal and actual-reason rules and risk-based-pricing coverage;
these are also material.

Therefore, R1 passes the numeric part of its gate but fails the required manual
no-material-loss condition. B1 and S1 fail before that condition.

## Retrieval review

The short query clearly changed learned-scorer behavior. R1 moved eight of 12
BM25-positive chunks upward, three downward, and one stayed fixed. S1 moved six
upward, five downward, and one stayed fixed. The movement is real but not
stable enough to support one shared query module.

None of the three named split units reached 80% coverage. Q1 added partial
coverage for one different split unit in each scorer family: denial under BM25,
counteroffer under the cross-encoder, and RB-02 under semantic ranking. This is
not recovery under the frozen rule.

## Decision

Keep original-query BM25 as the observed retrieval leader. Do not advance this
exact issue-query rule as a shared module. Do not advance R1 despite its mean
gain because it caused two material authority losses. Stop the exact semantic
scorer. The result shows scorer-specific query sensitivity, not a reliable
general query improvement. It does not prove that an automatic query generator
will work.
"""
(HERE/"manual-review-v1.md").write_text(manual)

queries="\n".join(f"- `{x['question_id']}` ({x['q1_word_count']} words): {x['q1']}" for x in Q["queries"])
agg=[]
for arm in ("B0","B1","R0","R1","S0","S1"):
    s=A["summaries"][arm]; agg.append([arm,*[s[k] for k in ("recall_at_8000","recall_at_10","recall_at_1","recall_at_3","recall_at_5","precision_at_10","mrr","unrelated_chunk_rate","mean_required_authority_rank","mean_score_separation")]])
detail=[]
for c in sorted(A["cells"],key=lambda x:(x["question_id"],("B0","B1","R0","R1","S0","S1").index(x["arm"]))):
    detail.append([c["question_id"],c["arm"],*[c[k] for k in ("recall_at_8000","recall_at_10","recall_at_1","recall_at_3","recall_at_5","precision_at_10","mrr","unrelated_chunk_rate","mean_required_authority_rank","score_separation")]])
trans=[]
for name,c in A["contrasts"].items():
    for kind in ("gained_qrels","lost_qrels"):
        for qid in c[kind]: trans.append([name,"gain" if kind.startswith("gained") else "loss",qid,labels[qid]])
move=[]
for scorer,rows in A["known_good_bm25_movements"].items():
    for x in rows: move.append([scorer,x["question_id"],f"{x['source_id']}:{x['start']}-{x['end']}",x["bm25_rank"],round(x["q0_score"],8),round(x["q1_score"],8),x["q0_rank"],x["q1_rank"],x["rank_change"],x["movement"]])
splits=[]
for row in A["named_split_units"]:
    splits.append([row["qrel_id"]]+[f"{row['arms'][arm]['coverage_at_8000']:.6f} ({'hit' if row['arms'][arm]['recovered_at_8000'] else 'miss'})" for arm in ("B0","B1","R0","R1","S0","S1")])
pair=[]
for name,c in A["contrasts"].items():
    pair.append([name,c["mean_delta"],c["positive_questions"],c["negative_questions"],c["equal_questions"],len(c["gained_qrels"]),len(c["lost_qrels"]),c["numeric_gate_pass"],"fail" if name=="cross_encoder" else "not reached"])

results=f"""# SQLite Issue-Focused Query Comparison V1 — Results

Status: `complete; no query treatment advances`

## Result

Original-query BM25 remains the absolute leader at `0.283333` mean recall
within 8,000 characters. Q1 lowered BM25 to `0.166666`. Q1 raised the
cross-encoder from `0.080556` to `0.238889`, but it lost two material authority
units and therefore fails the full gate. Semantic ranking changed only from
`0.125000` to `0.141667`.

This is scorer-specific query sensitivity. Keep B0 BM25. Do not create a shared
query module and do not advance either learned scorer from this result.

## Exact Q1 queries

{queries}

## Aggregate endpoints

{table(['Arm','R@8K','R@10','R@1','R@3','R@5','P@10','MRR','Unrelated','Mean authority rank','Score separation'],agg)}

Mean authority rank, MRR, and score separation use each scorer's complete
frozen ranking. Recall, precision, and unrelated rate use the returned top ten;
R@8K truncates that returned text at 8,000 characters.

## Every question and endpoint

{table(['Question','Arm','R@8K','R@10','R@1','R@3','R@5','P@10','MRR','Unrelated','Mean authority rank','Score separation'],detail)}

## Advancement checks

{table(['Scorer','Mean delta','Questions up','Questions down','Ties','Units gained','Units lost','Numeric gate','Manual loss gate'],pair)}

R1 meets the numeric conditions: `+0.158333`, three questions improve, and no
question has lower primary recall. It does not advance because its two lost
units are material. B1 worsens two questions and S1 improves only one.

## Every required-authority transition

{table(['Scorer','Transition','Authority unit','Meaning'],trans)}

## Known-good BM25 chunk movement under learned scorers

A known-good BM25 chunk is a B0 top-ten chunk that meets the frozen
qrel-positive intersection rule.

{table(['Scorer','Question','Chunk','BM25 rank','Q0 score','Q1 score','Q0 rank','Q1 rank','Rank change','Movement'],move)}

The cross-encoder moved 8 up, 3 down, and 1 stayed fixed. Semantic ranking
moved 6 up, 5 down, and 1 stayed fixed.

## Named split units

{table(['Authority unit','B0','B1','R0','R1','S0','S1'],splits)}

No named split unit reaches the 80% recovery threshold. Partial coverage rises
for denial under B1 (`0.464677`), counteroffer under R1 (`0.149505`), and RB-02
under S1 (`0.535323`).

## Artifact paths

All paths below are under `experiments/sqlite-issue-focused-query-v1/`:

- `README.md`
- `origin-v1.md`
- `test-protocol-v1.md`
- `source-coverage-v1.md`
- `queries-v1.json`
- `query-construction-review-v1.md`
- `schedule-v1.json`
- `freeze-manifest-v1.json`
- `run-log-v1.md`
- `bm25-q1-output-v1.json`
- `reranker-q1-output-v1.json`
- `semantic-q1-output-v1.json`
- `raw-results-v1.json`
- `analysis-v1.json`
- `qrel-review-v1.json`
- `manual-review-v1.md`
- `results-v1.md`
- `candidate_common_v1.py`
- `run_bm25_q1_v1.py`
- `run_reranker_q1_v1.py`
- `run_semantic_q1_v1.py`
- `merge_outputs_v1.py`
- `analyze_query_v1.py`
- `build_qrel_review_v1.py`
- `write_reports_v1.py`
- `test_issue_query_v1.py`

## Integrity and decision

All 24 planned cells and 282 qrel-cell evaluations completed. Candidate
provenance, stored hashes, pool depths, offline caches, Q0 parity, output
separation, and exact recomputation passed. No failed V1 output was used. There
were no network, API, legal-answer, or judge calls.

The frozen interpretation rule applies: Q1 improves a learned scorer while it
worsens BM25. Report scorer-specific query sensitivity and do not create a
shared query module. Original-query BM25 alone remains the retrieval choice.
The manually frozen queries do not prove that an automatic query generator
will work.
"""
(HERE/"results-v1.md").write_text(results)
print("REPORT PASS: wrote manual review and results")
