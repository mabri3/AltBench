# Wave 1C isolated question guide clean rerun — Source Coverage, Version 1

Status: **passed before calls; unchanged through judgment**

## Coverage rule

Every scored proposition and critical guard must map to the same exact
candidate-visible official authority supplied to the judge. Each packet must
contain no foreign question ID, exact question, or fixed-fact signature.

## Proposition matrix

| Matter | Scope | Candidate and judge packet | Complete? | Correction | Disposition |
|---|---|---|---|---|---|
| W1C-DENIAL | All prior items and guards | Clean local copy of prior exact authority | Yes | None | Include |
| W1C-COUNTEROFFER | All prior items and guards | Clean local copy of prior exact authority | Yes | None | Include |
| W1C-ACCOUNT | All prior items and guards | Clean local copy of prior exact authority | Yes | None | Include |
| RB-02 | All prior items and guards | Clean local copy of prior exact authority | Yes | None | Include |
| FCRA-AN-01 | All prior items and guards | Clean local copy of prior exact FCRA authority | Yes | Heading only: `W1C-DENIAL` → `FCRA-AN-01` | Include after byte-diff gate |

## Candidate packet leakage check

- [x] No held-out answer.
- [x] No private required-item checklist.
- [x] No private critical guard.
- [x] No foreign question-specific guide entry.
- [x] Deterministic resolved-message scan passes.

## Gate

Status: **passed**

The FCRA packet differs only in the frozen first-line heading replacement.
All 25 resolved candidate contexts and five judge contexts passed the foreign-
matter scan.
