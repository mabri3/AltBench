# Focused Specialists DeepSeek Max Extension, Version 1

Status: automated run complete; manual review pending

## Completion

- Specialist records: `16/48`.
- Final-answer records: `20/60`.
- Paired Sol judgments: `24/72`.
- Candidate statuses: `{"final:answered": 20, "specialist:answered": 16}`.
- Judge statuses: `{"complete": 24}`.
- Validation errors: `0`.
- Memo word-limit violations: `1`.
- Final word-limit violations: `2`.
- Degenerate final outputs: `0`.

Every delta is numerator minus denominator from the same fresh blinded pair.

### Combined paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 1.475 | 2.750 | 2.000 | 1.000 | 1.500 | -2.750 |
| S2-S1 | -3.600 | -6.000 | -1.000 | -6.250 | -3.000 | 1.500 |
| P-S1 | 0.225 | 2.250 | -0.250 | -1.500 | -0.250 | -0.500 |
| C-S1 | -0.988 | -3.000 | -1.000 | -1.000 | 0.750 | 2.500 |
| S2-S0 | -0.687 | -0.500 | -1.000 | -3.500 | 2.750 | 0.000 |
| P-C | 0.912 | 2.250 | 1.750 | 0.000 | -1.000 | -0.500 |

### Deepseek paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 1.475 | 2.750 | 2.000 | 1.000 | 1.500 | -2.750 |
| S2-S1 | -3.600 | -6.000 | -1.000 | -6.250 | -3.000 | 1.500 |
| P-S1 | 0.225 | 2.250 | -0.250 | -1.500 | -0.250 | -0.500 |
| C-S1 | -0.988 | -3.000 | -1.000 | -1.000 | 0.750 | 2.500 |
| S2-S0 | -0.687 | -0.500 | -1.000 | -3.500 | 2.750 | 0.000 |
| P-C | 0.912 | 2.250 | 1.750 | 0.000 | -1.000 | -0.500 |

### S1-S0 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -1.300 | -2.000 | -1.000 | -2.000 | -1.000 | 1.000 |
| JR-02 | 1.500 | 2.000 | 0.000 | 2.000 | 4.000 | -1.000 |
| JR-03 | 3.850 | 8.000 | 6.000 | 2.000 | 5.000 | -12.000 |
| JR-04 | 1.850 | 3.000 | 3.000 | 2.000 | -2.000 | 1.000 |

### S2-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -5.150 | -6.000 | -5.000 | -2.000 | -8.000 | -5.000 |
| JR-02 | -11.950 | -18.000 | -4.000 | -24.000 | -5.000 | 0.000 |
| JR-03 | 1.800 | 1.000 | 0.000 | 1.000 | 2.000 | 10.000 |
| JR-04 | 0.900 | -1.000 | 5.000 | 0.000 | -1.000 | 1.000 |

### P-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 1.100 | 1.000 | 0.000 | 2.000 | 2.000 | 1.000 |
| JR-02 | 3.600 | 7.000 | 4.000 | 1.000 | 0.000 | 3.000 |
| JR-03 | -4.000 | -4.000 | -6.000 | -3.000 | -2.000 | -4.000 |
| JR-04 | 0.200 | 5.000 | 1.000 | -6.000 | -1.000 | -2.000 |

### C-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -1.100 | -6.000 | 3.000 | 6.000 | -9.000 | 1.000 |
| JR-02 | 4.800 | 9.000 | 0.000 | 4.000 | 6.000 | 4.000 |
| JR-03 | -0.700 | -1.000 | -4.000 | -2.000 | 2.000 | 7.000 |
| JR-04 | -6.950 | -14.000 | -3.000 | -12.000 | 4.000 | -2.000 |

## Direction counts and descriptive intervals

| Contrast | Positive | Tie | Negative | 90% low | 90% high |
|---|---:|---:|---:|---:|---:|
| S1-S0 | 3 | 0 | 1 | -0.468 | 3.418 |
| S2-S1 | 2 | 0 | 2 | -9.433 | 2.233 |
| P-S1 | 3 | 0 | 1 | -2.674 | 3.124 |
| C-S1 | 1 | 0 | 3 | -5.387 | 3.412 |
| S2-S0 | 2 | 0 | 2 | -5.714 | 4.339 |
| P-C | 2 | 0 | 2 | -3.984 | 5.809 |

## Mean candidate resources per final path

| Model | Condition | Calls | Tokens | Latency ms | Final words | Memo words |
|---|---|---:|---:|---:|---:|---:|
| deepseek | S0 | 1.000 | 27081.000 | 23466.631 | 391.250 | 0.000 |
| deepseek | S1 | 2.000 | 32141.250 | 46914.627 | 425.500 | 222.750 |
| deepseek | S2 | 3.000 | 34803.000 | 52518.071 | 375.000 | 445.750 |
| deepseek | P | 2.000 | 33136.000 | 45117.179 | 378.750 | 215.000 |
| deepseek | C | 2.000 | 35175.000 | 60317.636 | 402.500 | 214.500 |

## Integrity boundary

The condition-profile occurrences come from different paired judging contexts and are descriptive only. The paired contrasts control the experiment conclusions.

This run uses another draft sample for the same four questions. It does not establish transfer to new questions, automatic routing, or application readiness.

## Direct new-versus-prior movement

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| combined | 2.723 | 3.850 | 2.000 | 1.750 | 3.650 | 1.700 |
| S0 | 2.413 | 4.000 | 2.000 | 1.250 | 2.250 | 1.250 |
| S1 | 3.700 | 4.250 | 2.750 | 2.250 | 7.250 | 2.000 |
| S2 | 2.562 | 5.000 | 1.000 | 1.250 | 3.750 | 0.000 |
| P | 1.875 | 2.250 | 2.250 | 2.000 | -0.250 | 2.750 |
| C | 3.062 | 3.750 | 2.000 | 2.000 | 5.250 | 2.500 |

Completed direct pairs: `20/20`. Statuses: `{"complete": 20}`. Validation errors: `0`.

Provider and effort both changed. Do not attribute movement to effort alone.
