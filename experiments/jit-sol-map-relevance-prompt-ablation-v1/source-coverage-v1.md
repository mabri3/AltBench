# Sol High Graph-Relevance Prompt Ablation — Source Coverage, Version 1

Status: **pass before calls**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| W1C-ACCOUNT sensitivity | Reused account items and guards | Permissible purpose, account-review access, adverse-action duties, and notice content | Frozen account packet from prior experiment | Exact units recorded in prior source review | Yes | No | Reuse passed package |
| W1C-COUNTEROFFER strict | Reused counteroffer items and guards | Regulation B counteroffer/adverse-action branches, FCRA adverse-action duties, and Regulation V risk-based-pricing coverage | Frozen counteroffer packet from prior experiment | Exact units recorded in prior source review | Yes | No | Reuse passed package |
| FC-18 strict | Reused FC-18 items and guards | Identity-theft notice trigger, collection/transfer limits, enumerated transfer categories, and refurnishing controls | Frozen FC-18 packet from prior experiment | Exact units recorded in prior source review | Yes | No | Reuse passed package |
| FC18-N2 strict, two prompt versions | Reused FC18-N2 items and guards | Required repurchase, continuing collection, parallel transfer limits, and control duties | Frozen FC-18 packet from prior experiment | Exact units recorded in prior source review | Yes | No | Reuse passed package |
| FC18-N1 strict | Reused FC18-N1 items and guards | Pre-notice placement, post-notice calls and sale, transfer categories, and refurnishing controls | Frozen FC-18 packet from prior experiment | Exact units recorded in prior source review | Yes | No | Reuse passed package |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-issue checklist.
- [x] No private critical-error guard.
- [x] No question-specific conclusion in teaching material.

## Gate

Status: **pass**

This experiment changes only the graph system instruction. It reuses the exact
candidate-visible messages and the same source-reviewed evaluator packages
that passed `jit-sol-map-luna-final-adherence-v1`. The complete resolved prompt
review keeps all evaluator-private content outside candidate messages. No item
or guard is added, removed, or changed.
