# SQLite Issue-Focused Query Comparison V1 — Test Protocol, Version 1

Status before execution: `frozen; not run`

## Contrast

For each of four frozen questions, Q0 is the exact original public question and
Q1 is the passing issue-focused query in `queries-v1.json`. B0, R0, and S0 are
stored controls. B1 reruns unchanged SQLite FTS5 BM25 with Q1. R1 uses the
exact first 128 candidates, or the complete pool when smaller, from each frozen
BM25 pool. S1 uses the exact frozen
per-question semantic pools, 444 candidate instances in total. Each arm returns
ten candidates. There is no hybrid arm.

## Separation and execution

The four Q1 strings and construction review froze before evaluator access.
Candidate programs can read only public queries, sources, candidate pools,
stored scorer controls, model caches, and their own output paths. They cannot
read qrels, evaluator packages, Oracle or prior legal answers, required-item
labels, or private scores. B1, R1, and S1 run concurrently after all gates pass.
All scoring is local and offline. No legal-answer or judge model runs.

## Fixed controls

The source files and hashes, supplied known-law routes, 1,800-character chunks,
candidate provenance, SQLite behavior, pinned local models and caches,
reranker maximum depth 128, semantic pool of 444 instances, result count ten,
8,000-character primary budget, 47 qrels, 80% unit-coverage rule, score rules,
and stable input-order tie breaking remain unchanged. Failed V1 output is not
an input.

## Endpoints

The primary endpoint is macro mean required-authority recall within the first
8,000 returned characters. Secondary endpoints are recall at ranks 1, 3, 5,
and 10; precision at 10; mean reciprocal rank; unrelated-chunk rate; mean first
rank of required authority; positive-minus-negative chunk score separation;
question gains and losses; and authority-unit transitions. R and S also report
every recovered and lost unit, movements and scores for BM25-positive top-ten
chunks, and the three named split units.

A candidate is qrel-positive for precision, reciprocal-rank, and score
separation when its exact source interval covers at least `min(200 characters,
50% of the qrel length)`. A required authority unit is recovered when the union
of returned overlap covers at least 80% of its frozen interval. Mean authority
rank uses the first rank at which that 80% threshold is reached; unrecovered
units use pool depth plus one. All endpoint rules freeze before analysis.

Q1 advances for one scorer only if mean primary recall increases by at least
0.10, three or more questions improve, no question worsens, at least one
non-split authority unit is newly recovered, and manual review finds no
material treatment-caused loss. The report also names the absolute leader.

Stop as a failed setup if a stored hash changes, Q0 BM25 or R0 parity fails,
candidate provenance or pool size fails, a query boundary fails, a local cache
cannot score offline, an output would overwrite prior work, or a candidate
process reads evaluator material.
