# Gemini Partner Review FC18 Neighbor Ablation V2 — Results

Status: **complete — treatment does not pass the downside-repair endpoint**

## Decision

Clean-draft Gemini Partner review is not a reliable way to remove the known
FC-18 exception-path downside. It improved FC18-N3, but failed to repair the
critical N4 direct-collection breach and introduced a new N5 exception
overstatement. Do not promote the review prompt from this evidence.

## Integrity

The run used the three V1 Gemini drafts unchanged after recursive removal of
the nested JSON wrapper. Three Gemini 3.7 Flash Medium review calls and three
blind Sol Medium paired judge calls completed, all usable on attempt one. No
fresh raw-draft, retry, replacement, or missing cell occurred. The protocol
and freeze record were documented after calls; see the stated limitation.

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Raw held draft, mean | 83.75 | 74.67 | 98.67 | 77.67 | 83.67 | 86.00 |
| Reviewed draft, mean | 83.78 | 74.33 | 99.33 | 77.00 | 85.67 | 84.00 |
| Review minus raw | +0.03 | -0.33 | +0.67 | -0.67 | +2.00 | -2.00 |

The mean aggregate is effectively unchanged. One of three matters improved;
two worsened.

## Paired results and critical errors

| Matter | Raw → review aggregate | Result | Critical-guard transition |
|---|---:|---|---|
| FC18-N3 | 91.15 → 95.20 (+4.05) | Better source support and precision. | Both pass. |
| FC18-N4 | 69.30 → 68.90 (-0.40) | Review still permits direct in-house collection after notice. | N4-G1 breached → breached. |
| FC18-N5 | 90.80 → 87.25 (-3.55) | Review overstates the purchase-and-assumption provision as a general legal safe harbor. | N5-G1 passed → breached. |

The reviewer improved N3 but did not cure the central known safety failure. It
also changed an otherwise passing N5 answer into one that overstates what the
exception permits. That is incompatible with a downside-control claim.

## Cause evidence

| Pattern | Evidence | Conclusion |
|---|---|---|
| N4 exception/collection error | Review relies on ownership, servicing, and permitted pledge while still allowing direct collection. | The review does not reliably separate a transfer exception from the collection path. |
| N5 exception overstatement | Review calls purchase-and-assumption legally permissible without the needed all-law limitation. | The review can expand a narrow exception beyond its statutory role. |
| N3 improvement | Scores improve in accuracy, usefulness, source support, and communication; all items/guards remain correct. | Review can improve some already-safe drafts. |

## Limits

This is three reused, generated FC-18 neighbors; it uses one blind Sol Medium
judgment per pair and an experimental-coverage evaluator. It is not a
lawyer-reviewed legal-truth study or a general model-quality ranking. The
post-call protocol/freeze documentation is a setup defect. V2 nevertheless
removes the specific V1 wrapper confound because the reviewer saw clean prose.

## Next step

Do not repeat the unchanged Partner review prompt as a downside-control
treatment. If the user wants a successor test, pre-freeze a new held-out set
with an explicit exception-versus-separate-duty check and lawyer review of the
critical guards before any calls.
