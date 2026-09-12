# SQLite BM25 rank-depth diagnostic — Results, Version 1

Status: **complete; mixed rank-depth result**

## Decision

Do not select query construction as the next test from this evidence. Every
one of the 30 top-ten misses reaches the frozen 80% qrel threshold somewhere
in the unchanged BM25 matching pool. Fourteen misses (`46.6667%`) are fully
recoverable by rank 50 across all four questions. Sixteen (`53.3333%`) require
a rank after 50.

The frozen reranking rule also does not pass. It required at least 50% of
top-ten misses to be recoverable by rank 50. The observed share is 46.6667%.
The outcome is therefore `mixed`, not a reranking or query-construction win.
A next experiment should test one bounded reranker and measure whether it can
promote both the rank-11-to-50 items and a defined sample of the deeper items.
That implementation needs separate authorization.

## Integrity

All four full rankings were frozen before qrel analysis. Their ranks 1–10
match stored C0 exactly for source ID, offsets, exact text, text hash, and
order. The run contains 444 candidates with valid exact provenance. There
were zero model calls, network calls, retries, replacements, or exclusions.

The first analyzer command stopped before reading or computing qrel results
because the standard scaffold already contained a placeholder
`analysis-v1.json`. The placeholder is preserved as
`analysis-placeholder-v1.json`. The unchanged frozen analyzer then ran once.
This did not change rankings, parity, metrics, or qrels.

- Raw rankings SHA-256: `51f1899afda0cdfe33b2bbebed2eee583553203315febcde461bc7da3065bf9c`.
- Top-ten parity SHA-256: `0ff1a03c02b5f35729659fd8da0dd51b853da29cef1cf06406e08088975a214d`.
- Analysis SHA-256: `0ecbaaeb20ea20a0e7898b6c5a88ea0dfe1daf6ab0b1d52f638b7ee8db92571e` before this results-only update.

## Recall by question

| Question | Qrels | Candidates | R@10 | R@20 | R@50 | Full recall |
|---|---:|---:|---:|---:|---:|---:|
| W1C-DENIAL | 15 | 136 | 0.266667 | 0.333333 | 0.533333 | 1.000000 |
| W1C-COUNTEROFFER | 18 | 172 | 0.166667 | 0.500000 | 0.611111 | 1.000000 |
| RB-02 | 5 | 57 | 0.600000 | 0.600000 | 0.800000 | 1.000000 |
| FCRA-AN-01 | 9 | 79 | 0.777778 | 0.888889 | 0.888889 | 1.000000 |
| **Micro, 47 qrels** | **47** | **444** | **0.361702** | **0.531915** | **0.659574** | **1.000000** |
| **Macro mean** | — | — | **0.452778** | **0.580556** | **0.708333** | **1.000000** |

The rank-ten macro value is the prior C0 `R@10` metric. It is not the prior
8,000-character primary recall value of `0.283333`.

## Top-ten miss distribution

| Question | Top-ten misses | `rankable_late` | `beyond_50` | Absent or partial |
|---|---:|---:|---:|---:|
| W1C-DENIAL | 11 | 4 | 7 | 0 |
| W1C-COUNTEROFFER | 15 | 8 | 7 | 0 |
| RB-02 | 2 | 1 | 1 | 0 |
| FCRA-AN-01 | 2 | 1 | 1 | 0 |
| **Total** | **30** | **14** | **16** | **0** |

All four questions contain at least one item fully recoverable by rank 50.
All four also contain at least one item that first reaches 80% after rank 50.
No top-ten miss is `absent_from_pool` or `partial_only`.

## Named split evaluations

| Qrel evaluation | First overlap | First 80% rank | Coverage at 50 | Class |
|---|---:|---:|---:|---|
| W1C-DENIAL Regulation B adverse-action content | 41 | 108 | 0.464677 | `beyond_50` |
| W1C-COUNTEROFFER Regulation V score content | 15 | 40 | 1.000000 | `rankable_late` |
| RB-02 Regulation B adverse-action content | 23 | 56 | 0.464677 | `beyond_50` |

The counteroffer split unit is recoverable by rank 40. The two repeated
Regulation B evaluations are not complete until ranks 108 and 56.

## Cause analysis

| Hypothesis | Evidence | Status |
|---|---|---|
| Most misses need query construction. | Zero of 30 misses are absent or permanently partial. Full recall is 1.0 for every question. | Contradicted for this matching pool. |
| A top-50 reranker is enough. | Fourteen misses are recoverable by 50, but 16 first satisfy after 50. | Not supported by the frozen threshold. |
| Rank depth is mixed. | Every question has both top-50 and beyond-50 misses. | Supported. |

The query is broad enough to match all required units somewhere. The present
problem is their position in the BM25 order. This does not prove that a
reranker can identify and promote them.

## Resources and limits

SQLite indexed and returned 444 matching chunks. Total index time was 43.177
ms and total query time was 5.020 ms on SQLite 3.51.0. Tokens and monetary cost
were zero.

This is four previously tested questions, supplied known-law subsets, one
chunker, one lexical query method, and one ranking algorithm. Full-pool recall
does not show that a practical context budget can include all relevant units.
It does not test reranker quality, answer quality, unseen questions, a router,
or an application default.
