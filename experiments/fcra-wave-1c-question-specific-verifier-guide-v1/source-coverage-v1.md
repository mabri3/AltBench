# Wave 1C question-specific verifier guide — Source Coverage, Version 1

Status: **passed before calls**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| W1C-DENIAL | All items and guards | Fixed contribution, Reg B reasons, § 615(a), score and notice content | prior exact denial oracle packet | exact packet | Yes | No | Included |
| W1C-COUNTEROFFER | All items and guards | independent § 1681a(k)(1)(B)(iv), Reg B acceptance, Reg V notice | prior exact counteroffer oracle packet | exact packet | Yes | No | Included |
| W1C-ACCOUNT | All items and guards | § 1681b(a)(3)(A), Reg B written notice, § 615(a), APR boundary | prior exact account oracle packet | exact packet | Yes | No | Included |
| RB-02 | All items and guards | Reg B completed-application and actual-reasons rules | prior exact RB-02 oracle packet | exact packet | Yes | No | Included |
| FCRA-AN-01 | All items and guards | permissible purpose, § 615(a), full content and timing limit | prior exact FCRA-AN-01 packet | exact packet | Yes | No | Included |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-issue checklist.
- [x] No private critical-error guard.
- [x] Guide contains only source-grounded branch instructions and fixed public facts.

## Gate

Status: **passed**. The deterministic preflight confirmed complete candidate
and evaluator authority, no evaluator-only scoring law, exact stored-control
parity, and guide-only prompt differences. No item was excluded and no source
version changed.
