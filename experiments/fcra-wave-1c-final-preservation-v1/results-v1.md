# Wave 1C verified integration and final prose preservation — Results, Version 1

Status: **complete**

## Decision

The improved flow is not a shared quality leader. It improved Gemini from 80.0
to 84.35 (+4.35) but reduced Luna from 93.8 to 92.45 (-1.35) in the matched
Sol judgments. It fixed Gemini's Regulation B timing assumption. It did not
fix Gemini's known Regulation V preservation failure. Keep it experimental.

## Integrity

All 20 expected candidate calls and both expected judge calls completed on
attempt 1. Both final answers were usable. Luna produced 10 schema-valid
records. Gemini produced usable text in 10 double-wrapped records; this was
logged rather than treated as no answer. There were no missing cells or
candidate-input deviations. The judge execution helper was written after
candidate freeze, but it only materialized the predeclared paired comparison;
each resolved prompt is preserved. Frozen inputs are in
`freeze-manifest-v1.json`.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| One run per model | One | One | Pass |
| One blind Sol score per model | One | One | Pass |
| Shared promotion | Delta ≥ 0 in both cells | Luna -1.35; Gemini +4.35 | Fail |
| Preserve known Reg V branches | Specific-terms and full content in final prose | Luna partial; Gemini missing | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna prior | 93.80 | 94 | 92 | 96 | 94 | 93 |
| Luna better flow | 92.45 | 95 | 92 | 91 | 89 | 94 |
| Gemini better flow | 84.35 | 86 | 72 | 92 | 87 | 91 |
| Gemini prior | 80.00 | 78 | 70 | 90 | 82 | 88 |

Luna's better flow increased accuracy and communication by one point each, but
lost five points each in usefulness and source support. Gemini improved in all
five dimensions. Its largest gain was accuracy (+8), followed by source
support (+5). Coverage increased by only two points because the final answer
still omitted tested Regulation V branches.

## Consistency by matter and model

There is no consistent leader across the two models. The result covers only
one question and one run per model.

## Paired causal contrasts

The mean aggregate delta is +1.50 across two cells. One cell improved and one
declined. This sample is too small for a stability claim. The matched trace is
more useful than the mean: Gemini's verified record contained the missing
Regulation V rules, but its prose conversion deleted them and final
verification failed to restore them.

## Required items and critical errors

Both answers reached the correct three-law core results. Gemini corrected one
prior Regulation B error. Luna's new answer changed required preservation item
6 from correct to partial. Gemini left required items 4 and 5 missing or
partial. See `manual-review-v1.md` for the full transition review.

## Resource measurements

Each model used 10 candidate calls. Luna candidate latency was 269.3 seconds;
Gemini candidate latency was 195.2 seconds. Judge latency was 61.6 seconds for
Luna and 81.3 seconds for Gemini. Gemini reported 437,804 total tokens across
candidate calls. Luna did not report tokens. Final answers were 475 words for
Luna and 456 for Gemini. Cost was not reported.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Specific-terms branch omitted | Gemini | Complete | Present in integration verification | Absent | Prior also absent | Prose compression | Verified treatment failure |
| Full Reg V content omitted | Gemini | Complete | Fully itemized in integration verification | Absent | Prior also absent | Prose compression | Verified treatment failure |
| Reg B timing assumption | Gemini | Complete | Marked unresolved | Final says verify | Prior assumed satisfied | None supported | Verified improvement |
| Control evidence weakened | Luna | Complete | Present in integrated record | Compressed | Prior retained it | 500-word conversion | Verified treatment loss |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Post-integration verification preserves cross-law branches | Verified records contain them | It found all tested branches | Gemini final loses them | Not sufficient |
| Post-prose verification restores omitted branches | Luna keeps most branches | Some Luna content remained | Gemini still omits two known branches | Contradicted for Gemini |
| Structured fields preserve user-facing content | Outputs remain normal prose | Fields helped find omissions | Material fields vanished in conversion | Diagnostic only |

## Where the method went wrong

The final verifier received the complete corrected record, yet Gemini returned
almost the same incomplete prose. The instruction to preserve every material
field was not an enforceable gate. Luna's 500-word limit also forced a trade
between legal content and operational evidence. The Sol guard output contains
one internal inconsistency for Gemini, described in manual review.

## Limits

This is one counteroffer matter, one run per model, and one Sol judgment per
pair. The sources were closed and question-specific. Results do not establish
stability or transfer to denial and account-review questions. The paired judge
scores are valid for within-cell direction, not cross-run absolute ranking.

## Next step

Test a configuration-only final gate that must explicitly account for every
required internal field before it can return prose, without reducing the
record to a raw field dump. Support requires Gemini to retain § 1022.74(a)(1)
and all § 1022.73(a)(1)(i)-(ix) content. Another complete verified record
followed by incomplete prose falsifies the approach. Do not add more path
analysis calls; the missing rules were already present before prose conversion.
