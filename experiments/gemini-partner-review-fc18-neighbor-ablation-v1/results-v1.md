# Gemini Partner Review FC18 Neighbor Ablation V1 — Results, Version 1

Status: **diagnostic only; wrapper-affected**

## Result

The Partner review did not cut off the central FC-18 exception/collection
failure. On FC18-N4, both the raw and reviewed answer wrongly allowed direct
post-notice collection after a permitted portfolio pledge. Both breached the
critical guard. The review did not repair the error.

Across the three pre-frozen FC-18 neighbor cases, the blinded Sol Medium judge
scored the reviewed answer lower in every aggregate comparison. Mean aggregate
change was `-1.983`; legal accuracy changed `-1.333`; coverage `-0.667`;
usefulness `-3.000`; source support `-2.333`; and communication `-4.667`.

FC18-N5 was the only case with an accuracy gain (+2), but it lost coverage,
usefulness, and communication and still scored 0.650 lower in aggregate.

## Integrity limit

Gemini returned a nested JSON answer wrapper inside its schema-valid answer
field. The runner preserved that usable content, but the review treatment saw
the wrapper instead of a clean draft. Therefore this is a diagnostic result,
not a valid clean causal comparison. A new version must unwrap the usable draft
before the review call and rerun the review and blinded judgment without
changing the raw legal content.

## Scope

The three questions are pre-frozen generated FC-18 neighbors, new to Gemini
but previously used in a Luna process probe. Their evaluator records are
`experimental_coverage_only`, not lawyer-reviewed legal truth.

## Decision

[Lead with the observed quality leader, whether it is also consistent across
the target population, failed setup, or blocked. Keep application-default and
resource decisions separate.]

## Integrity

[Report expected/completed calls, usable outputs, failures, retries, hashes,
model identities, schema status, missing cells, and deviations.]

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| | | | |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| | | | | | | |

[Identify where each configuration exceeds or falters.]

## Consistency by matter and model

[Show whether the observed leader remains strongest across the stated target
population. Do not hide model- or matter-specific harm in the aggregate.]

## Paired causal contrasts

[Use matched deltas to explain what each changed factor did. Report sample size,
effect size, uncertainty, positive/negative cells, remaining score headroom,
and fraction of headroom recovered when useful.]

## Required items and critical errors

[Show counts and transitions. Review all treatment-caused losses.]

## Resource measurements

[Report calls, tokens, latency, monetary cost, artifact-development effort,
length, and review burden separately from legal quality. Do not use them to
discount the quality leader unless the protocol defined a valid tradeoff rule.]

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| | | | | |

Separate verified observations, supported causes, plausible causes, contradicted
causes, and unknowns.

## Where the method went wrong

[Record setup, execution, measurement, and interpretation failures. Do not hide
failed calls or invalid assumptions.]

## Limits

[State matter, model, judge, source, repetition, ceiling, and transfer limits.]

## Next step

[State the smallest new contrast that distinguishes the largest unresolved
cause. State supporting and falsifying observations. Also state what not to
repeat or build.]
