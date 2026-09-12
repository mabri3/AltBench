# Compact Package plus Model-Answer Benchmark — Results v4

Status: **complete; mixed improvement, exact historical context remains best**

## Decision

Adding the model answer as an explicit substantive benchmark helped some
ordering decisions, especially for Terra. It did not make compact-package
scores closely match historical Sol Medium.

Terra is the better model under this new prompt for winner selection: 3/4
winners and 91.7% pair order. Luna gives the closer numeric score scale: 5.95
mean absolute error versus Terra's 6.85.

Neither beats giving the model the exact historical judge context. Luna exact-
context remains the overall leader.

## New prompt result

| Model | Score MAE | Bias | Same band | Pair order | Winners |
|---|---:|---:|---:|---:|---:|
| Luna, compact + model benchmark | **5.95** | **−5.95** | **58.3%** | 83.3% | 2/4 |
| Terra, compact + model benchmark | 6.85 | −6.76 | 41.7% | **91.7%** | **3/4** |

## Effect of adding the model answer and benchmark instruction

| Model | Score MAE change | Pair-order change | Winner change | Band change |
|---|---:|---:|---:|---:|
| Luna | **−0.66 better** | 0 | 0 | 0 |
| Terra | +1.59 worse | **+8.4 points** | **+1 winner** | −16.6 points |

For Luna, the change modestly improved numeric similarity but did not change
the main decisions. For Terra, it improved relative ordering and winner
selection while making the raw score scale less similar.

## All primary conditions

| Model and context | Score MAE | Same band | Pair order | Winners |
|---|---:|---:|---:|---:|
| **Luna, exact historical context** | **2.28** | **91.7%** | **91.7%** | **4/4** |
| Terra, exact historical context | 2.63 | 83.3% | 83.3% | **4/4** |
| Luna, compact + model benchmark | 5.95 | 58.3% | 83.3% | 2/4 |
| Terra, compact + model benchmark | 6.85 | 41.7% | 91.7% | 3/4 |
| Terra, compact package only | 5.25 | 58.3% | 83.3% | 2/4 |
| Luna, compact package only | 6.61 | 58.3% | 83.3% | 2/4 |

## Dimension similarity

Mean absolute difference from historical Sol:

| Model | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|
| Luna, compact + benchmark | **6.92** | **4.42** | **5.75** | **8.92** | **4.17** |
| Terra, compact + benchmark | 7.50 | 5.25 | 8.17 | 9.00 | 7.42 |

Luna is closer on every dimension under the benchmark prompt, although its
winner agreement is weaker than Terra's.

## Resources

| Model | Calls | Tokens | Mean latency | Prompt characters |
|---|---:|---:|---:|---:|
| Luna | 4 | 97,053 | 60.9 s | 102,166 |
| Terra | 4 | 87,760 | 60.3 s | 102,166 |

All eight calls completed on attempt 1. No new Sol or candidate call ran.

## Recommendation

Keep the new prompt as a useful experimental option if the compact package is
used for relative ranking. Prefer Terra in that compact condition because it
matched more winners and pair orders.

Do not use this treatment to reproduce the historical Sol numeric score series.
For that purpose, Luna with the exact historical judge context remains clearly
better.

The next test, if compactness remains important, should isolate whether the
remaining difference comes from reduced authority, the three-answer versus
six-answer comparison set, or the compact package's stricter item boundaries.
Do not change all three factors together.
