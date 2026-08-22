# Focused Specialists Five-Arm Higher-Deliberation Extension, Version 1

Status: automated run complete; manual review pending

## Completion

- Specialist records: `32/48`.
- Final-answer records: `40/60`.
- Paired Sol judgments: `48/72`.
- Candidate statuses: `{"final:answered": 40, "specialist:answered": 32}`.
- Judge statuses: `{"complete": 48}`.
- Validation errors: `0`.
- Memo word-limit violations: `1`.
- Final word-limit violations: `0`.
- Degenerate final outputs: `0`.

Every delta is numerator minus denominator from the same fresh blinded pair.

### Combined paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 2.594 | 3.375 | 2.125 | 1.125 | 4.250 | 1.875 |
| S2-S1 | -0.725 | -0.500 | -1.750 | -0.125 | -0.500 | -0.375 |
| P-S1 | -1.550 | -2.625 | -0.250 | -1.250 | -2.500 | -0.750 |
| C-S1 | -1.262 | -2.500 | -0.625 | 0.125 | -1.625 | -1.375 |
| S2-S0 | 1.881 | 2.500 | 0.875 | 1.500 | 3.000 | 1.625 |
| P-C | 0.744 | 1.875 | -0.250 | -0.125 | 0.875 | 1.375 |

### Luna paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 2.388 | 1.750 | 3.250 | 2.500 | 2.500 | 1.750 |
| S2-S1 | -1.150 | -1.500 | -1.750 | -0.250 | -1.250 | -0.250 |
| P-S1 | -1.775 | -1.750 | -2.750 | -1.750 | -0.750 | -1.000 |
| C-S1 | -0.900 | -1.000 | -0.750 | 0.250 | -1.750 | -2.000 |
| S2-S0 | 2.887 | 2.000 | 4.000 | 3.500 | 2.750 | 1.750 |
| P-C | 0.412 | 1.250 | -1.500 | 0.000 | 1.750 | 1.500 |

### Gemini paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 2.800 | 5.000 | 1.000 | -0.250 | 6.000 | 2.000 |
| S2-S1 | -0.300 | 0.500 | -1.750 | 0.000 | 0.250 | -0.500 |
| P-S1 | -1.325 | -3.500 | 2.250 | -0.750 | -4.250 | -0.500 |
| C-S1 | -1.625 | -4.000 | -0.500 | 0.000 | -1.500 | -0.750 |
| S2-S0 | 0.875 | 3.000 | -2.250 | -0.500 | 3.250 | 1.500 |
| P-C | 1.075 | 2.500 | 1.000 | -0.250 | 0.000 | 1.250 |

### S1-S0 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 0.025 | -0.500 | -0.500 | 1.500 | -1.000 | 1.500 |
| JR-02 | 3.000 | 3.000 | 3.000 | 3.500 | 3.000 | 2.000 |
| JR-03 | 4.675 | 6.000 | 3.500 | 1.500 | 10.000 | 2.000 |
| JR-04 | 2.675 | 5.000 | 2.500 | -2.000 | 5.000 | 2.000 |

### S2-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -0.150 | 0.000 | -0.500 | 0.000 | -0.500 | 0.500 |
| JR-02 | 0.000 | 0.500 | 0.000 | 0.000 | -1.000 | 0.000 |
| JR-03 | -0.850 | 0.000 | -3.000 | -1.000 | 1.000 | -0.500 |
| JR-04 | -1.900 | -2.500 | -3.500 | 0.500 | -1.500 | -1.500 |

### P-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 0.575 | 2.500 | 1.000 | -4.000 | 1.500 | 1.500 |
| JR-02 | -0.875 | -2.500 | 1.500 | -0.500 | -2.000 | -1.000 |
| JR-03 | -3.625 | -6.500 | -1.500 | -1.000 | -6.000 | -2.000 |
| JR-04 | -2.275 | -4.000 | -2.000 | 0.500 | -3.500 | -1.500 |

### C-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -1.050 | -0.500 | -1.500 | -1.000 | -1.500 | -1.000 |
| JR-02 | 0.825 | 1.500 | 0.500 | 0.500 | 1.000 | 0.000 |
| JR-03 | -0.650 | -3.500 | 3.500 | 2.500 | -4.500 | -3.000 |
| JR-04 | -4.175 | -7.500 | -5.000 | -1.500 | -1.500 | -1.500 |

## Direction counts and descriptive intervals

