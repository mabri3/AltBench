# Focused Specialists Five-Arm Experiment, Version 1

Status: automated run and manual review complete

## Conclusion

`S1`, the focused rules decision associate followed by audit, is the best
current arm, but its gain is small and model-dependent. It beat audit only by
`+0.588` and won `7/12` cells. The gain was concentrated in Luna.

The independent challenge did not improve `S1`. The playbook and casebook
associates also did not improve `S1`. The casebook associate was the weakest
extension at `-1.712` and reopened unnecessary legal branches, especially in
JR-03. The playbook associate was safer than the casebook associate by
`+1.608`, but still did not beat the focused rules associate.

See `manual-review-v1.md` for the legal-error review and the experiment
decision.

## Completion

- Specialist records: `48/48`.
- Final-answer records: `60/60`.
- Paired Sol judgments: `72/72`.
- Candidate statuses: `{"final:answered": 60, "specialist:answered": 48}`.
- Judge statuses: `{"complete": 72}`.
- Validation errors: `0`.
- Memo word-limit violations: `1`.
- Final word-limit violations: `1`.
- Degenerate final outputs: `0`.

Every delta is numerator minus denominator from the same fresh blinded pair.

### Combined paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 0.588 | 0.000 | 0.833 | 1.250 | 0.417 | 0.667 |
| S2-S1 | -0.125 | 0.417 | -0.750 | -1.333 | 1.083 | 0.417 |
| P-S1 | -0.825 | -1.667 | -0.417 | -0.167 | -0.917 | -0.500 |
| C-S1 | -1.712 | -1.583 | -1.667 | -2.000 | -2.583 | -0.333 |
| S2-S0 | 0.942 | 1.583 | 0.000 | -0.250 | 2.667 | 1.167 |
| P-C | 1.608 | 2.333 | 1.333 | 0.917 | 2.167 | 0.667 |

### Luna paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 2.362 | 2.500 | 3.000 | 2.500 | 1.750 | 1.000 |
| S2-S1 | -0.875 | -1.500 | -0.500 | 0.000 | -2.000 | 0.000 |
| P-S1 | -1.163 | -2.750 | -0.500 | 0.750 | -1.750 | -1.000 |
| C-S1 | -2.025 | -2.000 | -3.250 | -1.500 | -1.750 | -0.500 |
| S2-S0 | 2.225 | 2.500 | 1.250 | 2.500 | 3.250 | 1.750 |
| P-C | 1.475 | 1.000 | 2.750 | 1.500 | 0.750 | 0.750 |

### Gemini paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | -0.438 | -1.750 | -0.500 | 0.250 | 0.250 | 1.250 |
| S2-S1 | 0.838 | 1.250 | -0.750 | 1.000 | 2.500 | 0.750 |
| P-S1 | -0.175 | -0.500 | -0.250 | 0.250 | -0.750 | 1.000 |
| C-S1 | -1.837 | -0.750 | -0.750 | -3.000 | -5.000 | -0.750 |
| S2-S0 | 1.400 | 2.000 | 0.000 | 1.250 | 3.000 | 1.000 |
| P-C | 1.125 | 1.750 | 0.000 | 1.000 | 2.500 | 0.250 |

### Deepseek paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | -0.163 | -0.750 | 0.000 | 1.000 | -0.750 | -0.250 |
| S2-S1 | -0.338 | 1.500 | -1.000 | -5.000 | 2.750 | 0.500 |
| P-S1 | -1.138 | -1.750 | -0.500 | -1.500 | -0.250 | -1.500 |
| C-S1 | -1.275 | -2.000 | -1.000 | -1.500 | -1.000 | 0.250 |
| S2-S0 | -0.800 | 0.250 | -1.250 | -4.500 | 1.750 | 0.750 |
| P-C | 2.225 | 4.250 | 1.250 | 0.250 | 3.250 | 1.000 |

### S1-S0 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 0.883 | -1.333 | 2.333 | 2.000 | 0.667 | 2.000 |
| JR-02 | -1.167 | -1.000 | -2.667 | 2.000 | -3.333 | -1.000 |
| JR-03 | 2.050 | 3.000 | 2.000 | -1.333 | 5.000 | 1.667 |
| JR-04 | 0.583 | -0.667 | 1.667 | 2.333 | -0.667 | 0.000 |

