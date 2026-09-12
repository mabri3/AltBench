# SQLite legal-structure chunking probe — Source Coverage, Version 1

Status: **frozen; pass**

## Coverage rule

This probe reuses the exact four questions, 13 candidate-visible sources,
known-law routes, 47 qrels, 80% interval-coverage rule, and precision rule from
`sqlite-law-level-retrieval-v1`. No scored proposition or candidate authority
changes. The prior source coverage and manual review found no missing or
ambiguous qrel.

## Incorporated coverage record

| Record | Frozen SHA-256 | Use here |
|---|---|---|
| `sqlite-law-level-retrieval-v1/questions-v1.json` | `b9b172e30174b787addaaee3591f8a960db14ee7cdf651176ca619002a827604` | Exact candidate questions and queries. |
| `sqlite-law-level-retrieval-v1/sources-v1.json` | `4934a82c977892b1185c4e656a6da5ac8835a93a5a86b023b312ea6ef6c3fc70` | Exact candidate-visible authority and source order. |
| `sqlite-law-level-retrieval-v1/routes-v1.json` | `c85bfc24543a0dc9cf7cc143c9f48c762d7b60ee7d45dbeaae4acd5737e3bce6` | Exact supplied known-law subsets. |
| `sqlite-law-level-retrieval-v1/private/qrels-v1.json` | `01e4d6086f3a7ab7f24bc7b4f68d7ed2404674f8b5c7acdde70d7259e239290d` | Exact private evaluator units. |
| `sqlite-law-level-retrieval-v1/source-coverage-v1.md` | `3b71905f2f2347be083b884cfe8d9d7bc6283890da73ef49c06e8a1d91569f9c` | Complete proposition-to-source audit. |

All 47 proposition rows are incorporated by reference. Freeze must recompute
these hashes. Any mismatch is a failed setup, not an updated input.

## Named boundary diagnostics

| Matter | Qrel | Source and exact span | Current chunks | Required observation |
|---|---|---|---|---|
| W1C-DENIAL | `W1C-DENIAL:RB-ADVERSE-CONTENT` | FULL02 `5698:6703` | Crosses two current chunks. | Recovery, rank, coverage, and budget position in C0/P1/S1. |
| W1C-COUNTEROFFER | `W1C-COUNTEROFFER:RBP-SCORE-CONTENT` | FULL12 `1576:2586` | Crosses two current chunks. | Recovery, rank, coverage, and budget position in C0/P1/S1. |
| RB-02 | `RB-02:RB-ADVERSE-CONTENT` | FULL02 `5698:6703` | Crosses two current chunks. | Recovery, rank, coverage, and budget position in C0/P1/S1. |

The denial and RB-02 rows are two question-specific evaluations of one exact
authority span. Results must report three evaluations and two distinct spans.

## Candidate/evaluator separation gate

- [x] Candidate sources contain no held-out answer or private evaluator item.
- [x] Supplied routes and questions are candidate-visible inputs from the
  prior valid experiment.
- [x] Plugin and runner contain no qrel path, qrel ID, required-item
  text, guard, prior output, or result.
- [x] Runner and analyzer are separate; the runner cannot load qrels. Raw
  outputs and host traces must exist before the analyzer can run.
- [x] Legal boundary grammar was pre-registered before implementation and
  before inspecting source text at the named qrel spans. The already known
  qrel IDs, source IDs, and offsets did not supply marker text.
- [x] Every chunk mode covers each source's non-separator text exactly once,
  with no overlaps, no text change, and stable order. Only blank-line
  separator characters may remain unindexed, matching the frozen control.

## Gate

Pass. All inherited hashes match. The legal grammar, plugin, schedule, runner,
analyzer, separation checks, lossless non-separator partition checks, and four
control-parity probes pass. The first parity artifact is preserved as a failed
comparison implementation; corrected attempt 2 matches all four prior S1
candidate lists exactly.
