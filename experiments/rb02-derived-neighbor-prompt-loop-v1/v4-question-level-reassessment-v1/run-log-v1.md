# RB-02 Question-Level Reassessment — Run Log

## Stored evidence

Stored v3 iteration 25 used map hash `45e3cac983c566fe05db6b741e1e6806613050b0822475702ac39b9a5d436f1f`
and revision hash `b1f39ead55a5fb30bf46b8c27cb6579531d209f716bcd7427f80bb02e1b1bd0e`.
It is stored evidence, not a fresh reassessment run. All four question results
are Green.

## Fresh run 1

- Result: Green for all four questions.
- Calls: 8 Luna candidate calls and 4 Sol judge calls.
- Summed call latency: 569,763.832 ms.
- Tokens and cost: unavailable from provider records.
- Window state: continue; two valid runs existed.

## Fresh run 2

- Result: Green for all four questions.
- Calls: 8 Luna candidate calls and 4 Sol judge calls.
- Summed call latency: 526,463.587 ms.
- Tokens and cost: unavailable from provider records.
- Window state: pass; one stored and two fresh valid runs existed.

No further RB-02 call was started after the pass.

## Held-out run

- `RB02-N4`: Red, with a material incomplete-application classification and
  timing error.
- `RB02-N5`: Green, with no material error, omission, or guard breach.
- Calls: 4 Luna candidate calls and 2 Sol judge calls.
- Summed call latency: 275,533.303 ms.
- Tokens and cost: unavailable from provider records.
- The held-out result did not change the prompt or reopen adaptive training.
