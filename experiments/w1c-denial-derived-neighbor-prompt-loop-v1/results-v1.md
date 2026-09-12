# W1C-DENIAL Derived-Neighbor Prompt Loop — Results, Version 1

Status: **failed setup; no hypothesis result**

## Decision

The experiment has no hypothesis result. Generation and all five Sol High
reference/control builds completed. The derived-draft freeze failed because
the frozen W1C prompt record does not contain the required `draft` prompt. No
candidate or judge call ran.

## Integrity

Generator: 1/1 complete. Reference builder: 5/5 complete. Candidate: 0. Judge:
0. Derived coverage passed. The exact `KeyError: 'draft'`, frozen prompt source,
and available but unused local alternative are in
`validation/setup-failure-v1.json`.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Complete source-bounded corpus | required | pass | pass |
| Complete frozen candidate inputs | required | missing draft prompt | fail |
| Candidate calls before full freeze | 0 | 0 | pass |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| None | missing | missing | missing | missing | missing | missing |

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

There is no model-quality evidence. The full-section IDs are coarse, and the
seed lacks a recorded Opus or lawyer package review. Generated materials remain
`experimental_coverage_only`.

## Next step

A new authorized version can freeze the repository-local historical draft
prompt before any calls and reuse only artifacts whose hashes and role
boundaries remain valid. Do not repair version 1 in place.
