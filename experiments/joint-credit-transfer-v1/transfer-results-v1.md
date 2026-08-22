# Roles-and-Permissions Transfer Experiment, Version 1

Status: complete; automated analysis and manual legal review complete

## Completion

- Candidate terminal records: `96/96`.
- Paired Sol judgments: `120/120`.
- Candidate statuses: `{"answered": 96}`.
- Judge statuses: `{"complete": 120}`.
- Validation errors: `0`.

All deltas are numerator minus denominator from the same fresh blinded pair.

### Luna

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | -0.256 | -0.125 | 0.250 | 0.750 | -2.875 | 0.000 |
| C-A | 6.394 | 4.500 | 11.000 | 7.125 | 5.125 | 1.000 |
| D-B | 2.669 | 0.000 | 6.250 | 3.500 | 2.375 | 0.500 |
| D-C | -0.312 | -2.000 | 1.875 | 0.250 | -1.625 | 0.125 |
| D-A | 3.487 | 0.250 | 9.250 | 5.625 | -0.750 | 0.875 |

### Gemini

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | 2.869 | 4.625 | 2.125 | 1.250 | 3.500 | 1.750 |
| C-A | 3.019 | 4.375 | 3.500 | 1.500 | 2.375 | 1.750 |
| D-B | 1.206 | 1.750 | 1.375 | 0.625 | 1.000 | 0.625 |
| D-C | 1.137 | 1.875 | 1.000 | 0.625 | 0.750 | 0.875 |
| D-A | 3.875 | 5.250 | 4.000 | 2.875 | 3.250 | 2.375 |

### DeepSeek

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | -1.062 | -1.000 | -0.250 | 0.500 | -4.750 | -0.875 |
| C-A | 1.644 | 2.000 | 1.625 | 1.750 | 1.750 | 0.250 |
| D-B | -12.213 | -8.750 | -10.375 | -15.625 | -11.375 | -21.625 |
| D-C | -13.688 | -11.000 | -12.500 | -12.125 | -17.750 | -21.750 |
| D-A | -13.119 | -10.500 | -10.500 | -13.500 | -16.875 | -21.125 |

### Combined equal-model result

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | 0.517 | 1.167 | 0.708 | 0.833 | -1.375 | 0.292 |
| C-A | 3.685 | 3.625 | 5.375 | 3.458 | 3.083 | 1.000 |
| D-B | -2.779 | -2.333 | -0.917 | -3.833 | -2.667 | -6.833 |
| D-C | -4.287 | -3.708 | -3.208 | -3.750 | -6.208 | -6.917 |
| D-A | -1.919 | -1.667 | 0.917 | -1.667 | -4.792 | -5.958 |

## Average condition scores

| Scope | A | B | C | D |
|---|---:|---:|---:|---:|
| Luna | 90.981 | 90.725 | 95.069 | 94.756 |
| Gemini | 88.706 | 91.575 | 91.550 | 92.688 |
| DeepSeek | 90.250 | 89.188 | 91.225 | 77.537 |
| Combined | 89.979 | 90.496 | 92.615 | 88.327 |

## Teaching-packet main effect

The teaching effect is the equal-cell mean of `B-A` and `D-C`.

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna | -0.284 | -1.062 | 1.062 | 0.500 | -2.250 | 0.062 |
| Gemini | 2.003 | 3.250 | 1.562 | 0.938 | 2.125 | 1.312 |
| DeepSeek | -7.375 | -6.000 | -6.375 | -5.812 | -11.250 | -11.312 |
| Combined | -1.885 | -1.271 | -1.250 | -1.458 | -3.792 | -3.312 |

## Automated transfer screen

- `FAIL` — teaching_main_effect_aggregate_positive.
- `FAIL` — teaching_main_effect_accuracy_nonnegative.
- `FAIL` — teaching_main_effect_coverage_at_least_3.
- `PASS` — positive_on_3_of_4_matters_for_2_of_3_models.

The manual screen is complete. The full treatment does not advance. See
`transfer-manual-review-v1.md`.

## Mean candidate resources per answer path

| Model | Condition | Calls | Tokens | Latency ms | Answer words | Cost USD |
|---|---|---:|---:|---:|---:|---:|
| luna | A | 1.000 | n/a | 12037.767 | 169.500 | n/a |
| luna | B | 1.000 | n/a | 12737.632 | 173.375 | n/a |
| luna | C | 2.000 | n/a | 30180.479 | 273.375 | n/a |
| luna | D | 2.000 | n/a | 29614.183 | 260.875 | n/a |
| gemini | A | 1.000 | 59259.750 | 20248.864 | 595.000 | n/a |
| gemini | B | 1.000 | 84381.375 | 15688.601 | 545.625 | n/a |
| gemini | C | 2.000 | 135755.000 | 37969.866 | 588.625 | n/a |
| gemini | D | 2.000 | 150359.250 | 30564.503 | 606.625 | n/a |
| deepseek | A | 1.000 | 24337.000 | 8197.354 | 578.875 | n/a |
| deepseek | B | 1.000 | 26866.750 | 10692.756 | 633.000 | n/a |
| deepseek | C | 2.000 | 49692.375 | 16176.515 | 611.625 | n/a |
| deepseek | D | 2.000 | 54917.375 | 18298.959 | 631.125 | n/a |

## Integrity boundary

This automated result does not replace lawyer review and does not establish complete Regulation B or FCRA coverage.

The separate manual review found that Luna and Gemini each passed the strict D
check on three of four matters across both repetitions. The overall frozen
screen still failed because the automated teaching effect was negative and
DeepSeek D caused repeated material failures.