### S2-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 0.100 | 1.667 | -1.000 | -0.667 | -0.333 | 0.333 |
| JR-02 | 0.117 | -2.667 | 4.000 | -0.333 | 0.333 | -0.667 |
| JR-03 | -0.200 | 2.333 | -3.000 | -4.333 | 4.333 | 0.667 |
| JR-04 | -0.517 | 0.333 | -3.000 | 0.000 | 0.000 | 1.333 |

### P-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -1.317 | -1.333 | -2.000 | -1.667 | -1.000 | 0.667 |
| JR-02 | 0.350 | -1.667 | 2.667 | 1.333 | 0.333 | -1.333 |
| JR-03 | -1.417 | -4.667 | 0.333 | 2.667 | -3.333 | -1.333 |
| JR-04 | -0.917 | 1.000 | -2.667 | -3.000 | 0.333 | 0.000 |

### C-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -2.500 | 0.333 | -5.000 | -5.000 | -1.667 | -1.000 |
| JR-02 | 2.017 | 2.333 | 0.667 | 2.333 | 3.000 | 2.333 |
| JR-03 | -4.383 | -7.333 | -0.333 | -2.667 | -8.000 | -3.667 |
| JR-04 | -1.983 | -1.667 | -2.000 | -2.667 | -3.667 | 1.000 |

## Direction counts and descriptive intervals

| Contrast | Positive | Tie | Negative | 90% low | 90% high |
|---|---:|---:|---:|---:|---:|
| S1-S0 | 7 | 0 | 5 | -0.405 | 1.580 |
| S2-S1 | 7 | 1 | 4 | -0.936 | 0.686 |
| P-S1 | 5 | 0 | 7 | -1.861 | 0.211 |
| C-S1 | 4 | 0 | 8 | -3.623 | 0.198 |
| S2-S0 | 7 | 0 | 5 | -0.479 | 2.362 |
| P-C | 8 | 1 | 3 | 0.239 | 2.978 |

## Mean candidate resources per final path

| Model | Condition | Calls | Tokens | Latency ms | Final words | Memo words |
|---|---|---:|---:|---:|---:|---:|
| luna | S0 | 1.000 | n/a | 16185.955 | 251.500 | 0.000 |
| luna | S1 | 2.000 | n/a | 32830.815 | 225.500 | 186.500 |
| luna | S2 | 3.000 | n/a | 42028.072 | 224.250 | 314.750 |
| luna | P | 2.000 | n/a | 29857.687 | 258.500 | 207.000 |
| luna | C | 2.000 | n/a | 27179.689 | 230.250 | 215.750 |
| gemini | S0 | 1.000 | 50446.250 | 14873.667 | 438.500 | 0.000 |
| gemini | S1 | 2.000 | 80844.250 | 26570.081 | 412.750 | 226.000 |
| gemini | S2 | 3.000 | 107807.000 | 37821.683 | 401.250 | 391.750 |
| gemini | P | 2.000 | 78999.000 | 32522.691 | 371.500 | 238.250 |
| gemini | C | 2.000 | 79354.000 | 26795.122 | 386.000 | 208.000 |
| deepseek | S0 | 1.000 | 25104.750 | 5028.455 | 394.500 | 0.000 |
| deepseek | S1 | 2.000 | 27668.750 | 7728.244 | 384.500 | 161.000 |
| deepseek | S2 | 3.000 | 30286.750 | 10509.841 | 358.000 | 339.250 |
| deepseek | P | 2.000 | 28671.000 | 8075.995 | 381.000 | 171.500 |
| deepseek | C | 2.000 | 29292.750 | 7788.100 | 370.000 | 185.750 |

## Integrity boundary

The condition-profile occurrences come from different paired judging contexts and are descriptive only. The paired contrasts control the experiment conclusions.

This run uses another draft sample for the same four questions. It does not establish transfer to new questions, automatic routing, or application readiness.
