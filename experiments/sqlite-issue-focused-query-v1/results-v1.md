# SQLite Issue-Focused Query Comparison V1 — Results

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

- `W1C-DENIAL` (33 words): Determine the Regulation B and FCRA notice, disclosure, timing, reason-versus-credit-score-factor, combined-document, and pre-release recordkeeping duties for a creditor that denied a completed consumer loan application after using a consumer report and credit score.
- `W1C-COUNTEROFFER` (39 words): Determine the Regulation B action-taken, FCRA adverse-action notice, Regulation V risk-based-pricing notice and timing, pre-consummation duty, and recordkeeping requirements for a creditor after a consumer accepts a materially less favorable counteroffer based on a consumer report and credit score.
- `RB-02` (37 words): Determine the Regulation B notice reasons, staged-decision duties, and product record requirements for a creditor that denies a completed consumer application at an automated cash-flow stage before any consumer report or credit score is ordered or used.
- `FCRA-AN-01` (35 words): Determine the FCRA adverse-action notice duties, required contents, credit-score and key-factor disclosures, timing, and pre-release records for a creditor that denies a consumer loan application after using an Experian consumer report and numerical credit score.

## Aggregate endpoints

| Arm | R@8K | R@10 | R@1 | R@3 | R@5 | P@10 | MRR | Unrelated | Mean authority rank | Score separation |
|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 0.283333 | 0.452778 | 0.080556 | 0.241667 | 0.283333 | 0.3 | 0.833333 | 0.7 | 28.891666 | 9.14390877 |
| B1 | 0.166666 | 0.366667 | 0.080556 | 0.097222 | 0.166666 | 0.325 | 0.8125 | 0.675 | 28.694444 | 4.4641644 |
| R0 | 0.080556 | 0.094445 | 0.063889 | 0.063889 | 0.080556 | 0.1 | 0.572727 | 0.9 | 35.705556 | 1.27921023 |
| R1 | 0.238889 | 0.477778 | 0.016667 | 0.175 | 0.238889 | 0.3 | 0.520833 | 0.7 | 21.480556 | 3.02987479 |
| S0 | 0.125 | 0.211111 | 0.0 | 0.111111 | 0.125 | 0.15 | 0.19356 | 0.85 | 33.669444 | 0.04273969 |
| S1 | 0.141667 | 0.261111 | 0.030556 | 0.141667 | 0.141667 | 0.225 | 0.625 | 0.775 | 30.622222 | 0.04440191 |

Mean authority rank, MRR, and score separation use each scorer's complete
frozen ranking. Recall, precision, and unrelated rate use the returned top ten;
R@8K truncates that returned text at 8,000 characters.

## Every question and endpoint

