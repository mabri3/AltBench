# Higher-Deliberation Five-Arm Synthesis, Version 1

## Result boundary

Luna is the only clean effort comparison. Gemini changes model version and effort. DeepSeek changes provider path and effort. The latter two show configuration movement, not an isolated effort effect.

## Direct new-versus-prior movement

Positive values favor the high-deliberation configuration.

### Combined and by model

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| combined | +1.345 | +1.583 | +1.567 | +1.017 | +1.467 | +0.550 |
| luna | +0.183 | -1.250 | +2.150 | +1.000 | -0.800 | -0.600 |
| gemini | +1.130 | +2.150 | +0.550 | +0.300 | +1.550 | +0.550 |
| deepseek | +2.723 | +3.850 | +2.000 | +1.750 | +3.650 | +1.700 |

### By condition

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S0 | +0.879 | +1.167 | +1.083 | +1.000 | +0.167 | +0.333 |
| S1 | +1.979 | +2.417 | +1.000 | +2.083 | +3.417 | +0.750 |
| S2 | +1.204 | +2.583 | +0.500 | +0.417 | +1.417 | +0.083 |
| P | +0.400 | -0.167 | +2.000 | +0.000 | -0.833 | +0.750 |
| C | +2.263 | +1.917 | +3.250 | +1.583 | +3.167 | +0.833 |

### Luna by condition

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S0 | -0.287 | -1.750 | +1.750 | +1.000 | -2.000 | -1.000 |
| S1 | +0.012 | -1.250 | +1.500 | +1.250 | -1.250 | -0.500 |
| S2 | +0.588 | +0.500 | +0.750 | +0.750 | +1.000 | -0.500 |
| P | -1.787 | -4.000 | +0.750 | -1.000 | -3.500 | -0.500 |
| C | +2.388 | +0.250 | +6.000 | +3.000 | +1.750 | -0.500 |

### Gemini by condition

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S0 | +0.513 | +1.250 | -0.500 | +0.750 | +0.250 | +0.750 |
| S1 | +2.225 | +4.250 | -1.250 | +2.750 | +4.250 | +0.750 |
| S2 | +0.462 | +2.250 | -0.250 | -0.750 | -0.500 | +0.750 |
| P | +1.113 | +1.250 | +3.000 | -1.000 | +1.250 | +0.000 |
| C | +1.337 | +1.750 | +1.750 | -0.250 | +2.500 | +0.500 |

### Deepseek by condition

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S0 | +2.413 | +4.000 | +2.000 | +1.250 | +2.250 | +1.250 |
| S1 | +3.700 | +4.250 | +2.750 | +2.250 | +7.250 | +2.000 |
| S2 | +2.562 | +5.000 | +1.000 | +1.250 | +3.750 | +0.000 |
| P | +1.875 | +2.250 | +2.250 | +2.000 | -0.250 | +2.750 |
| C | +3.062 | +3.750 | +2.000 | +2.000 | +5.250 | +2.500 |

### Direct paired average scores

| Model | Prior aggregate | New aggregate | Change |
|---|---:|---:|---:|
| luna | 93.112 | 93.295 | +0.183 |
| gemini | 90.302 | 91.433 | +1.131 |
| deepseek | 89.980 | 92.703 | +2.723 |

Direction count: `{"negative": 19, "positive": 41, "tie": 0}`.

## Within-run contrasts

### Luna

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | +2.388 | +1.750 | +3.250 | +2.500 | +2.500 | +1.750 |
| S2-S1 | -1.150 | -1.500 | -1.750 | -0.250 | -1.250 | -0.250 |
| P-S1 | -1.775 | -1.750 | -2.750 | -1.750 | -0.750 | -1.000 |
| C-S1 | -0.900 | -1.000 | -0.750 | +0.250 | -1.750 | -2.000 |
| S2-S0 | +2.887 | +2.000 | +4.000 | +3.500 | +2.750 | +1.750 |
| P-C | +0.412 | +1.250 | -1.500 | +0.000 | +1.750 | +1.500 |

### Gemini

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | +2.800 | +5.000 | +1.000 | -0.250 | +6.000 | +2.000 |
| S2-S1 | -0.300 | +0.500 | -1.750 | +0.000 | +0.250 | -0.500 |
| P-S1 | -1.325 | -3.500 | +2.250 | -0.750 | -4.250 | -0.500 |
| C-S1 | -1.625 | -4.000 | -0.500 | +0.000 | -1.500 | -0.750 |
| S2-S0 | +0.875 | +3.000 | -2.250 | -0.500 | +3.250 | +1.500 |
| P-C | +1.075 | +2.500 | +1.000 | -0.250 | +0.000 | +1.250 |

### Deepseek

| Group | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | +1.475 | +2.750 | +2.000 | +1.000 | +1.500 | -2.750 |
| S2-S1 | -3.600 | -6.000 | -1.000 | -6.250 | -3.000 | +1.500 |
| P-S1 | +0.225 | +2.250 | -0.250 | -1.500 | -0.250 | -0.500 |
| C-S1 | -0.988 | -3.000 | -1.000 | -1.000 | +0.750 | +2.500 |
| S2-S0 | -0.687 | -0.500 | -1.000 | -3.500 | +2.750 | +0.000 |
| P-C | +0.912 | +2.250 | +1.750 | +0.000 | -1.000 | -0.500 |

## Integrity

- Candidate outputs: `108/108` usable.
- Within-run judgments: `72/72` complete.
- Direct judgments: `60/60` complete.
- Active provider failures: `0`.
- Memo word-limit violations: `2`.
- Final word-limit violations: `2`.

Manual legal and behavioral review is complete. See `manual-review-v1.md`.
