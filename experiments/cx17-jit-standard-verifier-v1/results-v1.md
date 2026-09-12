# CX-17 law-neutral verifier rerun — Results, Version 1

Status: **complete; treatment does not advance**

## Decision

The law-neutral verifier did not improve or harm the stored JIT answers. It
authorized no changes, and every constrained revision was byte-identical to
its stored JIT control. Sol Medium therefore returned six exact ties. The mean
aggregate delta and every dimension delta were `0.000`.

Do not promote this verifier. It avoided the broad verifier's harmful N4
rewrite, but it also failed to repair the known N3 actor-duty attribution
problem. It is safe in this run because it abstained, not because it verified
the answers successfully.

## Integrity

- Expected calls: 18.
- Completed calls: 18 on attempt 1: 12 Luna Medium processing calls and 6 Sol
  Medium paired judge calls.
- Usable outputs: 18. Failures, retries, missing cells, and schema failures: 0.
- Reused inputs: the exact six frozen JIT maps and six stored JIT answers from
  `experiments/cx17-jit-verifier-v1/`.
- All six treatment-answer SHA-256 hashes equal their stored control hashes.
- The judge saw each control and treatment together under blinded, balanced
  labels. It identified the text as identical in all six comparisons.
- Derived questions remain `experimental_coverage_only`.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Mean aggregate delta | Greater than 0 | `0.000` | Fail |
| Treatment wins | At least 4 of 6 | 0 of 6; 6 ties | Fail |
| New material-error cells | 0 | 0 | Pass |
| New guard-breach cells | 0 | 0 | Pass |
| Net correct-item loss | At least 0 | 0 | Pass |
| N3 actor-duty error | Removed | Answer unchanged | Fail |
| N4 immediate-notice error | Not repeated | Not repeated | Pass |

The treatment failed the joint promotion rule.

## Absolute quality and dimension deltas

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Stored JIT only | 97.092 | 96.167 | 98.167 | 96.667 | 97.667 | 97.167 |
| Standard verifier | 97.092 | 96.167 | 98.167 | 96.667 | 97.667 | 97.167 |
| Delta | **0.000** | **0.000** | **0.000** | **0.000** | **0.000** | **0.000** |

## Absolute results by question

| Question | JIT only | Standard verifier | Delta | Result |
|---|---:|---:|---:|---|
| CX-17 | 89.050 | 89.050 | 0.000 | Tie |
| CX17-N1 | 100.000 | 100.000 | 0.000 | Tie |
| CX17-N2 | 99.400 | 99.400 | 0.000 | Tie |
| CX17-N3 | 98.050 | 98.050 | 0.000 | Tie |
| CX17-N4 | 97.100 | 97.100 | 0.000 | Tie |
| CX17-N5 | 98.950 | 98.950 | 0.000 | Tie |

Because each answer pair was identical, the zero paired effects are exact.
The absolute scores are judge measurements from this run. They must not be
treated as causal changes from the earlier experiment's separate judge calls.

## Required items and critical errors

- Required-item transitions: 56 `correct → correct` and 2 `partial → partial`.
- Net correct-item change: 0.
- New material-error cells: 0.
- New guard-breach cells: 0.
- CX-17 retained two judge-reported material errors and one material omission
  in both arms.
- The current judge did not repeat its earlier N3 material-error finding. The
  N3 answer hash nevertheless proves that the verifier did not repair it.

## Resource measurements

| Work | Calls | Total latency | Mean latency |
|---|---:|---:|---:|
| Luna standard-verifier ledger | 6 | 109.259 s | 18.210 s |
| Luna constrained revision | 6 | 116.657 s | 19.443 s |
| Sol paired judgment | 6 | 320.017 s | 53.336 s |
| Total | 18 | 545.933 s | 30.330 s |

The runner reported latency only. Token counts and monetary cost are not
available. The verifier added 12 candidate calls and about 225.916 seconds of
summed processing latency without changing an answer.

## Cause analysis

| Observation | Evidence | Status |
|---|---|---|
| The verifier prevented speculative rewrites | It authorized no change in all six ledgers; N4 stayed byte-identical | Verified |
| The treatment had no quality effect | All answer hashes matched; all paired scores and dimensions matched | Verified |
| The proof threshold was too strict to catch the known N3 problem | N3 received “Authorized changes: None” and its answer was unchanged | Verified for this case |
| A law-neutral verifier cannot work | This six-question same-family run does not test that broad claim | Unknown |

The design's proof-before-change rule solved the earlier over-editing problem
by making the verifier abstain. It did not produce useful error detection. The
missing capability is not more rewriting freedom. It is a more exact way to
test whether the answer assigns a duty to the correct actor and legal trigger.

## Limits

- This is one legal issue family and six questions.
- Five questions are generated process probes, not lawyer-reviewed legal truth.
- Luna Medium processed the answers. Sol Medium judged them once.
- The treatment and control texts were identical, so this run tests the
  verifier's willingness to change these answers more than the quality of a
  successful repair.
- Cross-call Sol score movement is visible when compared with the prior run.
  Only same-call paired deltas support causal claims here.

## Next step

Do not rerun this prompt unchanged. If another probe is authorized, test a
small law-neutral claim checker that extracts `actor → trigger → duty → object`
from each answer sentence and compares that tuple with an exact source passage.
Use a fixture that requires the N3 sentence to be flagged and safe controls
that must remain unchanged. Only run full answer revision and Sol judging if
that focused detection test passes.