| Question | Arm | R@8K | R@10 | R@1 | R@3 | R@5 | P@10 | MRR | Unrelated | Mean authority rank | Score separation |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FCRA-AN-01 | B0 | 0.222222 | 0.777778 | 0.0 | 0.111111 | 0.222222 | 0.4 | 0.333333 | 0.6 | 14.222222 | 8.96361436 |
| FCRA-AN-01 | B1 | 0.222222 | 0.666667 | 0.0 | 0.0 | 0.222222 | 0.3 | 0.25 | 0.7 | 13.111111 | 5.8001463 |
| FCRA-AN-01 | R0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.090909 | 1.0 | 24.555556 | 2.47619996 |
| FCRA-AN-01 | R1 | 0.444444 | 0.666667 | 0.0 | 0.444444 | 0.444444 | 0.3 | 0.5 | 0.7 | 8.555556 | 3.87541225 |
| FCRA-AN-01 | S0 | 0.444444 | 0.666667 | 0.0 | 0.444444 | 0.444444 | 0.3 | 0.333333 | 0.7 | 9.666667 | 0.06682608 |
| FCRA-AN-01 | S1 | 0.444444 | 0.555556 | 0.0 | 0.444444 | 0.444444 | 0.2 | 0.333333 | 0.8 | 11.777778 | 0.06606186 |
| RB-02 | B0 | 0.6 | 0.6 | 0.2 | 0.6 | 0.6 | 0.2 | 1.0 | 0.8 | 17.2 | 6.4716806 |
| RB-02 | B1 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.1 | 1.0 | 0.9 | 22.6 | 2.09956403 |
| RB-02 | R0 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.1 | 1.0 | 0.9 | 24.6 | 1.14732957 |
| RB-02 | R1 | 0.2 | 0.6 | 0.0 | 0.0 | 0.2 | 0.2 | 0.25 | 0.8 | 11 | 2.72980333 |
| RB-02 | S0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.090909 | 1.0 | 20 | 0.02123717 |
| RB-02 | S1 | 0.0 | 0.2 | 0.0 | 0.0 | 0.0 | 0.2 | 0.166667 | 0.8 | 19.6 | 0.02899435 |
| W1C-COUNTEROFFER | B0 | 0.111111 | 0.166667 | 0.055556 | 0.055556 | 0.111111 | 0.3 | 1.0 | 0.7 | 39.944444 | 12.93813922 |
| W1C-COUNTEROFFER | B1 | 0.111111 | 0.333333 | 0.055556 | 0.055556 | 0.111111 | 0.6 | 1.0 | 0.4 | 40.333333 | 5.69755195 |
| W1C-COUNTEROFFER | R0 | 0.055556 | 0.111111 | 0.055556 | 0.055556 | 0.055556 | 0.2 | 1.0 | 0.8 | 49.666667 | 0.57923859 |
| W1C-COUNTEROFFER | R1 | 0.111111 | 0.444444 | 0.0 | 0.055556 | 0.111111 | 0.5 | 0.333333 | 0.5 | 39.166667 | 2.57330194 |
| W1C-COUNTEROFFER | S0 | 0.055556 | 0.111111 | 0.0 | 0.0 | 0.055556 | 0.2 | 0.25 | 0.8 | 55.277778 | 0.04321192 |
| W1C-COUNTEROFFER | S1 | 0.055556 | 0.222222 | 0.055556 | 0.055556 | 0.055556 | 0.4 | 1.0 | 0.6 | 47.111111 | 0.04195329 |
| W1C-DENIAL | B0 | 0.2 | 0.266667 | 0.066667 | 0.2 | 0.2 | 0.3 | 1.0 | 0.7 | 44.2 | 8.2022009 |
| W1C-DENIAL | B1 | 0.133333 | 0.266667 | 0.066667 | 0.133333 | 0.133333 | 0.3 | 1.0 | 0.7 | 38.733333 | 4.25939532 |
| W1C-DENIAL | R0 | 0.066667 | 0.066667 | 0.0 | 0.0 | 0.066667 | 0.1 | 0.2 | 0.9 | 44 | 0.91407281 |
| W1C-DENIAL | R1 | 0.2 | 0.2 | 0.066667 | 0.2 | 0.2 | 0.2 | 1.0 | 0.8 | 27.2 | 2.94098165 |
| W1C-DENIAL | S0 | 0.0 | 0.066667 | 0.0 | 0.0 | 0.0 | 0.1 | 0.1 | 0.9 | 49.733333 | 0.03968358 |
| W1C-DENIAL | S1 | 0.066667 | 0.066667 | 0.066667 | 0.066667 | 0.066667 | 0.1 | 1.0 | 0.9 | 44 | 0.04059813 |

## Advancement checks

| Scorer | Mean delta | Questions up | Questions down | Ties | Units gained | Units lost | Numeric gate | Manual loss gate |
|---|---|---|---|---|---|---|---|---|
| BM25 | -0.116667 | 0 | 2 | 2 | 2 | 5 | False | not reached |
| cross_encoder | 0.158333 | 3 | 0 | 1 | 9 | 2 | True | fail |
| semantic | 0.016667 | 1 | 0 | 3 | 2 | 1 | False | not reached |

R1 meets the numeric conditions: `+0.158333`, three questions improve, and no
question has lower primary recall. It does not advance because its two lost
units are material. B1 worsens two questions and S1 improves only one.

