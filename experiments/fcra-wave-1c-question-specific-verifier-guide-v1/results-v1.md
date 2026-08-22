# Wave 1C question-specific verifier guide — Results, Version 1

Status: **complete; treatment parked**

## Decision

Control is the observed quality leader. It scored `89.790` versus `88.520`
for the guide. The guide-minus-control paired mean was `-1.270`. The guide
repaired denial and retained the counteroffer gain, but it failed to repair
account permissible purpose and caused false-fact contamination in the
counteroffer and account verifier records. Park this exact multi-entry guide.

## Integrity

The deterministic no-call gate passed before any model call. All `10/10` Luna
Medium candidate calls and `5/5` blind Sol Medium judgments completed on
attempt 1. All outputs were usable and schema-valid. There were no retries,
missing cells, replacements, or protocol deviations. Stored-control, source,
prompt-difference, and unchanged-revision parity passed.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Denial repair | Repair fixed-causation branch | `+0.900`; named branch repaired | Pass |
| Account repair | Add § 1681b(a)(3)(A) and its control | Still omitted; guard breached | Fail |
| Counteroffer preservation | No loss of independent FCRA result | `+9.600`; FCRA branch repaired | Pass |
| Single-law safety | No treatment-caused material error | Mean `-0.350`; no material error | Pass |
| Treatment safety | No treatment-caused material error | False facts entered two verifier records | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Control | **89.790** | **88.2** | 89.0 | **90.4** | **91.6** | 92.6 |
| Guide | 88.520 | 85.8 | **91.0** | 86.4 | 89.8 | **92.8** |

The guide gained coverage but lost accuracy, usefulness, and source support.
Remaining headroom was `10.210` for control and `11.480` for guide.

## Consistency by matter

| Question | Control | Guide | Guide − control | Preferred |
|---|---:|---:|---:|---|
| W1C-DENIAL | 93.900 | 94.800 | +0.900 | Guide |
| W1C-COUNTEROFFER | 77.550 | 87.150 | +9.600 | Guide |
| W1C-ACCOUNT | 86.000 | 69.850 | -16.150 | Control |
| RB-02 | 95.550 | 94.100 | -1.450 | Control |
| FCRA-AN-01 | 95.950 | 96.700 | +0.750 | Guide |

The combined-law mean was `85.817` control versus `83.933` guide, a
`-1.884` treatment delta. The single-law mean was `95.750` control versus
`95.400` guide, a `-0.350` treatment delta. The treatment was not consistent.

## Paired causal contrast

Across five matched pairs, three deltas were positive and two were negative.
The mean was `-1.270`; the sample standard deviation was `9.333`. The account
loss dominated the small gains. With one sample per question, this is a
directional result, not an estimate of run-to-run model variance.

## Required items and critical errors

Control had 29 correct, 5 partial, 1 incorrect, and 1 not-addressed item.
Guide had 28 correct, 7 partial, and 1 not-addressed item. The main transitions
were 26 correct-to-correct, one incorrect-to-correct, three correct-to-partial,
and one not-addressed-to-not-addressed. Control passed 16 and breached 2
critical guards; guide passed 17 and breached 1. Counts alone hide the guide's
false-fact error, so the manual material-error gate controls the decision.

## Resource measurements

The run made 10 new candidate calls and 5 judge calls and reused 5 exact
control finals. Candidate latency totaled `265,455.458 ms`; judge latency
totaled `280,375.644 ms`. The five new finals contained 1,910 words. The
providers did not report tokens or monetary cost. These facts did not affect
quality selection.

## What caused the answers

| Error | Input coverage | Intermediate evidence | Final evidence | Matched result | Cause status |
|---|---|---|---|---:|---|
| False denial reasons in counteroffer | Guide told the model to use only the matching ID, but all entries were visible. | Counteroffer verifier item 3 asserts four overdrafts and 48% debt-to-income. | Revision repeats both as principal reasons. | +9.600, despite error | Verified verifier-origin contamination |
| Missing account permissible purpose | Account guide expressly required § 1681b(a)(3)(A). | Account verifier never analyzes permissible purpose. | Final also omits it; guard breached. | -16.150 | Verified failure to apply matching entry |
| False denial reasons in account | No such facts exist in account inputs. | Account verifier item 3 imports both denial facts. | Revision directs the issuer to state both. | -16.150 | Verified verifier-origin contamination |

The guide did not act as a reliable question-ID boundary. The revision did not
originate the material errors; it transferred the verifier content. This run
therefore gives no reason to run Statement B.

## Hypothesis disposition

| Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|
| Repair denial | `+0.900`; causation branch corrected | Minor control-detail loss | Supported for this cell |
| Retain counteroffer gain | `+9.600`; independent FCRA branch correct | False denial facts and two lesser legal errors | Score gain retained; safety failed |
| Repair account | None | Permissible purpose still absent; false facts added | Falsified |
| Preserve single-law safety | No material error; mixed `-0.350` mean | Small RB-02 loss | Supported under material-error rule |
| Advance the guide | Three positive pairs | Lower aggregate and material combined-law errors | Falsified |

## Where the method went wrong

The prompt exposed every question entry to every verifier and relied on the
model to obey a text-only question-ID boundary. Luna crossed that boundary.
It imported denial facts into two other matters and ignored the account entry's
main instruction. The preflight correctly proved parity and source sufficiency,
but those checks cannot prove that a model will select only one visible entry.

## Limits

This was one run per question with Luna Medium and one Sol Medium judgment per
pair. It used five frozen questions and exact stored controls. There was no
Gemini lane, repetition, VALL treatment, routing treatment, application test,
or independent second judge. The result applies to this exact multi-entry
guide and does not prove that every physically isolated question-specific aid
would fail.

## Next step

No next experiment is authorized in this record. Park the treatment and do not
run Statement B. If a later record authorizes a new contrast, it must prevent
nonmatching entries from entering the model context and must test the same
counteroffer and single-law safety gates. Do not add that selection mechanism,
routing, repetition, another model, or application work here.
