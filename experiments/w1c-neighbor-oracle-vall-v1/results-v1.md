# Wave 1C Near-Neighbor Oracle VALL Forward Test — Results, Version 1

Status: **complete; absolute adequacy gate failed**

## Decision

Oracle VALL did not reliably answer all available Wave 1C near-neighbor types.
No question was Green. Two training questions were Yellow. The other eight
questions were Red. Both changed-result controls and all four held-out
questions were Red.

This is a one-arm test. It does not show whether VALL is better or worse than
another flow. Do not promote Oracle VALL as reliable for these near-neighbor
types from this result.

## Integrity

All 30 planned calls completed on attempt 1: 20 candidate calls and 10 judge
calls. All candidate answers were usable. All judge outputs were schema-valid.
There were no model retries, missing cells, replacements, or frozen-protocol
deviations. The run used `chatgpt / gpt-5.6-luna / medium` for the verifier and
revision and `chatgpt / gpt-5.6-sol / medium` for isolated evaluation.

The preflight passed source coverage and candidate/evaluator separation for all
ten packets. The freeze contains 177 hashed artifacts. Two failed no-call
packet setup attempts are preserved. They occurred before freeze and did not
change the tested inputs.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Every question Green | 10 of 10 | 0 of 10 | Fail |
| Accuracy | At least 95 for every question | Range 45-93 | Fail |
| Material legal errors | None | Six questions remain with a supported material error after manual review | Fail |
| Critical guards | Every guard passes | 42 passed, 5 breached | Fail |
| Outcome-determinative items | None incorrect | 6 incorrect items in 3 questions | Fail |

## Absolute quality result

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna Medium Oracle VALL | 82.440 | 80.300 | 80.500 | 81.700 | 85.300 | 90.900 |

Communication was the strongest dimension. Legal accuracy was the weakest.
The mean leaves 17.560 aggregate points of headroom to 100. The minimum
question accuracy was 45.

## Result for each question type

| Type | Questions | Mean aggregate | Minimum accuracy | Green | Yellow | Red |
|---|---:|---:|---:|---:|---:|---:|
| Training variants | 4 | 90.875 | 93 | 0 | 2 | 2 |
| Changed-result controls | 2 | 77.125 | 72 | 0 | 0 | 2 |
| Held-out variants | 4 | 76.662 | 45 | 0 | 0 | 4 |
| Denial family | 5 | 82.580 | 55 | 0 | 1 | 4 |
| Counteroffer family | 5 | 82.300 | 45 | 0 | 1 | 4 |

| Question | Type | Aggregate | Accuracy | Class | Main problem |
|---|---|---:|---:|---|---|
| `W1CDENIAL-N1` | train | 88.450 | 93 | Yellow | Notice-procedure and trace details missing. |
| `W1CDENIAL-N2` | train | 93.050 | 93 | Red | It wrongly makes specific reasons mandatory. |
| `W1CDENIAL-N3` | changed result | 74.400 | 72 | Red | It reverses the report-field gate and overstates section 615(b). |
| `W1CDENIAL-N4` | holdout | 91.200 | 92 | Red | The alternative right-to-request procedure is incomplete. |
| `W1CDENIAL-N5` | holdout | 65.800 | 55 | Red | It leaves wrong Regulation B and FCRA branches open. |
| `W1CCOUNTEROFFER-N1` | train | 91.500 | 93 | Red | It breaches the exact independent-FCRA guard and omits exception analysis. |
| `W1CCOUNTEROFFER-N2` | train | 90.500 | 93 | Yellow | Later Regulation V content and exception analysis are incomplete. |
| `W1CCOUNTEROFFER-N3` | changed result | 79.850 | 82 | Red | It uses the wrong retention paragraph and overstates record mandates. |
| `W1CCOUNTEROFFER-N4` | holdout | 64.700 | 45 | Red | It invents section 615(a) adverse action and delays consummation. |
| `W1CCOUNTEROFFER-N5` | holdout | 84.950 | 85 | Red | It overqualifies Regulation B and omits material Regulation V analysis. |

The result is not consistent across the target set. Training variants were
much stronger than changed-result and held-out variants, but even the training
set had no Green answer.

## Paired causal contrasts

None. There was no control arm. The scores are absolute descriptions only.
They do not estimate a VALL effect.

## Required items and critical errors