## Every required-authority transition

| Scorer | Transition | Authority unit | Meaning |
|---|---|---|---|
| BM25 | gain | W1C-DENIAL:RB-COMPLETE-TIMING | 30-day completed-application timing |
| BM25 | gain | W1C-COUNTEROFFER:RB-ACTION-TIMING | 30-day notice of approval, counteroffer, or adverse action |
| BM25 | loss | W1C-DENIAL:RB-ACTUAL-FACTORS | reasons must describe actual considered factors |
| BM25 | loss | W1C-DENIAL:RB-PRINCIPAL-REASONS | specific principal reasons |
| BM25 | loss | W1C-COUNTEROFFER:RBP-COVERAGE | risk-based-pricing coverage |
| BM25 | loss | RB-02:RB-ACTUAL-FACTORS | reasons must describe actual considered factors |
| BM25 | loss | RB-02:RB-PRINCIPAL-REASONS | specific principal reasons |
| cross_encoder | gain | W1C-DENIAL:RB-ACTUAL-FACTORS | reasons must describe actual considered factors |
| cross_encoder | gain | W1C-DENIAL:RB-ECOA-FCRA-SEPARATION | ECOA reasons and score factors remain distinct |
| cross_encoder | gain | W1C-DENIAL:RB-PRINCIPAL-REASONS | specific principal reasons |
| cross_encoder | gain | W1C-COUNTEROFFER:RB-ACTION-TIMING | 30-day notice of approval, counteroffer, or adverse action |
| cross_encoder | gain | W1C-COUNTEROFFER:RBP-GENERAL-CONTENT | standard notice content |
| cross_encoder | gain | FCRA-AN-01:FCRA-CRA-CONTENT | consumer-reporting-agency notice content |
| cross_encoder | gain | FCRA-AN-01:FCRA-NOTICE-TRIGGER | consumer-report adverse-action trigger and notice |
| cross_encoder | gain | FCRA-AN-01:FCRA-REPORT-RIGHTS | free-report and dispute rights |
| cross_encoder | gain | FCRA-AN-01:FCRA-SCORE-CROSSREF | used-score disclosure cross-reference |
| cross_encoder | loss | W1C-DENIAL:FCRA-SCORE-FIELDS | score range, factors, date, and provider |
| cross_encoder | loss | W1C-COUNTEROFFER:RBP-GENERAL-RULE | general risk-based-pricing notice rule |
| semantic | gain | W1C-DENIAL:RB-ECOA-FCRA-SEPARATION | ECOA reasons and score factors remain distinct |
| semantic | gain | W1C-COUNTEROFFER:RB-ACTION-TIMING | 30-day notice of approval, counteroffer, or adverse action |
| semantic | loss | W1C-COUNTEROFFER:RBP-SPECIFIC-TERMS-EXCEPTION | specific-terms exception requires grant of requested terms |

## Known-good BM25 chunk movement under learned scorers

A known-good BM25 chunk is a B0 top-ten chunk that meets the frozen
qrel-positive intersection rule.

