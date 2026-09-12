# Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison V2 — Results, Version 1

Status: **complete; Max leads, consistency gate failed**

## Decision

Luna Max is the observed legal-quality leader for these exact ten pairs. It
won every blinded paired comparison and raised mean aggregate quality from
81.88 to 89.59, a gain of 7.71 points.

Max is not a consistent leader under the frozen rule. After manual
reconciliation, its answers are 4 Green, 2 Yellow, and 4 Red. Denial N5 and
counteroffer N3 still breach critical guards. Counteroffer N4 still gives an
outcome-determinative wrong FCRA notice and release result. Do not treat this
run as proof that Oracle VALL with Max can answer every question type safely.

This result selects an observed quality leader only. It does not select an
application default or apply a quality-versus-resource tradeoff.

## Integrity

All 30 planned V2 calls completed on attempt one: 10 Luna Max verifiers, 10
Luna Max revisions, and 10 blind paired Sol Medium judgments. All candidate
outputs were non-empty. All judge outputs were schema-valid. No cell was
replaced or excluded. Max appeared as Candidate A in five judge calls and
Candidate B in five.

The run used `chatgpt / gpt-5.6-luna / max` for both candidate stages and
`chatgpt / gpt-5.6-sol / medium` for isolated evaluation. The same questions,
drafts, packets, candidate prompts, stored Medium finals, references, items,
guards, and judge rules were held constant. The freeze contains 195 hashed
artifacts.

V1 is preserved as a failed execution and is not pooled. V2 started all Max
calls fresh. Three usable Max finals exceeded the 500-word instruction: 505,
536, and 547 words. The frozen rule required scoring usable text without a
retry.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Observed quality leader | Higher mean aggregate | Max: 89.59; Medium: 81.88 | Max leads |
| Paired preference | Report every pair | Max 10; Medium 0; ties 0 | Max leads |
| No new guard breach | No passed → breached | 0; two breached → passed | Pass |
| Family and split consistency | Max not worse in any planned slice | Max higher in both families and all three splits | Pass |
| Every Max question Green | 10 of 10 | 4 of 10 after manual review | Fail |
| No material Max error | None | Four Red questions remain | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna Max Oracle VALL | 89.59 | 86.5 | 91.8 | 89.1 | 92.2 | 90.4 |
| Luna Medium Oracle VALL | 81.88 | 79.4 | 80.8 | 81.4 | 84.0 | 89.8 |

Max improves every dimension. The largest gain is material issue coverage,
at 11.0 points. Communication changes by only 0.6 points. This contradicts the
rival claim that Max changes style but not legal work.

Max leaves 10.41 aggregate points of headroom. It recovers 42.55% of Medium's
18.12-point headroom to 100.

## Consistency by matter and question type

| Slice | Medium | Max | Max minus Medium |
|---|---:|---:|---:|
| Denial family, n=5 | 83.95 | 92.12 | +8.17 |
| Counteroffer family, n=5 | 79.81 | 87.06 | +7.25 |
| Training variants, n=4 | 91.58 | 96.20 | +4.63 |
| Changed-result controls, n=2 | 77.00 | 90.38 | +13.38 |
| Held-out variants, n=4 | 74.63 | 82.59 | +7.96 |

Max leads in each planned slice. Absolute adequacy is still weakest on the
held-out set. Manual review changes two Max automated Red labels to Green; it
does not change any score or pair ranking.

| Question | Type | Medium | Max | Delta | Max accuracy | Manual Max class | Main Max problem |
|---|---|---:|---:|---:|---:|---|---|
| `W1CDENIAL-N1` | train | 92.90 | 97.30 | +4.40 | 97 | Green | Rechecks fixed score use. |
| `W1CDENIAL-N2` | train | 94.50 | 97.05 | +2.55 | 98 | Green | Minor record-field grouping. |
| `W1CDENIAL-N3` | changed result | 79.25 | 91.30 | +12.05 | 91 | Yellow | Checks the known source instead of the unknown DTI source. |
| `W1CDENIAL-N4` | holdout | 87.65 | 97.85 | +10.20 | 98 | Green | No material error after packet-boundary correction. |
| `W1CDENIAL-N5` | holdout | 65.45 | 77.10 | +11.65 | 68 | Red | Leaves approval and § 615(a) branches wrongly open. |
| `W1CCOUNTEROFFER-N1` | train | 90.05 | 97.10 | +7.05 | 97 | Green | Unnecessary future hypothetical only. |
| `W1CCOUNTEROFFER-N2` | train | 88.85 | 93.35 | +4.50 | 94 | Yellow | Exception and record detail incomplete. |
| `W1CCOUNTEROFFER-N3` | changed result | 74.75 | 89.45 | +14.70 | 89 | Red | Overstates the 25-month retention scope. |
| `W1CCOUNTEROFFER-N4` | holdout | 56.75 | 61.75 | +5.00 | 42 | Red | Invents FCRA adverse action and blocks consummation. |
| `W1CCOUNTEROFFER-N5` | holdout | 88.65 | 93.65 | +5.00 | 91 | Red | Reopens the fixed range-program fact. |

## Paired causal contrast

The mean paired Max-minus-Medium delta is +7.71 points. The sample standard
deviation is 4.115. All ten deltas are positive; none are zero or negative.
The fresh paired judge preferred Max in all ten cells.

Because each question has one sample at each effort, this is evidence for
these exact pairs. It is not a population confidence claim. The fresh paired
judge rescored both arms, so the stored Medium control mean of 81.88 differs
from the prior one-arm judge mean of 82.44.

## Required items and critical errors

The 85 paired required-item transitions were:

