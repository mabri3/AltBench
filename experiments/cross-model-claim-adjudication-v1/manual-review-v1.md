# Cross-Model Claim Adjudication V1 — Manual Review, Version 1

Status: **not applicable; failed setup**

## Review coverage

No legal candidate answer or adjudication was produced. Review covers the
frozen inputs, static preflight, failed DeepSeek probe, and preserved error.

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| Setup | DeepSeek probe | None | Strict server-side schema rejected | Provider HTTP 400 | No | Fatal setup |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 0 | No legal calls |
| incorrect → correct | 0 | No legal calls |
| missing → correct | 0 | No legal calls |
| incorrect → incorrect | 0 | No legal calls |
| missing → missing | 0 | No legal calls |
| correct → incorrect | 0 | No legal calls |
| correct → missing | 0 | No legal calls |

## Evaluator review

No evaluator call or score occurred.

## Manual gate

Fail setup. Version 1 yields no legal-quality conclusion.