| Scorer | Question | Chunk | BM25 rank | Q0 score | Q1 score | Q0 rank | Q1 rank | Rank change | Movement |
|---|---|---|---|---|---|---|---|---|---|
| cross_encoder | W1C-DENIAL | FULL02:16661-18401 | 1 | -4.46547556 | 3.28559756 | 19 | 1 | 18 | up |
| cross_encoder | W1C-DENIAL | FULL02:12096-13792 | 3 | -5.45097637 | -0.40219158 | 48 | 3 | 45 | up |
| cross_encoder | W1C-DENIAL | FULL07:18767-20292 | 7 | -4.85564137 | -4.0271554 | 24 | 23 | 1 | up |
| cross_encoder | W1C-COUNTEROFFER | FULL11:0-1581 | 1 | -3.76607203 | -0.78274804 | 1 | 9 | -8 | down |
| cross_encoder | W1C-COUNTEROFFER | FULL09:0-1182 | 4 | -4.62995338 | -4.2664485 | 8 | 42 | -34 | down |
| cross_encoder | W1C-COUNTEROFFER | FULL02:4446-6165 | 8 | -6.01583672 | 0.95387173 | 38 | 5 | 33 | up |
| cross_encoder | RB-02 | FULL02:14901-16661 | 1 | -4.20080614 | -0.06708449 | 1 | 4 | -3 | down |
| cross_encoder | RB-02 | FULL02:12096-13792 | 3 | -9.33176136 | -1.13602924 | 24 | 9 | 15 | up |
| cross_encoder | FCRA-AN-01 | FULL07:18767-20292 | 3 | -2.7984736 | -3.01667309 | 11 | 9 | 2 | up |
| cross_encoder | FCRA-AN-01 | FULL07:15305-17041 | 5 | -2.80780506 | -3.90668106 | 12 | 12 | 0 | same |
| cross_encoder | FCRA-AN-01 | FULL08:1759-3467 | 7 | -4.28705359 | -1.0251199 | 33 | 2 | 31 | up |
| cross_encoder | FCRA-AN-01 | FULL07:17041-18767 | 10 | -2.91894174 | -2.59276462 | 14 | 8 | 6 | up |
| semantic | W1C-DENIAL | FULL02:16661-18401 | 1 | 0.79597914 | 0.80308479 | 10 | 1 | 9 | up |
| semantic | W1C-DENIAL | FULL02:12096-13792 | 3 | 0.78365892 | 0.73038371 | 15 | 38 | -23 | down |
| semantic | W1C-DENIAL | FULL07:18767-20292 | 7 | 0.75804715 | 0.73811685 | 32 | 27 | 5 | up |
| semantic | W1C-COUNTEROFFER | FULL11:0-1581 | 1 | 0.7925753 | 0.77268316 | 7 | 9 | -2 | down |
| semantic | W1C-COUNTEROFFER | FULL09:0-1182 | 4 | 0.72970231 | 0.73162084 | 73 | 47 | 26 | up |
| semantic | W1C-COUNTEROFFER | FULL02:4446-6165 | 8 | 0.76555501 | 0.80503321 | 22 | 1 | 21 | up |
| semantic | RB-02 | FULL02:14901-16661 | 1 | 0.71605177 | 0.74578716 | 16 | 8 | 8 | up |
| semantic | RB-02 | FULL02:12096-13792 | 3 | 0.71409087 | 0.72311724 | 17 | 21 | -4 | down |
| semantic | FCRA-AN-01 | FULL07:18767-20292 | 3 | 0.71455814 | 0.72895849 | 14 | 11 | 3 | up |
| semantic | FCRA-AN-01 | FULL07:15305-17041 | 5 | 0.69003797 | 0.68422344 | 21 | 37 | -16 | down |
| semantic | FCRA-AN-01 | FULL08:1759-3467 | 7 | 0.7491994 | 0.76222101 | 3 | 3 | 0 | same |
| semantic | FCRA-AN-01 | FULL07:17041-18767 | 10 | 0.7257997 | 0.7301238 | 8 | 10 | -2 | down |

The cross-encoder moved 8 up, 3 down, and 1 stayed fixed. Semantic ranking
moved 6 up, 5 down, and 1 stayed fixed.

## Named split units

| Authority unit | B0 | B1 | R0 | R1 | S0 | S1 |
|---|---|---|---|---|---|---|
| W1C-DENIAL:RB-ADVERSE-CONTENT | 0.000000 (miss) | 0.464677 (miss) | 0.000000 (miss) | 0.000000 (miss) | 0.000000 (miss) | 0.000000 (miss) |
| W1C-COUNTEROFFER:RBP-SCORE-CONTENT | 0.000000 (miss) | 0.000000 (miss) | 0.000000 (miss) | 0.149505 (miss) | 0.000000 (miss) | 0.000000 (miss) |
| RB-02:RB-ADVERSE-CONTENT | 0.000000 (miss) | 0.000000 (miss) | 0.000000 (miss) | 0.000000 (miss) | 0.000000 (miss) | 0.535323 (miss) |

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
