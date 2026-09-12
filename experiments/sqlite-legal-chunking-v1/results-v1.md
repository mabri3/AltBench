# SQLite legal-structure chunking probe — Results, Version 1

Status: **complete; does not advance**

## Decision

Stop working on chunking. Current 1,800-character chunks remain the observed
retrieval leader at `0.283333` mean required-authority recall. Legal paragraphs
score `0.261111`; legal subparagraphs score `0.138889`. Neither treatment
recovers any of the three named split evaluations. The frozen outcome is
`no useful chunking improvement`. Test query construction or reranking next.

Do not run answer quality and do not promote either structured chunker. The
new plugin remains absent from the starter Harness and exists only as a frozen,
explicit experiment artifact.

## Integrity

All 12 planned result sets completed once. All 120 candidates passed exact
source-ID, offset, text, and text-hash validation. Each arm ran four times
through the real host. There were zero model calls, network calls, tokens,
cost, retries, replacements, exclusions, or missing cells.

The frozen checker has one preserved validation defect. It expected 42 host
events. The actual complete lifecycle is 36 events: 12 starts, 12 operations,
and 12 successful finishes. The separate reconciliation verifies every event,
cell, mode, and candidate. This does not change a treatment or metric.

- Freeze manifest SHA-256: `0138ca7353279df771455b055c2f97a1b7b2471cef1e705f400840bfeec5523a`.
- Raw results SHA-256: `afa7785254f850393bb66ea6160d0fc1e55b591683e870816291a7a5bdf1abc7`.
- Host trace SHA-256: `e6e53dfb87f6986e26fb416376ba05fc03e4944f0152ccbc689b7e1f0fdc9864`.
- Analysis SHA-256: `09c63ea909fd96debf94fd92f0c5b0e174eaf9628051e2a879ff526383e29d78` before this results-only update.
- Validation reconciliation SHA-256: `b9514d1518a78f165eb4697a601bf9761c7882cbb79fc7249b19ce8056068ae3`.

## Frozen decision rules

| Outcome | Required | Observed for best treatment P1 | Result |
|---|---|---|---|
| Broad material improvement | Mean delta at least `+0.10`; positive on at least 3/4 questions; no negative question; one non-split gain. | `-0.022222`; 1 positive, 2 negative, 1 equal; five non-split gains and five losses. | Fail. |
| Secondary chunking problem | Broad gate fails; named split recovery; no loss; all gains are named splits. | Zero named split recoveries; five losses. | Fail. |
| No useful chunking improvement | Every other valid result. | Valid run; both earlier rules fail. | Pass. |

## Absolute retrieval ranking

| Rank | Configuration | Recall ≤8K | R@1 | R@3 | R@5 | R@10 | P@10 | MRR | Unrelated rate |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | C0 current 1,800 | 0.283333 | 0.080556 | 0.241667 | 0.283333 | 0.452778 | 0.300000 | 0.833333 | 0.700000 |
| 2 | P1 legal paragraph | 0.261111 | 0.080556 | 0.205556 | 0.261111 | 0.277778 | 0.250000 | 0.750000 | 0.750000 |
| 3 | S1 legal subparagraph | 0.138889 | 0.080556 | 0.138889 | 0.138889 | 0.138889 | 0.200000 | 0.875000 | 0.800000 |

C0 leads the primary endpoint, recall at 3, 5, and 10, precision at 10, and
unrelated-chunk rate. S1's higher MRR reflects an early short relevant fragment;
it does not offset its much lower authority-unit recall.

## Consistency by matter

| Question | C0 | P1 | S1 | Leader |
|---|---:|---:|---:|---|
| W1C-DENIAL | 0.200000 | 0.066667 | 0.133333 | C0 |
| W1C-COUNTEROFFER | 0.111111 | 0.111111 | 0.000000 | C0/P1 tie |
| RB-02 | 0.600000 | 0.200000 | 0.200000 | C0 |
| FCRA-AN-01 | 0.222222 | 0.666667 | 0.222222 | P1 |

P1 has a large FCRA-specific gain but is negative on denial and RB-02. S1 is
negative on three questions and equal on FCRA. No structured chunker is broad
or consistent.

## Paired causal contrasts

| Contrast | Mean delta | Positive | Negative | Equal | Gains | Losses |
|---|---:|---:|---:|---:|---:|---:|
| P1 minus C0 | -0.022222 | 1 | 2 | 1 | 5 | 5 |
| S1 minus C0 | -0.144444 | 0 | 3 | 1 | 2 | 7 |

P1 gained `+0.444445` on FCRA-AN-01 but lost `-0.400000` on RB-02 and
`-0.133333` on denial. S1 never improved question-level recall.

## Named split evaluations

| Qrel evaluation | C0 | P1 | S1 |
|---|---|---|---|
| W1C-DENIAL Regulation B adverse-action content | No overlap | No overlap | No overlap |
| W1C-COUNTEROFFER Regulation V score content | No overlap | No overlap | No overlap |
| RB-02 Regulation B adverse-action content | No overlap | No overlap | No overlap |

New boundaries did not recover the target spans. The top-ten ranker never
returned an overlapping chunk in any arm.

## Resource measurements

| Arm | Mean returned chars | Mean elapsed ms | Plugin-process ms | Mean chunks indexed |
|---|---:|---:|---:|---:|
| C0 | 16,284.25 | 80.814 | 319.599 | 111.0 |
| P1 | 12,249.00 | 81.511 | 321.833 | 225.0 |
| S1 | 7,527.50 | 81.405 | 321.239 | 575.5 |

Four pre-freeze parity probes and 12 scored plugin calls ran. Tokens and cost
were zero. Resource measures have no selection weight.

## Cause analysis

| Hypothesis | Prediction | Evidence | Status |
|---|---|---|---|
| Structured chunks broadly improve retrieval. | Broad positive recall with no matter loss. | Both mean deltas are negative; P1 loses two matters and S1 loses three. | Rejected. |
| Chunking is a secondary split-unit problem. | Named split recovery without other losses. | All three stay at zero overlap; both treatments cause losses. | Rejected for these implementations. |
| Query or ranking is the main remaining problem. | Target spans remain outside the top ten after boundaries change. | Every named split span has zero returned overlap in all arms. | Supported. |
| Smaller chunks only improve budget use. | More short candidates raise recall consistently. | S1 returns fewer characters but has the lowest recall; P1 changes sign by matter. | Contradicted. |

The treatment changed BM25 document units and therefore rank order. P1 moved
useful FCRA paragraphs upward but moved controlling Regulation B paragraphs
out. S1 fragmented larger qrels into short candidates that often could not
reach 80% coverage unless several related fragments ranked together.

## Limits

This is four previously tested questions, one frozen corpus, two generic legal
marker grammars, one SQLite FTS5 ranker, and one exact qrel instrument. It does
not test learned or source-native hierarchy, overlapping parent-child chunks,
query expansion, reranking, semantic retrieval, answer quality, unseen
questions, or a product default. The FCRA-specific P1 gain is real for this
set, but the frozen rule rejects it because larger losses occur elsewhere.

## Next step

Stop chunking work. The next smallest diagnostic should keep C0 chunks,
sources, supplied law subsets, qrels, result count, and 8,000-character budget
fixed and change either query construction or one bounded reranker—not both.
Do not run answer quality, build a router, add a graph, or promote either
structured chunker from this result.
