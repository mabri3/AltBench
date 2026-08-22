# Wave 1C: Combined Regulation B and FCRA VALL readiness smoke — Results, Version 1

Status: **failed setup; no hypothesis result**

## Decision

Wave 1C produced no answer-quality result. The pre-call source and authored-aid
gate failed, so the protocol stopped before matter freeze, provider probes,
candidate calls, and judge calls. Do not advance to routing and do not use the
old v2 package or failed v4 package for answer calls.

## Integrity

Completed candidate calls: `0`. Completed judge calls: `0`. Usable outputs:
`0`. Retries: `0`. The candidate model, schemas, and schedule were not frozen
because the earlier source gate failed. Exact setup input hashes are in the
manifest. There was no deviation and no missing result was scored as zero.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Current authored-aid lint passes | Both current package validators report `valid=true` | v2: missing `coverage-plan.json`; v4: unresolved branch facts | Fail |
| Independent legal review passes | No automatic failure after applying current rules | v4 retains material omissions, false exclusion, missed cross-reference, and routing mismatch | Fail |
| Three scored maps are complete | Every item and guard maps to exact candidate-visible authority | No passing package exists from which to freeze three maps | Fail |
| Candidate/evaluator separation | No private controls or answer leakage | Passed in stored independent reviews | Pass |
| Start answer calls | All prior gates pass | Prior gates failed | Stop |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| None — failed setup | Not scored | Not scored | Not scored | Not scored | Not scored | Not scored |

No configuration was run.

## Consistency by matter and model

Not applicable. No matter or model cell ran.

## Paired causal contrasts

Not applicable. This was a single-condition readiness probe and stopped during
setup.

## Required items and critical errors

No answer items were scored. The setup defects are listed in
`source-coverage-v1.md`.

## Resource measurements

Model calls: `0`. Model tokens: `0`. Reported model cost: `0`. Answer length:
not applicable. Work was limited to repository audit, validator replay, and
the failed-setup record.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Missing current coverage plan | Planned three cells | v2 predates the question-first contract | Not reached | Not reached | None | The old review is sufficient despite the new contract | verified |
| Unresolved branches and omissions | v4 Q1 | Clean source pool contains the missing text | Independent review identifies missing score, collateral, and adverse-action branches | Not reached | None | Only the superseded size rule caused failure | verified |
| Guide/index mismatch | v4 Q1 | Needed authority was selected | Guide points to PK2 while index puts the stop issue in PK3 | Not reached | None | Missing source caused the routing defect | verified |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Current materials are ready for three VALL cells | Both validators and legal review pass | Candidate/evaluator separation passed | Structural and substantive gates failed | Falsified for current packages |
| v2 remains usable without revision | Current lint accepts v2 | Old structural and legal review passed | Current lint rejects missing question-first plan | Falsified under current contract |
| v4 failed only because of a superseded total-size rule | Removing size finding clears review | Individual packet sizes are not current failures | Multiple substantive automatic failures remain | Contradicted |

Separate verified observations, supported causes, plausible causes, contradicted
causes, and unknowns.

## Where the method went wrong

The accepted aid contract changed after v2. The v4 forward test then exposed
that the revised builder still allowed unresolved facts, missed limiting
cross-references, and produced a guide/index mismatch. Starting VALL from
either package would make any answer defect impossible to attribute cleanly.

## Limits

This result is only a setup result. It does not measure VALL, any candidate
model, Sol grading, answer quality, consistency, routing, or transfer. It does
not prove that a corrected package will fail.

## Next step

The smallest next step is a separately authorized, fresh Wave 1B question-first
forward test with ready public facts for the three issue families. It must pass
both current validators and independent source-grounded review. A pass supports
a new Wave 1C setup version; another substantive failure falsifies readiness
and identifies the next aid-method correction. Do not repair v4 in place, use
the retired emitter, bypass lint, make answer calls, or start routing.