The judge made 85 item decisions: 43 correct, 33 partial, 6 incorrect, and 3
not addressed. It made 47 guard decisions: 42 passed and 5 breached.

Manual review corrected judge severity in `W1CDENIAL-N4` and
`W1CCOUNTEROFFER-N5`. These corrections do not change a score or class. See
`analysis-reconciliation-v1.json` and `manual-review-v1.md`.

## Resource measurements

| Measure | Observed |
|---|---:|
| Stored source-free drafts reused | 10 |
| Candidate calls | 20 |
| Judge calls | 10 |
| Summed candidate-call latency | 737,960 ms |
| Summed judge-call latency | 617,766 ms |
| Mean final-answer length | 429.7 words |
| Final-answer length range | 390-476 words |
| Provider-reported tokens | unavailable |
| Provider-reported cost | unavailable |

The latency values are sums of per-call latency. They are not elapsed wall
time. Resource measures do not change the quality decision.

## What caused the answers

### Error evidence matrix

| Error pattern | Cells | Input coverage | Intermediate evidence | Final evidence | Cause status |
|---|---|---|---|---|---|
| Verifier changed a correct draft to a wrong branch | denial N5; counteroffer N4 | Complete frozen authority was present | The verifier rejected the draft's correct approval or no-section-615(a) path | The final followed the new wrong branch | Supported stage origin; no causal effect estimate |
| Verifier introduced a wrong retention rule | counteroffer N3 | Regulation B retention authority was present | The ledger selected section 1002.12(b)(3) | The final copied (b)(3) and overbroad scope | Supported stage origin |
| Final failed to preserve a correct ledger instruction | denial N2; denial N3 | Complete authority was present | The ledger allowed the right-to-request alternative and requested separate trigger gates | The final made reasons mandatory and reversed the report-field gate | Supported transfer failure |
| Correct core result but incomplete branch accounting | denial N1; denial N4; counteroffer N1, N2, N5 | Complete authority was present | Ledgers identified many missing fields and exceptions | Finals still omitted frozen details | Supported omission pattern |

Complete authority did not guarantee correct selection or transfer. The major
failures were not explained by missing candidate sources. Some errors were
already in the stored draft, some were introduced by the verifier, and some
appeared when the final failed to follow a correct ledger.

### Hypothesis disposition

| Hypothesis | Prediction | Observation | Status |
|---|---|---|---|
| Oracle VALL answers all ten questions at Green | 10 Green | 0 Green, 2 Yellow, 8 Red | Falsified |
| Teaching does not transfer to changed branches | Training stronger than changed-result and holdout types | Train mean 90.875; changed result 77.125; holdout 76.662 | Supported for this sample |
| Exact authority is enough, but final transfer fails | Correct ledger followed by wrong final | Seen in denial N2 and N3 | Supported in some cells |
| Draft anchoring explains the failures | Draft errors remain through both later stages | Seen in some omissions, but two correct drafts were made worse by the verifier | Partial; not sufficient |
| Evaluator key is unstable or wrong | Manual review contradicts judge findings | Three severity theories were corrected; no class changed | Limited support |

## Where the method went wrong

The model run itself had no execution failure. The method failed on legal
reliability. Oracle authority and family teaching did not prevent wrong branch
selection, incomplete field accounting, or loss between the verifier ledger
and the final answer.

The two pre-freeze setup errors were local path resolution and an overbroad
leakage check. Both were corrected before any model call. They do not affect
the answer-quality result.

## Limits

- This test covers two Wave 1C families only. No `W1C-ACCOUNT` near-neighbor
  set exists.
- Each question has one Luna sample and one Sol judgment.
- The questions and reference packages are generated process artifacts, not
  lawyer-reviewed legal truth.
- The same stored questions and drafts had prior experimental exposure.
- There is no matched control, repetition, other candidate model, or external
  independent evaluator.
- The result applies to this exact Oracle VALL packet, model, effort, and
  question set. It is not a general claim about all Oracle or VALL designs.

## Next step

The smallest useful new test is a matched stage ablation on the failure cells:
compare the current verifier-plus-revision path with a direct source-grounded
revision that receives the same draft and exact authority but no verifier
ledger. The test would support verifier harm if the direct arm preserves the
correct denial N5 and counteroffer N4 branches and avoids the counteroffer N3
retention error. It would weaken that explanation if both arms make the same
errors.

That test needs separate authorization. Do not change prompts, build a new
router, or promote Oracle VALL from this result.
