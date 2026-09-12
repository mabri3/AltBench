# Wave 1C audit-addendum preservation hook — Source Coverage, Version 1

Status: **pass by exact frozen reuse**

## Coverage rule

This experiment reuses the six exact candidate answers, audit ledgers,
questions, official candidate packets, judge packets, required items, and
critical guards from `fcra-wave-1c-isolated-paths-v1`. That experiment passed
independent legal material review and source/evaluator separation before its
calls.

| Matter | Required items | Guards | Candidate-visible authority | Status |
|---|---:|---:|---|---|
| W1C-DENIAL | 7 | 4 | Regulation B packet plus FCRA units A1-A10 and A24-A25 | Complete |
| W1C-COUNTEROFFER | 6 | 4 | Regulation B packet plus FCRA/Regulation V units A1-A21, A24-A25, A27-A29 | Complete |
| W1C-ACCOUNT | 6 | 4 | Regulation B packet plus FCRA/Regulation V units A1-A10, A22, A24-A26 | Complete |

## Separation check

- The hook reads only the exact final answer and exact candidate-visible audit
  ledger.
- The audit calls did not receive private required items, guards, judge
  answers, or prior scores.
- The hook runner must reject an audit message containing `PRIVATE REQUIRED`,
  `PRIVATE CRITICAL`, or `CANDIDATES`.
- Private evaluator controls enter only the isolated judge prompt after both
  candidate outputs are frozen.

## Gate

Pass, subject to exact hash and leakage checks in the no-call preflight.
