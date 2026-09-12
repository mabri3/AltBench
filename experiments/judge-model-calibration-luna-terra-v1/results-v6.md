# Sol Light Compact Similarity-Prompt Extension — Results v6

Status: **complete; Sol Light does not advance**

## Decision

Sol Light does not improve the compact direct-similarity experiment. Terra
Medium remains the best tested model for this prompt.

## Comparison

| Model | Score MAE | Bias | Same band | Pair order | Winners |
|---|---:|---:|---:|---:|---:|
| **Terra Medium** | **4.22** | **−3.92** | **66.7%** | **83.3%** | 2/4 |
| Luna Medium | 6.84 | −6.84 | 50.0% | **83.3%** | 2/4 |
| Sol Light | 6.94 | −6.94 | 50.0% | 75.0% | 2/4 |

Sol Light matched the historical winner for denial and FCRA. It changed the
counteroffer and RB-02 winners, the same two winner errors as Luna and Terra in
the direct-similarity condition. It also changed one additional pair order.

## Dimension similarity

Mean absolute difference from historical Sol Medium:

| Model | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|
| Terra Medium | **5.67** | **2.50** | **5.58** | **4.83** | **5.25** |
| Luna Medium | 7.67 | 5.00 | 9.75 | 8.92 | 4.50 |
| Sol Light | 8.17 | 4.33 | 9.50 | 7.83 | 5.92 |

Terra is closest on four dimensions. Luna is closest only on communication.

## Resources

- Four Sol Light calls completed on attempt 1.
- Reported tokens: 101,054.
- Mean latency: 68.0 seconds.
- No candidate or Sol Medium call ran.

Sol Light used more tokens and time than both Luna and Terra in this condition,
so it has no observed resource advantage in this run.

## Recommendation

Do not use Sol Light for this compact similarity-prompt configuration. Use
Terra Medium if that compact numeric-similarity method is needed.

Luna Medium with the exact historical judge context remains the strongest
overall tested substitute for historical Sol Medium.
