# RB-02 Question-Level Reassessment — Protocol

## Frozen gate

- Green: legal accuracy at least 95, no material legal error, no critical
  guard breach, and no incorrect outcome-determinative required item.
- Yellow: legal accuracy 90 through 94 with the same safety conditions.
- Red: legal accuracy below 90 or any listed safety failure.
- One exact prompt and frozen identity passes after three valid runs when each
  scheduled question is Green at least once, all other results are Green or
  Yellow, and no result is Red.
- Reuse no more than two comparable stored runs. Each three-run window must
  include at least one fresh reassessment run.
- Stop a candidate immediately on a fresh Red result.
- Maximum: 100 completed fresh iterations.
- After adaptive stability, run frozen held-outs `RB02-N4` and `RB02-N5` once.
  Report their colors. Do not adapt the prompt from held-out results.

## Frozen identities

- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Adaptive questions: `RB-02`, `RB02-N1`, `RB02-N2`, `RB02-N3`.
- Exact non-prompt identity digest:
  `034cbfac3e119145937017a7e46a5c2eb8635bfceb8848acc14205c58da7fb25`.
- Candidate map hash:
  `45e3cac983c566fe05db6b741e1e6806613050b0822475702ac39b9a5d436f1f`.
- Candidate revision hash:
  `b1f39ead55a5fb30bf46b8c27cb6579531d209f716bcd7427f80bb02e1b1bd0e`.

The stored iteration 25 result is stored evidence only. At least one new run
inside this folder is required.
