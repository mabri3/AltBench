# Wave 1C isolated question guide — Source Coverage, Version 1

Status: **failed isolation gate**

## Coverage rule

Every scored proposition and guard must retain exact candidate-visible
authority. Evaluator-only law cannot make an item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| W1C-DENIAL | All prior items and guards | Causation, Regulation B reasons, § 615(a), score and notice content | Prior exact denial packet | Exact frozen packet | Yes | No | Included |
| W1C-COUNTEROFFER | All prior items and guards | Independent § 1681a(k)(1)(B)(iv), accepted counteroffer, Regulation V | Prior exact counteroffer packet | Exact frozen packet | Yes | No | Included |
| W1C-ACCOUNT | All prior items and guards | § 1681b(a)(3)(A), Regulation B written notice, § 615(a), APR boundary | Prior exact account packet | Exact frozen packet | Yes | No | Included |
| RB-02 | All prior items and guards | Regulation B completed-application and actual-reasons rules | Prior exact RB-02 packet | Exact frozen packet | Yes | No | Included |
| FCRA-AN-01 | All prior items and guards | Permissible purpose, § 615(a), content, timing boundary | Prior exact FCRA packet | Exact frozen packet | Yes | No | Included |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-item checklist.
- [x] No private critical guard.
- [x] Each guide contains only source-grounded direction for its own question.

## Gate

Status: **failed before calls**

The reused `FCRA-AN-01` candidate packet begins with the foreign heading
`# W1C-DENIAL — fcra analysis packet`. No model call was permitted.
