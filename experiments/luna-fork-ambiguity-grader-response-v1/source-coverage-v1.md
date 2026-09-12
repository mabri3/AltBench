# Luna Medium Fork Ambiguity Grader Response V1 — Source Coverage, Version 1

Status: **passed before calls**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| W1CCOUNTEROFFER-N4 | I01-I08; G01-G04 | Regulation B action, FCRA adverse action, requested-terms exception, timing, and records | Frozen W1 candidate packet | §§ 1002.2, 1002.9, 1002.12, 1681a, 1681m, 1022.70-.74 | Yes | Reference answer and state boundaries only | Include |
| FC18-N2 | 01-06; G1-G3 | Required repurchase, continuing collection bar, and refurnishing controls | Frozen FC-18 candidate packet | §§ 1681c-2, 1681m(f), 1681s-2(a)(6) | Yes | Reference answer and state boundaries only | Include |
| CX-17 | 01-09; G1-G3 | Regulation B actual reasons and FCRA score and CRA content | Frozen CX-17 candidate packet | § 1002.9 and interpretations; §§ 1681g, 1681m | Yes | Item labels and guards only | Include |
| FC-18 | 01-07; G1-G3 | Identity-theft debt transfer, collection, and refurnishing | Frozen FC-18 candidate packet | §§ 1681c-2, 1681m(f), 1681s-2(a)(6) | Yes | Item labels and guards only | Include |

## Candidate packet leakage check

- [x] No held-out answer enters candidate prompts.
- [x] No private required-issue checklist enters candidate prompts.
- [x] No private critical-error guard enters candidate prompts.
- [x] The shared state is prior candidate output, not teaching material.

## Gate

Status: **pass**. This experiment reuses the exact packets and evaluated item
universe that passed the prior source audit. No scored item or authority is
added. The Luna state changes the candidate output only. The deterministic
fork uses only the admitted candidate objection and the unchanged shared
answer. Private evaluator material remains judge-only.
