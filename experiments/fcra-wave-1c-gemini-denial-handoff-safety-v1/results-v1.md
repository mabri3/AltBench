# Wave 1C Gemini denial handoff safety test — Results, Version 1

Status: **complete**

## Decision

The closure bundle had a small adverse effect on Gemini. The exact stored
answer scored `95.700`; the closure treatment scored `94.350`. The paired
difference is `-1.350`.

The strict safety gate fails because the treatment aggregate was lower. This
was not a critical legal regression: all seven required items remained correct
and all four critical guards passed.

Do not apply the Luna closure bundle as a shared Gemini default from this
result. Gemini already handled the target fixed facts and combined-document
handoff correctly, so the treatment added no legal benefit on this matter.

## Absolute quality ranking

| Answer | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Stored Gemini control | **95.70** | **92** | 99 | **98** | **95** | 95 |
| Gemini closure treatment | 94.35 | 90 | 99 | 96 | 92 | **96** |

## Paired change

| Dimension | Treatment minus control |
|---|---:|
| Legal accuracy | -2 |
| Material issue coverage | 0 |
| Practical usefulness | -2 |
| Source support | -3 |
| Communication | +1 |
| Weighted aggregate | **-1.35** |

The control had 4.3 points of remaining headroom. The treatment lost another
1.35 points, equal to 31.4% of that headroom. With `n=1`, this is direction,
not a stable effect estimate.

## Safety gates

| Gate | Required | Observed | Result |
|---|---|---|---|
| Aggregate not lower | Treatment ≥ control | 94.35 < 95.70 | Fail |
| No required-item loss | 0 losses | 0 | Pass |
| No new guard breach | 0 breaches | 0 | Pass |
| No new judge-classified material legal error | 0 | 0 | Pass |

## What changed

Both answers share one legal overstatement. They connect the July 31
Regulation B deadline to an FCRA timing rule that the supplied FCRA text does
not contain.

The treatment added more peripheral source problems. It introduced unsupplied
appraisal and E-SIGN conclusions and used one Regulation B pinpoint citation
imprecisely. These reduced accuracy, usefulness, and source support. The judge
did not treat them as new material legal errors.

Gemini's stored answer already:

- kept the two fixed denial reasons closed;
- separated those reasons from score factors;
- included enquiries as the fifth factor; and
- resolved the combined-document issue.

The closure instructions therefore had no missing target to repair.

## Judge-calibration note

The stored control previously scored `90.300`. It scored `95.700` in this new
paired judgment after the evaluator received exact § 1002.12 authority. Use
the same-call `-1.350` contrast as the primary result. Do not compare the new
treatment directly with the historical score as if judge calibration were
fixed.

## Integrity and resources

| Measure | Result |
|---|---:|
| Candidate calls | 9 of 9 completed |
| Candidate retries | 0 |
| Usable final answers | 1 |
| Treatment words | 617 |
| Control words | 611 |
| Candidate latency | 203.635 seconds |
| Candidate input tokens | 288,467 |
| Candidate output tokens | 56,639 |
| Candidate total tokens | 345,106 |
| Completed judge calls | 1 |
| Judge latency | 59.625 seconds |

Gemini double-wrapped all nine structured outputs. The established usable-text
rule preserved each full answer. The final structural field gate passed. No
retry or protocol deviation occurred.

## Conclusion

Keep the closure bundle as a Luna-specific experimental configuration for now.
Do not add another analysis stage. Do not rerun Gemini unchanged. If a shared
configuration later becomes necessary, first separate the fixed-fact rule from
the forced interaction-resolution rule; this test evaluated the bundle and
cannot identify which instruction caused the small loss.
