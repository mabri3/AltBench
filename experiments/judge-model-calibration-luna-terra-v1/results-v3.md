# Luna and Terra Exact Historical-Judge-Context Comparison — Results v3

Status: **complete; Luna exact-context is the closest historical Sol substitute**

## Decision

Luna Medium is the closest match to historical Sol Medium when it receives the
exact same judge input and schema. Terra Medium is close behind. Both selected
all four historical Sol winners.

The matched historical context matters substantially. The compact evaluator
package did not reproduce historical Sol as closely for either model.

## Primary comparison

| Model and context | Score MAE | Bias | Same band | Pair order | Winners |
|---|---:|---:|---:|---:|---:|
| **Luna — exact historical context** | **2.28** | −1.59 | **91.7%** | **91.7%** | **4/4** |
| Terra — exact historical context | 2.63 | **−1.24** | 83.3% | 83.3% | **4/4** |
| Terra — compact evaluator package | 5.25 | −5.25 | 58.3% | 83.3% | 2/4 |
| Luna — compact evaluator package | 6.61 | −6.61 | 58.3% | 83.3% | 2/4 |

MAE means mean absolute error from the historical Sol score. Bias is the new
score minus historical Sol. Luna exact-context is the strongest overall match.
Terra exact-context has slightly less average downward bias.

## Score relationships

| Model and context | Pearson | Spearman |
|---|---:|---:|
| Luna — exact historical context | **0.959** | 0.630 |
| Terra — exact historical context | 0.936 | 0.636 |
| Luna — compact evaluator package | 0.945 | 0.615 |
| Terra — compact evaluator package | 0.908 | **0.853** |

The exact-context winner and pairwise results are more useful than the global
Spearman value here. Spearman ranks all 12 answers across different questions,
while the product decision normally compares answers within one question.

## Dimension similarity

Mean absolute difference from historical Sol, in points:

| Model and context | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|
| **Luna — exact historical context** | **2.75** | **2.58** | 3.75 | **3.25** | **2.83** |
| Terra — exact historical context | 3.00 | 2.83 | **3.33** | 3.33 | 3.50 |
| Terra — compact evaluator package | 6.42 | 4.83 | 7.25 | 6.25 | 5.67 |
| Luna — compact evaluator package | 7.83 | 5.00 | 8.08 | 9.08 | 3.42 |

Luna exact-context is closest on four dimensions. Terra is closest on practical
usefulness.

## Resources

| Model and context | Calls | Reported tokens | Mean latency |
|---|---:|---:|---:|
| Terra — compact package | 4 | 98,182 | 51.6 s |
| Luna — compact package | 4 | 96,178 | 63.3 s |
| Terra — exact historical | 4 | 123,599 | 90.1 s |
| Luna — exact historical | 4 | 119,798 | 94.8 s |

The exact historical calls cost more because they contain full authority and
six answers. The compact-package calls contain three answers. Resource numbers
therefore describe the tested workflows; they are not a model-only cost contrast.

## Recommendation

Use Luna Medium as the leading substitute for Sol Medium when you can give it
the exact historical judge package. On this sample, its winner decisions and
score bands are very close to Sol.

Terra Medium is also credible for winner selection. It matched all four winners
but had somewhat lower band and pair-order agreement.

Do not use the compact evaluator package if the goal is to reproduce the old
Sol score series. It changes the evaluation instrument and produces a stricter
score scale. It can still be tested for a different purpose, such as focused
error detection.

This is a four-question result. Before replacing Sol generally, repeat the exact
historical-context comparison on more distinct questions. The correct next
sample should preserve historical prompts and include weak, middle, and strong
answers.

## Integrity

- Eight new exact-context calls: 8/8 usable on attempt 1.
- New Sol calls: 0.
- Historical input and schema hashes: exact matches.
- Historical call context: six answers per question.
- Primary analyzed sample: 12 selected answers.
- Compact-package calls: eight version 2 calls reused without rerun.
- Sample-only results: excluded from the primary version 3 comparison.
