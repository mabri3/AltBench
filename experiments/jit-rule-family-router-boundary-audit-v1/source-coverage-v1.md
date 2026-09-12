# JIT rule-family boundary and router audit — Input Coverage, Version 1

Status: **pass for a question-only routing audit**

## Coverage rule

This experiment does not score legal answers. Its required evidence is the
public question, fixed facts, and requested decision. Every seed and neighbor
must appear exactly once in the route table.

## Input matrix

| Legacy family | Seed source | Neighbor source | Questions | Covered? |
|---|---|---|---:|---|
| CX-17 | clean new-question freeze | CX-17 `questions.json` | 6 | Yes |
| FC-13 | corrected seed config | FC-13 v2 `questions.json` | 6 | Yes |
| FC-17 | seed config | FC-17 `questions.json` | 6 | Yes |
| FC-18 | seed config | FC-18 `questions.json` | 6 | Yes |
| FCRA-AN-01 | seed config | FCRA `questions.json` | 6 | Yes |
| RB-02 | seed config | RB `questions.json` | 6 | Yes |
| W1C-COUNTEROFFER | seed config | counteroffer `questions.json` | 6 | Yes |
| W1C-DENIAL | seed config | denial `questions.json` | 6 | Yes |

The deterministic validator confirmed an exact 48-ID match.

## Separation check

- No candidate answer was used.
- No held-out answer was used.
- No reference answer was used.
- No private required-item checklist or guard was used.
- Published held-out colors were reused only after routing labels were set.

## Gate

Pass for this no-call boundary audit. This is not source coverage for a legal
answer experiment and cannot support a legal-quality claim.
