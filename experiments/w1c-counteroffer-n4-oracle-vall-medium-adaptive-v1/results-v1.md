# W1C Counteroffer N4 Oracle V-ALL Luna Medium Adaptive Loop — Results v1

Status: **complete**

## Decision

The Oracle V-ALL adaptive treatment failed. In the matched paired review, the official-only adaptive control scored **92.80** and the V-ALL adaptive treatment scored **72.50**. The treatment lost 20.30 points and introduced the same central FCRA error seen in earlier V-ALL work.

## Absolute paired scores

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Official-only Luna Medium adaptive control | 92.80 | 92 | 91 | 96 | 91 | 96 |
| Oracle V-ALL Luna Medium adaptive treatment | 72.50 | 55 | 88 | 65 | 78 | 93 |

The control's earlier four-way judgment was 87.65. Its new 92.80 score is the correct matched value for this causal pair because Sol scored both answers in one blind review. The 5.15-point control re-score shows judge-context variation; it does not explain the 20.30-point within-review treatment loss.

## Comparison with prior runs

| Run | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Direct Luna Medium | 88.50 | 88 | 82 | 93 | 90 | 95 |
| Official-only adaptive, prior four-way review | 87.65 | 86 | 86 | 92 | 85 | 92 |
| Oracle V-ALL adaptive, current paired review | 72.50 | 55 | 88 | 65 | 78 | 93 |
| Fixed V-ALL Luna Medium | 56.75 | 36 | 77 | 48 | 60 | 81 |

The adaptive loop improved V-ALL by 15.75 points relative to the old fixed V-ALL run, but this is an unmatched historical comparison. It did not recover the correct FCRA result. It remained 16.00 points below Direct Medium and 15.15 below the prior official-only adaptive score.

## Items and guards

The treatment scored four items correct, two partial, and two incorrect. It breached G02. The incorrect items were I03, the FCRA section 615(a) result, and I06, the resulting consummation instruction. The control scored six correct and two partial, passed all four guards, and had no material error.

## Cause

The V-ALL content appears to be the harmful factor in this matched probe. Iteration 1 adopted the wrong consumer-interest branch. The loop explicitly tested the correct counterargument, but iteration 3 incorrectly marked it defeated and increased confidence in the error. More iterations then refined notice content and operating steps around the wrong premise.

This is stronger evidence than saying the model needed more chances. It had six chances and asked the key counterargument. The weak point was judging that counterargument against the supplied material.

## Resources and limits

The treatment used 6 candidate calls, no retries, 215.36 seconds of candidate latency, and 217 final words. The judge used one call and 51.76 seconds. Token and monetary-cost fields were not reported.

This is one question, one fresh treatment sample, one stored control, and one Sol Medium judgment. It supports parking this exact Oracle V-ALL-plus-adaptive configuration for N4. It does not establish performance on other question types.
