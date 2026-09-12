# SQLite legal-structure chunking probe — Manual Review, Version 1

Status: **complete**

## Review coverage

Reviewed all 12 result sets, all 120 candidates, all 47 qrels across three
arms, all 141 qrel-cell evaluations, every gain and loss, every partial
overlap, and exact source provenance. The analyzer and direct review agree on
all transitions. No model answer or judge output exists.

## Named split-unit transitions

| Qrel evaluation | C0 | P1 | S1 | Rank and budget evidence |
|---|---|---|---|---|
| `W1C-DENIAL:RB-ADVERSE-CONTENT` | Missed | Missed | Missed | No candidate in any arm overlapped the span at ranks 1–10. |
| `W1C-COUNTEROFFER:RBP-SCORE-CONTENT` | Missed | Missed | Missed | No candidate in any arm overlapped the span at ranks 1–10. |
| `RB-02:RB-ADVERSE-CONTENT` | Missed | Missed | Missed | No candidate in any arm overlapped the span at ranks 1–10. |

The three evaluations represent two distinct authority spans. Neither legal
chunker recovered either span. New boundaries did not move them into the
returned set.

## All-item transitions

| Transition | P1 minus C0 | S1 minus C0 | Material examples |
|---|---:|---:|---|
| recovered → recovered | 5 | 3 | Both treatments retained the staged-system rule for RB-02. |
| missed → recovered | 5 | 2 | P1 gained four FCRA notice/score units and counteroffer timing; S1 gained one enquiries and one key-factor unit. |
| missed → missed | 32 | 35 | All three named split evaluations stayed missed. |
| recovered → missed | 5 | 7 | Both treatments lost Regulation B principal-reason and actual-factor units for denial and RB-02. |

P1's five gains were exactly offset by five losses. S1 gained two and lost
seven. Neither treatment has a clean split-only improvement.

## Matter findings

| Matter | C0 | P1 | S1 | Review finding |
|---|---:|---:|---:|---|
| W1C-DENIAL | `0.200000` | `0.066667` | `0.133333` | Both treatments lost the principal-reasons and actual-factors units. S1 added fifth-enquiries but remained worse. |
| W1C-COUNTEROFFER | `0.111111` | `0.111111` | `0.000000` | P1 swapped risk-based-pricing coverage for Regulation B timing. S1 returned only short fragments below the 80% qrel threshold. |
| RB-02 | `0.600000` | `0.200000` | `0.200000` | Both treatments retained staged-system authority but lost principal reasons and actual factors. |
| FCRA-AN-01 | `0.222222` | `0.666667` | `0.222222` | P1 produced a large question-specific gain. S1 swapped score fields for key-factor order and did not improve recall. |

## Ranking mechanism review

P1 increased the mean indexed chunks from `111.0` to `225.0`. S1 increased it
to `575.5`. This changed BM25 document-length normalization and the rank order.
It did not merely place more text under the 8,000-character budget.

P1 ranked useful FCRA statutory paragraphs at positions 2–5 for FCRA-AN-01,
which explains its `+0.444445` question gain. The same boundary rule pushed
the Regulation B principal-reason and actual-factor text out of the top ten on
denial and RB-02. S1 returned many very short fragments. For counteroffer, its
top risk-based-pricing fragments covered only 288 characters of the larger
qrels and did not meet the unchanged 80% rule.

The named split spans had zero returned overlap in every arm. Their failure is
therefore ranking or query selection at the ten-result cutoff, not a remaining
boundary-coverage failure inside a returned candidate.

## Integrity and evaluator review

All 120 candidates match exact source ID, offsets, text, and text hash. The
four current-mode preflight cells match the prior Oracle S1 candidates exactly.
The first parity artifact is a preserved comparison-script failure caused by
host plugin identity metadata; corrected attempt 2 passes all four cells.

The scored run produced 12 starts, 12 operations, and 12 successful finishes.
The frozen post-run checker incorrectly expected 42 events instead of the
complete 36-event lifecycle. `run-validation-reconciliation-v1.json` verifies
all event types, cells, modes, outputs, and provenance without changing the
frozen runner or outputs.

The qrel instrument is unchanged. Review found no source, interval, budget,
or transition-count error.

## Manual gate

Fail for advancement. C0 remains the observed leader. Neither treatment
recovers a named split evaluation. P1 loses two of four questions and five
qrels; S1 loses three of four questions and seven qrels. Apply the frozen
`no useful chunking improvement` rule. Stop chunking work and test query
construction or reranking next.
