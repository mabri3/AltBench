# Wave 1C clean interaction-resolution-only replication — Manual Review, Version 1

Status: **complete**

## Review coverage

The review covered all 12 final answers, all six matched pairs, both normalized
Sol judgments, the shared Regulation B and FCRA records, and the control and
treatment integration records where an answer changed. It also checked the
exact supplied authority for combined disclosures, FCRA timing, the fifth
enquiries factor, reason/factor separation, and § 1002.12 retention.

## Bottom line

The legal direction is real on this question. The narrow instruction fixes a
repeated Luna integration failure. It is unnecessary and mildly harmful for
Gemini. The model gap is not missing law: both models received the same full
operative authority and the same shared verified path records in each pair.

## Material answer findings

| Cell | Control | Interaction-resolution arm | Treatment effect |
|---|---|---|---|
| Luna R1 | Incorrectly left combined-document permission unresolved. | Correctly allowed one complete and clear document. The legal answer was strong, but malformed inner JSON left the wrapper visible. | Material legal repair; mechanical wrapper regression in this sample. |
| Luna R2 | Near-perfect answer; already resolved the combined document. | Also near-perfect, but one point lower in every dimension. | No legal need; small compression cost. |
| Luna R3 | Incorrectly left combination unresolved and made the fixed fifth enquiries factor conditional. | Correctly resolved both points. | Material coverage and accuracy repair. |
| Gemini R1 | Correct core answer, but said July 31 satisfies both timing frameworks and had thinner delivery gating. | Same unsupported FCRA-timing implication and still thinner delivery controls. | No target repair; 0.95-point loss. |
| Gemini R2 | Correct items, with a softer unsupported implication that the combined notice should go by July 31. | Directly grouped § 1681m(a) with the 30-day rule, invoked unsupplied “FCRA governance rules” and E-SIGN, and lost part of the controls item. | Material source and item regression; 2.05-point loss. |
| Gemini R3 | Best calibrated Gemini answer; expressly said the supplied FCRA text has no independent numeric deadline. | At integration, changed that boundary to “delivering ... by July 31 satisfies timing requirements,” and later added unsupplied FCRA audit and E-SIGN content. | Clean treatment-caused source overclosure; 2.00-point loss. |

## Item transitions

Across 42 paired required-item comparisons:

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 37 | Most notice, reason, score, retention, and control items. |
| incorrect → correct | 2 | Luna R1 and R3 combined-document item. |
| partial → correct | 1 | Luna R3 fifth enquiries factor. |
| partial → partial | 1 | Gemini R1 product controls. |
| correct → partial | 1 | Gemini R2 product controls. |

All 24 paired guard comparisons were pass → pass. No answer substituted score
factors for Regulation B reasons, attributed the decision to Experian, omitted
the fifth enquiries factor entirely, or used July 10 as the Regulation B start
date.

## Dimension direction

| Model | Accuracy | Coverage | Usefulness | Source support | Communication | Aggregate |
|---|---:|---:|---:|---:|---:|---:|
| Luna treatment minus control | +6.000 | +8.000 | +2.000 | +5.000 | 0.000 | +4.950 |
| Gemini treatment minus control | -2.000 | -0.667 | -2.000 | -3.333 | 0.000 | -1.667 |

## Intermediate-trace cause review

### Luna

The shared single-law records contained the necessary rules. In R1 and R3,
the control integration still converted the supported combined-document point
into an unresolved issue. The treatment instruction closed that exact handoff.
The corrected result survived prose and final accounting. In R2, control had
already closed the handoff, so the instruction added no legal value.

This supports an integration-resolution cause for Luna. It contradicts the
idea that all of the earlier Luna improvement came from the broader scaffold
rewrite. Luna's control range of 10.7 points also confirms substantial sampling
variation. The treatment reduced the range to 0.85 points by removing the
recurring branch failure.

### Gemini

Gemini controls already resolved the combined-document issue in all three
replicates. The added instruction therefore repaired no target item. In R3,
the shared FCRA record preserved the source boundary and the control final said
the supplied FCRA provisions had no independent numeric deadline. The treatment
integration first changed this to the unsupported conclusion that July 31
satisfies FCRA timing. The same overclosure survived final accounting. R2 made
the error more explicit by presenting § 1681m(a) as part of the 30-day basis.

The evidence supports this limited mechanism: Gemini generalized the forced
“close and delete unresolved items” direction beyond document combination. It
closed a neighboring timing boundary that the packet did not resolve. R1 shows
that Gemini can make the timing overclaim without treatment, so the instruction
is an aggravating factor, not the only cause.

## Evaluator review

Sol's rankings and main item calls are supported by the record. One labeling
inconsistency remains: it treated the unsupported FCRA timing statement as a
material legal error in Gemini R2 treatment, but only as accuracy and source-
support deductions in similar Gemini R1 and R3 statements. This does not change
the paired direction. Gemini treatment loses all three pairs even under Sol's
own profiles, and the manual trace confirms the R3 source-boundary regression.

Sol correctly penalized the visible JSON wrapper in Luna R1 treatment's
communication score while preserving its strong legal score.

## Mechanical findings

- All 78 candidate calls and both judge calls completed on attempt 1.
- Eleven of 12 finals were extracted as ordinary prose. Luna R1 treatment had
  malformed inner JSON, so the non-empty raw text was preserved under the
  protocol.
- Gemini R2 control produced 738 words and exceeded the 700-word limit.
- The field gate passed the same number of answers in each arm within each
  model: 1/3 for each Luna arm and 2/3 for each Gemini arm. The gate does not
  explain the legal-score direction.

## Manual gate

- Luna: directional pass on `W1C-DENIAL`. It meets the positive-mean and two-
  of-three rule and causes no item loss, guard breach, or material legal error.
- Gemini: fail. All three deltas are negative, one item falls from correct to
  partial, and treatment creates or worsens unsupported FCRA-timing content.
- Shared default: fail. No model-agnostic leader exists, and one question does
  not authorize model-specific promotion.
