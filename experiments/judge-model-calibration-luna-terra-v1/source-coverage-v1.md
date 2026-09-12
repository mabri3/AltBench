# Luna and Terra Medium judge calibration against Sol Medium — Source Coverage, Version 1

Status: **pass by exact reviewed-package reuse**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| All four matters | All 30 items and 14 guards | Exact proposition map preserved from reviewed v2 packages. | `calibration/w1c-evaluator-v2/evaluator-packages/*.md` | Each package names exact authority units and scoring boundaries. | Yes | Yes, private evaluator data only | Reuse without change. |

## Candidate packet leakage check

- [x] No candidate call occurs, so no answer sees evaluator data.
- [x] Exact stored answer hashes are checked before judging.
- [x] Private required items and guards appear only in judge inputs.
- [x] The reviewed v2 package hashes are checked before judging.

## Gate

Status: **pass**

The prior package review covered all 30 items and 14 guards. The external Opus
review and source-adjudicated dispositions are preserved under
`calibration/w1c-evaluator-v2/`. This experiment changes only judge identity
after the Sol Medium instrument passes. It does not change legal scope.
