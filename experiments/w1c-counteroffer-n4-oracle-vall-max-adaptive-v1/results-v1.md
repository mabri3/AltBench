# W1C Counteroffer N4 Oracle V-ALL Luna Max Adaptive Loop — Results v1

Status: **complete**

## Decision

Oracle V-ALL did not fix Luna Max. The official-only Max adaptive control scored **71.40** and Oracle V-ALL Max adaptive scored **65.00** in the same blind Sol Medium review. Both were wrong on FCRA. V-ALL made the error more definite and reduced the paired aggregate by 6.40 points.

## Absolute scores

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Official-only Max adaptive | 71.40 | 62 | 82 | 65 | 74 | 82 |
| Oracle V-ALL Max adaptive | 65.00 | 50 | 84 | 52 | 68 | 84 |

The new control score is close to its prior 72.20 score. Historical direct Max was 66.45 and fixed V-ALL Max was 61.75. These separate reviews are context only.

## What the trace shows

This is primarily an application failure.

1. The controlling statute was present.
2. Max selected § 1681a(k)(1)(B)(iv) in iteration 1.
3. Max generated the correct objection: exact requested terms may mean no adverse action.
4. Max rejected that objection in iteration 2.
5. It repeated the wrong result through iteration 6 and transferred it intact to the final.

The V-ALL packet includes a teaching example where a report causes a true counteroffer on worse terms. Max appears to apply that changed-terms example to this exact-grant question. The packet's exact-grant example resolves Regulation V only and says it does not decide other FCRA duties.

## Information diagnosis

The experiment contradicts the broad claim that Max simply needs more information. V-ALL added a large amount of authority and teaching content and made the result worse.

A narrower information problem remains plausible: the packet does not give Max a clear, explicit rule or contrast saying that a true report-caused counteroffer on changed terms differs from granting the exact terms the consumer selected. Higher effort then builds a deeper argument around the wrong analogy.

## Resources and limit

The treatment used 6 calls, no retries, 885.18 seconds of candidate latency, and 279 final words. The judge used one call and 64.81 seconds. This is one question and one fresh Max sample.
