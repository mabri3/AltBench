# Wave 1C independent-law verifier instruction — Source Coverage, Version 1

Status: **frozen; pending no-call parity gate**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| W1C-DENIAL | All items and guards | Reg B action/timing/content; FCRA notice/score/fifth factor; separation and combination | v3 `packets/oracle/W1C-DENIAL.md` | Exact packet | Yes | No | Included |
| W1C-COUNTEROFFER | All items and guards | Reg B accepted-counteroffer; independent §1681a(k)(1)(B)(iv); Reg V trigger, exception, content, timing | v3 `packets/oracle/W1C-COUNTEROFFER.md` | Exact packet | Yes | No | Included |
| W1C-ACCOUNT | All items and guards | Account-review permissible purpose; Reg B/FCRA notice; Reg V APR limit | v3 `packets/oracle/W1C-ACCOUNT.md` | Exact packet | Yes | No | Included |
| RB-02 | All items and guards | Reg B completed-application timing/content and actual reasons | `sources-v1/oracle/RB-02.txt` | Exact packet | Yes | No | Included |
| FCRA-AN-01 | All items and guards | permissible purpose, §615(a), score and fifth factor, no numeric timing | transfer `packets/judge/FCRA-AN-01.md` | Exact packet | Yes | No | Included |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-issue checklist.
- [x] No private critical-error guard.
- [x] No question-specific conclusion in teaching material.

## Gate

Status: **pending script hash/parity check before calls**

[State pass/fail, excluded items, and any version change required.]
