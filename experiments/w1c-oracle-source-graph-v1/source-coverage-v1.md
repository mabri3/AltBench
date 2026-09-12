# Wave 1C Oracle Source Graph Applicability Probe — Source Coverage, Version 1

Status: **pass for source gate; experiment failed graph gate**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| W1C-DENIAL | Regulation B timing/content; FCRA § 615(a); score fields; enquiries; separate reasons | Exact Oracle packet under `inputs/W1C-DENIAL/` | Yes | Include |
| W1C-COUNTEROFFER | Accepted counteroffer; additive FCRA branch; Regulation V notice and exceptions | Exact Oracle packet under `inputs/W1C-COUNTEROFFER/` | Yes | Include |
| W1C-ACCOUNT | Account-review permissible purpose; existing-account action; FCRA notice; no-APR boundary | Exact Oracle packet under `inputs/W1C-ACCOUNT/` | Yes | Include |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-issue checklist in graph inputs.
- [x] No private critical-error guard in graph inputs.
- [x] No question-specific conclusion in graph inputs.

## Gate

The no-call source gate passed. The separate graph-audit gate failed for all
three questions, so no candidate calls were permitted.
