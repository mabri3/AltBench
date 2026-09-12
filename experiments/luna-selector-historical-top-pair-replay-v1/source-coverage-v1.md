# Luna Selector Historical Top-Pair Replay V1 — Source Coverage, Version 1

Status: **pass**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| All 56 cells | Legal basis to distinguish the two answers | `schedule-v1.json` | Exact `authority_and_question` copied from the historical oracle-V candidate revision input through the official-authority cutoff | Yes | No | Pass |
| All 56 cells | Higher historical quality score | Each named historical primary judge manifest, linked by `historical_judge_cell` | Stored aggregate and dimension profiles; never supplied to Luna | N/A | Yes, evaluator-only by design | Pass as target label only |

## Candidate packet leakage check

- [x] No held-out answer in the selector input beyond the two answers being compared.
- [x] No private required-issue checklist.
- [x] No private critical-error guard.
- [x] No question-specific conclusion in the authority packet.

## Gate

Status: **pass**. `preflight-v1.json` verifies all source hashes, answer hashes,
authority cutoffs, and absence of the audit/draft markers. The schedule contains
only non-tied primary-aggregate pairs. No source repair is permitted after
freeze.
