# SQLite Adaptive Multi-Query Retrieval V1 — Manual Review, Version 1

Status: **complete — manual advancement gate failed**

## Review coverage

The review covered all four candidate-visible inputs, all 15 model calls, all
25 searches, all 12 source-read requests, all submitted spans, all 47 paired
qrel transitions, and both `recovered → missed` transitions. There was no legal
answer and no judge. No transition was sampled.

## Material answer findings

| Question | Lost unit | What the treatment kept | Review | Severity |
|---|---|---|---|---|
| W1C-COUNTEROFFER | `RBP-COVERAGE` | The packet included the substantially overlapping trigger in 12 C.F.R. § 1022.72(a), plus the general rule, content, timing, and exception material. | Exact qrel loss, but no material loss of the applicability rule. The model did not retrieve the § 1022.70 span. | Non-material |
| RB-02 | `RB-STAGED-SYSTEM` | The packet included the specific-reasons rule, actual-factor rule, notice content, timing, and record retention. | Material. The question is about a staged decision. The omitted commentary says reasons must come from the failed decision component. The model fully retrieved this span, then left it out of the packet. | Material |

The RB-02 loss is a verified intermediate-to-final transfer failure. It is also
a packet-selection and final coverage-check failure. It is not a BM25 ranking
failure because intermediate coverage was `1.0`.

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| recovered → recovered | 8 | Existing control-positive units were usually preserved. |
| missed → recovered | 16 | Regulation B timing and FCRA notice content improved. |
| missed → missed | 21 | Two named split units and several definitions or exceptions remained missing. |
| recovered → missed | 2 | `RBP-COVERAGE`; `RB-STAGED-SYSTEM`. |

## Evaluator review

No judge was called. All 47 qrels were exact spans in candidate-visible sources.
The 80% interval rule was recomputed. No evaluation error was found.

## Manual gate

**Fail.** `RB-02:RB-STAGED-SYSTEM` is a material treatment-caused loss. The
treatment is still the absolute retrieval leader, but it does not advance to a
repeated replication under the frozen rule.
