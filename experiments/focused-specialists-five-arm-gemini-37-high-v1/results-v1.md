# Gemini 3.7 Flash High Five-Arm Correction, Version 1

Status: automated run and manual review complete

## Completion

- Specialist records: `16/16`.
- Final-answer records: `20/20`.
- Paired Sol judgments: `24/24`.
- Candidate statuses: `{"final:answered": 20, "specialist:answered": 16}`.
- Judge statuses: `{"complete": 24}`.
- Validation errors: `0`.
- Memo word-limit violations: `1`.
- Final word-limit violations: `1`.
- Degenerate final outputs: `0`.

Every delta is numerator minus denominator from the same fresh blinded pair.

### Combined paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 2.175 | 4.250 | 0.000 | -0.500 | 5.500 | 1.750 |
| S2-S1 | 1.025 | 1.750 | -0.250 | 1.750 | 1.250 | 0.250 |
| P-S1 | -0.462 | -1.250 | -0.500 | 0.250 | 0.250 | -0.500 |
| C-S1 | 1.800 | 2.250 | 1.750 | 2.250 | 1.750 | -0.250 |
| S2-S0 | 1.675 | 5.750 | -2.500 | -1.250 | 4.000 | 2.250 |
| P-C | -1.663 | -3.250 | -0.750 | 0.000 | -3.000 | -0.500 |

### Gemini paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 2.175 | 4.250 | 0.000 | -0.500 | 5.500 | 1.750 |
| S2-S1 | 1.025 | 1.750 | -0.250 | 1.750 | 1.250 | 0.250 |
| P-S1 | -0.462 | -1.250 | -0.500 | 0.250 | 0.250 | -0.500 |
| C-S1 | 1.800 | 2.250 | 1.750 | 2.250 | 1.750 | -0.250 |
| S2-S0 | 1.675 | 5.750 | -2.500 | -1.250 | 4.000 | 2.250 |
| P-C | -1.663 | -3.250 | -0.750 | 0.000 | -3.000 | -0.500 |

### S1-S0 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 2.200 | 6.000 | -1.000 | 0.000 | 5.000 | -1.000 |
| JR-02 | 0.750 | 2.000 | 0.000 | -3.000 | 3.000 | 3.000 |
| JR-03 | 3.500 | 7.000 | -2.000 | -1.000 | 12.000 | 3.000 |
| JR-04 | 2.250 | 2.000 | 3.000 | 2.000 | 2.000 | 2.000 |

### S2-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 1.100 | 1.000 | 1.000 | 1.000 | 1.000 | 2.000 |
| JR-02 | -1.000 | -1.000 | -3.000 | 2.000 | -1.000 | -2.000 |
| JR-03 | 1.600 | 1.000 | 2.000 | 2.000 | 2.000 | 1.000 |
| JR-04 | 2.400 | 6.000 | -1.000 | 2.000 | 3.000 | 0.000 |

### P-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 2.600 | 2.000 | 3.000 | 3.000 | 3.000 | 2.000 |
| JR-02 | -1.450 | -3.000 | -2.000 | 1.000 | -1.000 | -1.000 |
| JR-03 | 0.100 | -1.000 | 0.000 | 1.000 | 2.000 | -1.000 |
| JR-04 | -3.100 | -3.000 | -3.000 | -4.000 | -3.000 | -2.000 |

### C-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -0.300 | 0.000 | 0.000 | -1.000 | 0.000 | -1.000 |
| JR-02 | 0.550 | 0.000 | 1.000 | 2.000 | 0.000 | -1.000 |
| JR-03 | -0.500 | -3.000 | 1.000 | 2.000 | -1.000 | -1.000 |
| JR-04 | 7.450 | 12.000 | 5.000 | 6.000 | 8.000 | 2.000 |

## Direction counts and descriptive intervals

| Contrast | Positive | Tie | Negative | 90% low | 90% high |
|---|---:|---:|---:|---:|---:|
| S1-S0 | 4 | 0 | 0 | 1.145 | 3.205 |
| S2-S1 | 3 | 0 | 1 | -0.306 | 2.356 |
| P-S1 | 2 | 0 | 2 | -2.684 | 1.759 |
| C-S1 | 2 | 0 | 2 | -1.677 | 5.277 |
| S2-S0 | 3 | 0 | 1 | -0.052 | 3.402 |
| P-C | 1 | 0 | 3 | -4.890 | 1.565 |

## Mean candidate resources per final path

| Model | Condition | Calls | Tokens | Latency ms | Final words | Memo words |
|---|---|---:|---:|---:|---:|---:|
| gemini | S0 | 1.000 | 52249.750 | 24822.616 | 403.750 | 0.000 |
| gemini | S1 | 2.000 | 78401.250 | 37303.192 | 389.000 | 228.500 |
| gemini | S2 | 3.000 | 105643.750 | 52104.387 | 384.750 | 385.250 |
| gemini | P | 2.000 | 82355.750 | 36473.644 | 418.000 | 216.000 |
| gemini | C | 2.000 | 88243.500 | 36560.681 | 425.500 | 227.000 |

## Integrity boundary

The condition-profile occurrences come from different paired judging contexts and are descriptive only. The paired contrasts control the experiment conclusions.

This run uses another draft sample for the same four questions. It does not establish transfer to new questions, automatic routing, or application readiness.

## Direct corrected-model comparisons

Positive values favor Gemini 3.7 Flash High.

### 3.7 High minus 3.7 Medium

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| combined | 0.905 | 1.150 | 0.950 | 0.450 | 0.950 | 0.900 |
| S0 | -0.450 | -1.250 | 1.000 | -0.250 | -1.500 | -0.500 |
| S1 | 0.113 | 0.750 | -0.750 | -0.250 | 0.000 | 1.250 |
| S2 | 2.138 | 3.000 | 1.500 | 2.500 | 1.250 | 1.750 |
| P | 0.413 | -0.500 | 1.250 | 0.000 | 1.500 | 0.250 |
| C | 2.312 | 3.750 | 1.750 | 0.250 | 3.500 | 1.750 |

### 3.7 High minus mistaken 3.6 High

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| combined | -0.263 | -1.050 | 0.050 | 0.250 | -0.200 | 0.200 |
| S0 | -3.413 | -7.000 | -2.250 | -0.750 | -3.500 | -0.750 |
| S1 | -0.025 | -0.750 | 1.000 | 0.500 | -1.500 | 0.750 |
| S2 | -0.588 | -1.500 | 0.000 | 0.000 | -0.750 | -0.250 |
| P | 0.738 | 0.250 | 1.000 | 0.250 | 2.250 | 0.250 |
| C | 1.975 | 3.750 | 0.500 | 1.250 | 2.500 | 1.000 |

Completed medium pairs: `20/20`. Direction: `{'positive': 12, 'tie': 1, 'negative': 7}`.

Completed mistaken-run pairs: `20/20`. Direction: `{'positive': 6, 'tie': 1, 'negative': 13}`.

Validation errors: `0`.

Manual legal and behavioral review is complete. See `manual-review-v1.md`.
