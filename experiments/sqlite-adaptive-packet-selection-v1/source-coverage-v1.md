# SQLite Adaptive Packet Selection V1 — Source Coverage

Status: **pass for the frozen selection-only universe**

## Candidate-visible pool

Every unit is exact text from the frozen source corpus. Units come only from
stored B0 packets, successful adaptive BM25 results, and accepted adaptive
reads. The candidate also sees exact stored B0 and A1 packets. It sees no qrel,
Oracle choice, required-item label, answer key, or prior score.

| Question | Qrels | At least 80% present in selectable pool | Structural ceiling |
|---|---:|---:|---:|
| W1C-DENIAL | 15 | 12 | 0.800000 |
| W1C-COUNTEROFFER | 18 | 14 | 0.777778 |
| RB-02 | 5 | 5 | 1.000000 |
| FCRA-AN-01 | 9 | 9 | 1.000000 |
| **Total** | **47** | **40** | — |

Seven qrels are absent or below 80% in the full selectable pool. This is not a
hidden candidate/evaluator mismatch. It is the fixed stored-candidate ceiling
that the selection-only experiment is designed to preserve. The advancement
rule does not require S1 to recover unavailable units. It requires S1 to match
or exceed A1 per question, preserve B0 and A1 positives without material loss,
and restore the staged-system unit.

The private exact feasibility gate found an adequate packet for every question
within 8,000 characters. Its unit IDs and qrel details remain evaluator-only.

## Leakage check

- No prior legal answer or answer key is present.
- No qrel ID, label, source span, or Oracle packet is present in candidate data.
- No required-item or guard checklist is present.
- No question-specific correction names the staged-system loss.
- The generic prompt requests issue coverage without stating expected issues.

## Gate

Pass. Candidate and evaluator roles are separate. The stored-material ceiling
is explicit, measured before calls, and aligned with the decision rule.
