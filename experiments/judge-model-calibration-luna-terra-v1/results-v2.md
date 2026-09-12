# Luna and Terra Historical-Sol Comparison — Results, Version 2

Status: **complete; Terra sample-only is the observed utility leader**

## Decision

Terra Medium with only the reviewed sample answer gave the closest overall
match to the historical Sol Medium judgments. On these 12 answers, it matched
all four historical winners and 91.7% of pairwise ordering. Its aggregate scores
differed by 3.92 points on average and were 3.36 points lower on average.

This is good evidence that Terra sample-only can provide similar **screening and
winner-selection utility** on this narrow corpus. It is not yet evidence that
Terra reproduces Sol's exact 0–100 scores: only 66.7% of answers stayed in the
same score band.

Luna was less similar. Luna package-only matched 3/4 winners. Luna sample-only
matched 2/4.

## Main comparison

| Condition | Score MAE | Bias | Pearson | Spearman | Same band | Pair order | Winners |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Terra sample-only** | **3.92** | **−3.36** | 0.918 | 0.713 | **66.7%** | **91.7%** | **4/4** |
| Terra package-only | 5.25 | −5.25 | 0.908 | **0.853** | 58.3% | 83.3% | 3/4 |
| Luna package-only | 6.61 | −6.61 | **0.945** | 0.615 | 58.3% | 83.3% | 3/4 |
| Luna sample-only | 4.66 | −4.52 | 0.926 | 0.748 | 66.7% | 75.0% | 2/4 |

MAE means mean absolute error. Bias is the average new score minus the
historical Sol score. Every condition scored more strictly than historical Sol.

Pearson correlation measures whether high and low numeric scores move together.
Spearman correlation measures whether answer order is similar. Luna package-
only had high Pearson correlation but changed more local ordering, which is why
correlation alone is not enough for judge utility.

## Winner agreement by question

| Condition | Denial | Counteroffer | RB-02 | FCRA | Total |
|---|---:|---:|---:|---:|---:|
| Terra sample-only | ✓ | ✓ | ✓ | ✓ | 4/4 |
| Terra package-only | ✓ | ✗ | ✓ | ✓ | 3/4 |
| Luna package-only | ✗ | ✓ | ✓ | ✓ | 3/4 |
| Luna sample-only | ✗ | ✗ | ✓ | ✓ | 2/4 |

## Dimension similarity

Mean absolute difference from historical Sol, in points:

| Condition | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|
| **Terra sample-only** | **4.92** | 4.17 | **4.75** | **5.08** | 5.25 |
| Terra package-only | 6.42 | 4.83 | 7.25 | 6.25 | 5.67 |
| Luna package-only | 7.83 | 5.00 | 8.08 | 9.08 | **3.42** |
| Luna sample-only | 6.00 | **4.08** | 5.83 | 5.67 | **3.42** |

Terra sample-only was closest on three of five dimensions. Luna sample-only was
slightly closer on coverage and clearly closer on communication.

## Material-error utility

| Condition | Historical findings recalled |
|---|---:|
| Luna package-only | 7/7 |
| Terra package-only | 7/7 |
| Terra sample-only | 6/7 |
| Luna sample-only | 5/7 |

The package improves known-error recall. Terra sample-only missed the denial
answer's incorrect four-reason cap. It still found the other six known findings.
It also raised additional cautions that were not exact historical material-
finding matches. See `manual-review-v2.md`.

## Resources

| Condition | Calls | Tokens | Mean latency | Prompt chars | Output chars |
|---|---:|---:|---:|---:|---:|
| **Terra sample-only** | 4 | 84,975 | **31.0 s** | 62,751 | **18,185** |
| Luna sample-only | 4 | **81,360** | 35.3 s | 62,751 | 20,072 |
| Terra package-only | 4 | 98,182 | 51.6 s | 92,669 | 39,336 |
| Luna package-only | 4 | 96,178 | 63.3 s | 92,669 | 46,105 |

The sample-only methods were materially faster and smaller. Terra sample-only
used 13.5% fewer reported tokens and was 39.9% faster than Terra package-only.
No monetary cost was reported.

## Recommendation

Use Terra Medium with the sample answer as the leading low-cost judge candidate
when the main need is to select the best answer or screen relative quality.

Do not yet treat its numeric scores as interchangeable with historical Sol
scores. Keep the model identity visible, and do not mix the raw 0–100 values in
one longitudinal series without labeling the judge.

Before making Terra the default judge, repeat this exact comparison on a larger
set of materially different questions. Include low, middle, and high answers
and known material-error cases. The present sample has only four questions, so
4/4 winner agreement has wide uncertainty.

## Integrity

- Exact historical answers: 12.
- Grouped judgments: 16/16 usable on attempt 1.
- Retries or replacements: 0.
- New Sol calls: 0.
- Protocol counting deviation: expected calls were incorrectly written as 8;
  the complete factorial required 16. No experimental factor expanded.