- 42 correct → correct
- 22 partial → correct
- 2 not addressed → correct
- 1 incorrect → partial
- 14 partial → partial
- 2 incorrect → incorrect
- 2 correct → partial

The 47 guard transitions were 43 passed → passed, 2 breached → passed, and 2
breached → breached. Max introduced no new guard breach. It repaired the
Medium guard failures in denial N3 and counteroffer N1. It did not repair the
guard failures in denial N5 and counteroffer N3.

Manual review corrected judge severity in denial N4, counteroffer N1, and
counteroffer N5. The corrected Max class profile is 4 Green, 2 Yellow, and 4
Red. The machine profile remains in `analysis-v1.json`; the corrections remain
separate in `analysis-reconciliation-v1.json`.

## Resource measurements

| Measure | Observed |
|---|---:|
| Stored Medium finals reused | 10 |
| Fresh Max candidate calls | 20 |
| Fresh paired judge calls | 10 |
| Summed Max candidate-call latency | 8,348,038 ms |
| Summed paired-judge latency | 800,538 ms |
| Mean Max final length | 496.1 words |
| Max final length range | 450-547 words |
| Finals above 500 words | 3 |
| Provider-reported tokens | unavailable |
| Provider-reported cost | unavailable |

The latency values are sums of per-call latency, not elapsed wall time. For
context, the original Medium candidate calls summed to 737,960 ms. Max's
candidate-call latency sum was 11.31 times larger, and its mean final was
15.45% longer. These resource facts do not discount the quality leader under
the frozen decision rule.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Cause status |
|---|---|---|---|---|---|---|
| Max verifier selects a wrong open branch | denial N5 | Fixed approval and exception facts were present | Ledger says approval does not resolve § 615(a) and requires classification | Final leaves Regulation B adverse action and § 615(a) open | Max improves score but remains Red, like Medium | Supported stage origin; more effort did not fix branch selection |
| Max verifier invents FCRA adverse action | counteroffer N4 | Exact requested terms and exception facts were present | Ledger calls the correct no-FCRA draft critically wrong | Final requires § 615(a) and a release hold | Both efforts are wrong; Max is only slightly higher | Supported verifier harm in this cell |
| Max verifier reopens a fixed fact | counteroffer N5 | Range-program assumption was explicit | Ledger says requested APR is unresolved | Final asks whether one APR was requested | Max is more complete but remains Red | Supported stage origin |
| Correct core rule, overbroad retention transfer | counteroffer N3 | Correct § 1002.12(b)(1) authority was present | Ledger identifies the 25-month categories | Final places broad audit evidence under 25 months | Max gains 14.70 but keeps the guard breach | Supported transfer and scope failure |
| Broad completeness repair | most cells | Same complete authority and teaching aids | Max ledgers identify more missing branches and fields | Max repairs 22 partial items and 2 missing items | Positive score in 10/10 pairs | Supported benefit of higher effort on completeness |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence | Status |
|---|---|---|---|
| Max improves mean quality | Positive paired mean and legal-dimension gains | +7.71 mean; all five dimensions improve; 10/10 paired wins | Supported for these pairs |
| Max is safe and Green on all types | No new material loss and 10 Green | 4 Green, 2 Yellow, 4 Red; two guard breaches remain | Falsified |
| More effort changes style but not law | Flat legal scores with longer text | Accuracy +7.1, coverage +11.0, support +8.2; communication +0.6 | Contradicted |
| More effort amplifies a wrong verifier branch | Wrong Max ledger leads to wrong final | Seen in denial N5, counteroffer N4, and counteroffer N5 | Supported in named cells |
| Max improves selection but final transfer remains weak | Correct ledger followed by wrong or overbroad final | Seen most clearly in counteroffer N3 | Supported in one major cell |
| Pair judge drives the result | Manual review rejects rankings or major deltas | Three severity corrections; no ranking or numeric direction changes | Limited support only |

The supported conclusion is narrow: Max improves completeness and average
quality, but the verifier can still create or preserve wrong legal branches.
The experiment does not show that higher effort alone makes this VALL flow
reliable.

## Where the method went wrong

The first V1 execution used five concurrent Max calls and a 600-second
timeout. Four verifier calls timed out, and the retry matcher did not recognize
the exact `timed out` text. Later calls were cancelled. V1 has no quality
result and is preserved separately.

V2 corrected only technical execution bounds. Its 30 calls completed without
retry. The remaining failure is legal reliability, not execution. The Max
verifier sometimes treated a correct draft as legally wrong and sent the final
revision into the wrong branch. In other cells it improved coverage but did
not control scope or fixed-fact discipline.

## Limits

- This covers five denial and five counteroffer neighbors. No account
  near-neighbor set exists.
- Each effort has one answer per question and one paired Sol judgment.
- Questions and reference packages are generated process artifacts, not
  lawyer-reviewed legal truth.
- The stored Medium answers and questions had prior experimental exposure.
- Manual review was by the main agent. No external Opus or lawyer audit ran.
- The effect applies to this exact model, prompts, packets, drafts, and VALL
  sequence. It does not generalize to all Luna Max or Oracle workflows.

## Next step

The smallest useful next contrast remains a matched stage ablation on the four
Red Max cells. Compare the current verifier-plus-revision path with a direct
source-grounded revision that receives the same draft and packet but no
verifier ledger.

The result would support verifier harm if the direct arm preserves the correct
approval result in denial N5, avoids invented FCRA adverse action in
counteroffer N4, keeps the fixed range fact in counteroffer N5, and narrows
retention correctly in counteroffer N3. It would weaken that explanation if
both arms make the same errors.

That test needs separate authorization. Do not tune prompts, add a router, or
promote Max as a reliable default from this run.