| Contrast | Positive | Tie | Negative | 90% low | 90% high |
|---|---:|---:|---:|---:|---:|
| S1-S0 | 7 | 0 | 1 | 1.136 | 4.052 |
| S2-S1 | 4 | 0 | 4 | -1.927 | 0.477 |
| P-S1 | 3 | 0 | 5 | -3.331 | 0.231 |
| C-S1 | 3 | 0 | 5 | -3.121 | 0.596 |
| S2-S0 | 5 | 0 | 3 | 0.040 | 3.723 |
| P-C | 5 | 0 | 3 | -1.825 | 3.313 |

## Mean candidate resources per final path

| Model | Condition | Calls | Tokens | Latency ms | Final words | Memo words |
|---|---|---:|---:|---:|---:|---:|
| luna | S0 | 1.000 | n/a | 39982.870 | 277.750 | 0.000 |
| luna | S1 | 2.000 | n/a | 52466.765 | 267.500 | 185.750 |
| luna | S2 | 3.000 | n/a | 63132.663 | 247.000 | 315.750 |
| luna | P | 2.000 | n/a | 44417.120 | 252.500 | 188.500 |
| luna | C | 2.000 | n/a | 53173.775 | 284.000 | 176.000 |
| gemini | S0 | 1.000 | 51322.500 | 20725.776 | 418.500 | 0.000 |
| gemini | S1 | 2.000 | 83949.750 | 31614.898 | 387.250 | 213.500 |
| gemini | S2 | 3.000 | 115148.250 | 47841.493 | 405.500 | 384.000 |
| gemini | P | 2.000 | 87060.750 | 36873.217 | 428.500 | 213.750 |
| gemini | C | 2.000 | 80593.000 | 33882.185 | 438.000 | 189.750 |

## Integrity boundary

The condition-profile occurrences come from different paired judging contexts and are descriptive only. The paired contrasts control the experiment conclusions.

This run uses another draft sample for the same four questions. It does not establish transfer to new questions, automatic routing, or application readiness.

## Direct new-versus-prior movement

These paired judgments compare each new answer with the exact prior answer. Positive values favor the new setting.

Completed direct pairs: `40/60`. Statuses: `{"complete": 40}`. Validation errors: `0`.

### Combined

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| new-prior | 0.656 | 0.450 | 1.350 | 0.650 | 0.375 | -0.025 |

### By model

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| luna | 0.183 | -1.250 | 2.150 | 1.000 | -0.800 | -0.600 |
| gemini | 1.130 | 2.150 | 0.550 | 0.300 | 1.550 | 0.550 |

### By condition

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S0 | 0.113 | -0.250 | 0.625 | 0.875 | -0.875 | -0.125 |
| S1 | 1.119 | 1.500 | 0.125 | 2.000 | 1.500 | 0.125 |
| S2 | 0.525 | 1.375 | 0.250 | 0.000 | 0.250 | 0.125 |
| P | -0.337 | -1.375 | 1.875 | -1.000 | -1.125 | -0.250 |
| C | 1.863 | 1.000 | 3.875 | 1.375 | 2.125 | 0.000 |

### Luna by condition

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S0 | -0.287 | -1.750 | 1.750 | 1.000 | -2.000 | -1.000 |
| S1 | 0.012 | -1.250 | 1.500 | 1.250 | -1.250 | -0.500 |
| S2 | 0.588 | 0.500 | 0.750 | 0.750 | 1.000 | -0.500 |
| P | -1.787 | -4.000 | 0.750 | -1.000 | -3.500 | -0.500 |
| C | 2.388 | 0.250 | 6.000 | 3.000 | 1.750 | -0.500 |

### Gemini by condition

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S0 | 0.513 | 1.250 | -0.500 | 0.750 | 0.250 | 0.750 |
| S1 | 2.225 | 4.250 | -1.250 | 2.750 | 4.250 | 0.750 |
| S2 | 0.462 | 2.250 | -0.250 | -0.750 | -0.500 | 0.750 |
| P | 1.113 | 1.250 | 3.000 | -1.000 | 1.250 | 0.000 |
| C | 1.337 | 1.750 | 1.750 | -0.250 | 2.500 | 0.500 |

## Interpretation boundary

Luna is the clean effort comparison. Gemini changes model version and effort. DeepSeek changes provider path and effort. Do not attribute Gemini or DeepSeek movement to effort alone.

Direct direction count: `{'positive': 25, 'tie': 0, 'negative': 15}`.
