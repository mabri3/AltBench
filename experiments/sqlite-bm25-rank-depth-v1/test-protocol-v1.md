# SQLite BM25 rank-depth diagnostic — Test Protocol, Version 1

Status: **frozen before run**

## Decision question

Are the current C0 top-ten misses recoverable by rank 50 in the exact unchanged
SQLite BM25 order, or do most remain absent or partial by rank 50?

## Hypotheses and unit

The unit is one question-level complete ranking. Run exactly four cells in the
order in `schedule-v1.json`. There are no repetitions.

| Hypothesis | Prediction |
|---|---|
| Reranking is next. | At least half of all top-ten misses reach 80% coverage by rank 50 across at least three questions. |
| Query construction is next. | More than half of all top-ten misses have no overlap by rank 50 or only partial overlap that never reaches 80% at full depth. |
| Mixed cause. | Neither rule passes; report the questions for each class. |

## Held constant

Freeze the prior exact questions, known-law subsets, 13 sources, 47 qrels,
current 1,800-character chunks, query tokenization and OR expression, SQLite
FTS5 `unicode61`, BM25 ascending order, source-order tie-break, and start-offset
tie-break. The only operational change is removal of SQL `LIMIT 10` so all
matching chunks are visible. There are no models, tools, answer generation, or
8,000-character answer-context budget in this rank diagnostic.

## Integrity gates

The retrieval runner can read only questions, routes, source manifests, and
source text. It freezes all four rankings before the separate analyzer reads
qrels. It cannot read evaluator packages, answers, required labels, or prior
analysis.

A separate check compares ranks 1–10 with stored C0. Source ID, start, end,
exact text, text SHA-256, and order must match for all four questions. A
difference is a failed setup. Do not analyze it or retry it.

## Metrics

For every qrel, report top-ten satisfaction, first overlap rank, first
cumulative 80% rank, coverage and satisfaction at 20, 50, and full depth, and
the never-satisfied reason. Report recall at 10, 20, 50, and full depth by
question, as a 47-qrel micro aggregate, and as a four-question macro mean.
Report the three named split evaluations separately.

Classify every top-ten miss, in this order:

1. `rankable_late`: first 80% rank is 11–50.
2. `beyond_50`: first 80% rank is greater than 50.
3. `partial_only`: overlap exists by 50, but full depth never reaches 80%.
4. `absent_from_pool`: no overlap exists by 50 and full depth never reaches
   80%.

## Frozen decision rule

- Recommend reranking only if `rankable_late` is at least 50% of all top-ten
  misses and occurs in at least three questions.
- Otherwise recommend query construction if `absent_from_pool` plus
  `partial_only` is more than 50% of all top-ten misses.
- Otherwise report a mixed result and name the affected questions.

These thresholds define “substantial share” and “most” before execution. The
result does not authorize the next implementation.

## Failure and scope

There is no retry, replacement, exclusion, or post-hoc qrel change. Preserve a
failed setup. Do not change plugins, the app, Harness, sources, qrels, chunking,
queries, ranking, dependencies, or prior experiment files. Do not make model
or network calls, commits, pushes, or deployments.

## Freeze checklist

- [x] Origin and decision rule complete.
- [x] Four-cell schedule complete.
- [x] Source-to-qrel coverage inherited by exact hashes.
- [x] Candidate/evaluator separation tested.
- [x] Expected model and network calls are zero.
- [x] Exact inputs and scripts hashed in `freeze-manifest-v1.json`.
