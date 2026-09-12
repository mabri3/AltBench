# Wave 1C Counteroffer N4 Direct Luna Medium versus Max Baseline — Results, Version 1

Status: **complete**

## Decision

Direct Luna Medium is the observed leader for this one question: 88.50 versus
66.45 for Max. No population consistency claim is possible.

## Integrity

Expected and completed: two candidate calls and one paired judge. Both answers
were non-empty and schema-valid. No retries, missing cells, or deviations.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Direct candidate calls | 2 | 2 | PASS |
| Paired Sol judge | 1 | 1 | PASS |
| VALL input excluded | yes | yes | PASS |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Direct Luna Medium | 88.50 | 88 | 82 | 93 | 90 | 95 |
| Direct Luna Max | 66.45 | 48 | 87 | 52 | 72 | 91 |

Medium avoids the central FCRA error. Max has broad coverage and clear prose,
but its FCRA classification creates an unnecessary notice and closing hold.

## Consistency by matter and model

Only W1CCOUNTEROFFER-N4 was tested. The judge preferred Medium.

## Paired causal contrasts

Direct Max minus Medium was -22.05. Compared descriptively with prior VALL
scores, direct Medium was +31.75 and direct Max +4.70. These are separate
judgments and one sample per arm.

## Required items and critical errors

Medium: 6 correct, 3 partial, 0 incorrect required items; one guard breach
(the required-item scoring treated the omitted independent branch as partial).
Max: 4 correct, 1 partial, 3 incorrect required items; 4 guards passed. Max's
material errors were the FCRA adverse-action classification, unnecessary
§ 615(a) notice, and closing delay.

## Resource measurements

Candidate calls: Medium 26.2s and 345 words; Max 275.6s and 343 words. Judge:
60.7s. Provider-reported token and cost fields were not present. Runtime does
not discount legal quality.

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

Limits: one matter, one answer per arm, one Sol Medium judge, one official
packet, and separate prior VALL judgments. Results do not transfer to other
questions or establish a model-wide ranking.

## Next step

[The smallest follow-up is a second direct sample on another counteroffer
near-neighbor. Support for a VALL-path cause would be repeated direct success
with VALL failures; falsification would be repeated direct Max FCRA errors.
Do not promote a model or path from this one question.
repeat or build.]
