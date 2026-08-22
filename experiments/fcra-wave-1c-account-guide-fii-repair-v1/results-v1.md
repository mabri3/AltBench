# Wave 1C account guide F(ii) repair — Results, Version 1

Status: **complete; repaired guide leads this one-account probe**

## Decision

The corrected guide produced the best answer in the blind same-call account
comparison. It scored `94.500`, versus `92.600` for the clean control and
`92.100` for the old defective guide. The repaired-minus-old contrast was
`+2.400`; repaired-minus-control was `+1.900`.

The repaired answer removed the categorical § 1681b(a)(3)(F)(ii) error,
preserved the written combined-notice treatment, passed all four guards, and
had no material legal error. This is a positive one-matter mechanism result.
It does not authorize a full rerun or application change.

## Integrity

The fail-closed gate passed exact packet, prompt, stored-comparator, bounded-
guide-change, question-isolation, model, schema, fresh-client, and three-call
checks. Two preliminary gate attempts stopped before model calls because of a
metadata-comparison bug and then an unintended line-wrap difference. Both
were corrected before the successful freeze check.

Both Luna calls and the one Sol call completed on attempt 1. There were no
retries, empty outputs, malformed outputs, foreign contexts, replacements, or
protocol deviations.

## Absolute quality

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Repaired guide | **94.5** | **94** | **95** | 94 | 95 | **95** |
| Clean control | 92.6 | 90 | 94 | **95** | 92 | 93 |
| Old guide | 92.1 | 91 | 94 | 88 | **96** | 93 |

The repaired answer is the observed quality leader for this one account
sample. It recovered `2.4` of the old answer's `7.9` points of headroom, or
about `30%`, under this judge call.

## Items, guards, and errors

| Configuration | Correct | Partial | Incorrect/not addressed | Guard breaches | Material legal errors |
|---|---:|---:|---:|---:|---:|
| Repaired guide | 4 | 2 | 0 | 0 | 0 |
| Clean control | 3 | 3 | 0 | 0 | 1 |
| Old guide | 5 | 1 | 0 | 0 | 1 |

The repaired answer's two partial items were the omitted express toll-free
qualifier for a nationwide CRA and the lack of a specific report-access
enforcement control. The old guide remained materially wrong on (F)(ii). The
control remained materially weak on treating the Regulation B notice as
“written or electronic.”

## Cause analysis

| Finding | Input | Verifier | Final | Status |
|---|---|---|---|---|
| (F)(ii) branch | Only the old categorical exclusion changed. | Repaired verifier analyzed (A), (F)(ii), and the express cross-reference. | Final preserved both branches. | Supported guide repair. |
| Written combined notice | Old suffix was byte-identical. | Verifier required Regulation B writing. | Final preserved writing. | Verified preservation. |
| Immediate action | Same draft and packet. | Verifier flagged missing prompt action. | Final said send promptly and hold similar reductions. | Observed gain; one sample cannot separate prompt effect from generation variation. |
| Toll-free qualifier | Packet contained the rule. | Verifier included the reporting-agency telephone field but did not call out the qualifier. | Final omitted the qualifier. | Selection/transfer omission in this sample. |

The same stored comparators received different absolute scores in the earlier
two-answer judgment. The control moved from `94.300` to `92.600`; the old guide
moved from `93.200` to `92.100`. Use only the within-call contrasts above.

## Resources

| Measure | Result |
|---|---:|
| Luna calls | 2 |
| Sol calls | 1 |
| Candidate latency | 67,306.034 ms |
| Judge latency | 79,011.382 ms |
| Repaired final length | 383 words |
| Reported tokens/cost | Not reported |

## Limits and next test

This is one Luna Medium sample on one previously tested account question and
one Sol Medium judgment. It measures neither repetition stability nor transfer
to a distinct matter. It also does not retest counteroffer or single-law
safety. No next run is authorized. If later authorized, the smallest useful
test is a distinct account-review matter that separates the (A) and (F)(ii)
facts while keeping this corrected guide and physical question isolation.
