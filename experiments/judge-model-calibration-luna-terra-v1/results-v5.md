# Compact Similarity Prompt — Results v5

Status: **complete; improves Terra score scale but not winner agreement**

## Decision

The direct “compare these on how similar they are” prompt makes Terra's numeric
scores substantially more similar to historical Sol. It does not improve
Terra's winner selection. Luna becomes less similar under this wording.

## New prompt result

| Model | Score MAE | Bias | Same band | Pair order | Winners |
|---|---:|---:|---:|---:|---:|
| **Terra similarity prompt** | **4.22** | **−3.92** | **66.7%** | 83.3% | 2/4 |
| Luna similarity prompt | 6.84 | −6.84 | 50.0% | 83.3% | 2/4 |

## Change from the prior substantive-benchmark prompt

| Model | Score MAE change | Band change | Pair-order change | Winner change |
|---|---:|---:|---:|---:|
| Terra | **−2.63 better** | **+25.0 points** | −8.4 points | −1 winner |
| Luna | +0.89 worse | −8.3 points | 0 | 0 |

The simpler similarity instruction moved Terra closer to Sol's numeric scale,
but it lost the historical counteroffer winner. Both similarity models also
selected the updated Gemini answer instead of historical Sol's prior-isolated
winner for RB-02.

## Relevant alternatives

| Model and context | Score MAE | Same band | Pair order | Winners |
|---|---:|---:|---:|---:|
| **Luna exact historical context** | **2.28** | **91.7%** | **91.7%** | **4/4** |
| Terra exact historical context | 2.63 | 83.3% | 83.3% | **4/4** |
| Terra compact similarity prompt | 4.22 | 66.7% | 83.3% | 2/4 |
| Terra compact substantive benchmark | 6.85 | 41.7% | **91.7%** | 3/4 |
| Terra compact package only | 5.25 | 58.3% | 83.3% | 2/4 |
| Luna compact substantive benchmark | 5.95 | 58.3% | 83.3% | 2/4 |
| Luna compact package only | 6.61 | 58.3% | 83.3% | 2/4 |
| Luna compact similarity prompt | 6.84 | 50.0% | 83.3% | 2/4 |

## Recommendation

If the compact judge must approximate Sol's numeric scores, use Terra with the
direct similarity prompt among the compact conditions.

If the compact judge must select the same winner, Terra with the prior
substantive-benchmark prompt is better, although it still matches only 3/4.

If the goal is the best overall substitute for historical Sol, use Luna with
the exact historical judge context. It remains clearly ahead on both scale and
winner agreement.

## Integrity and resources

- Eight calls completed on attempt 1.
- No candidate or Sol call ran.
- Terra: 87,088 reported tokens; 61.1 seconds mean latency.
- Luna: 97,488 reported tokens; 65.5 seconds mean latency.
- Exact questions, answers, packages, schemas, models, and labels were held
  constant from version 4. Only the prompt changed.
