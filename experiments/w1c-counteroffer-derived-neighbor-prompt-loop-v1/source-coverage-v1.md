# W1C-COUNTEROFFER Derived-Neighbor Prompt Loop — Source Coverage, Version 1

Status: **pending generated-question validation**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| Seed | All six items and four guards | Regulation B, FCRA, and Regulation V duties stated in the frozen controls | `full-clean-authority-v1.md` | FULL01-FULL13 | Historical pass | Private controls only | Include for process probe |

## Candidate packet leakage check

- [x] No held-out answer in the source packet.
- [x] No private required-issue checklist in the source packet.
- [x] No private critical-error guard in the source packet.
- [x] No question-specific conclusion in teaching material.

## Gate

Status: **fail until every generated control resolves and coverage validates**

Historical W1C controls lack authority IDs. FULL01-FULL13 are the stable IDs of
the exact 13 complete source files in the frozen packet. They are coarse source
units, not an atomic authority map. The runner must stop if a derived control
needs any other source or if coverage is incomplete.
