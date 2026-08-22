# Joint-Credit Full-Packet Experiment, Version 1

Status: automated run and paired analysis complete; manual legal review is in
`joint-credit-full-manual-review-v1.md`

## Completion

- Candidate terminal records: `96/96`.
- Paired Sol judgments: `120/120`.
- Candidate statuses: `{"answered": 96}`.
- Judge statuses: `{"complete": 120}`.
- Validation errors: `0`.

All deltas below are numerator minus denominator from the same fresh blinded pair.

### Luna

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | 0.875 | 2.250 | 0.625 | -0.750 | 0.375 | 1.375 |
| C-A | 5.156 | 2.750 | 8.375 | 5.875 | 6.000 | 1.625 |
| D-B | 1.750 | -0.750 | 3.750 | 4.000 | 1.500 | 0.125 |
| D-C | 0.688 | 4.875 | -1.875 | -1.250 | -1.625 | 1.875 |
| D-A | 3.944 | 3.625 | 6.000 | 3.500 | 3.125 | 1.875 |

### Gemini

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | -1.744 | -1.500 | -2.625 | -2.250 | -1.000 | -0.375 |
| C-A | 2.013 | 2.375 | 1.375 | 2.000 | 2.875 | 1.250 |
| D-B | 4.769 | 5.125 | 6.375 | 4.125 | 4.500 | 1.375 |
| D-C | 1.819 | 1.125 | 3.625 | 1.625 | 1.000 | 1.000 |
| D-A | 1.944 | 1.375 | 2.500 | 2.250 | 2.375 | 1.000 |

### DeepSeek

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | 2.350 | 3.625 | 0.500 | 2.500 | 2.250 | 3.000 |
| C-A | 2.962 | 2.750 | 3.125 | 3.750 | 2.375 | 2.500 |
| D-B | 0.856 | 1.000 | 1.500 | 0.875 | -0.375 | 0.625 |
| D-C | -0.194 | 1.125 | -1.250 | -0.125 | -2.125 | 1.250 |
| D-A | 3.237 | 4.250 | 1.375 | 4.000 | 3.125 | 3.500 |

### Combined equal-model result

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | 0.494 | 1.458 | -0.500 | -0.167 | 0.542 | 1.333 |
| C-A | 3.377 | 2.625 | 4.292 | 3.875 | 3.750 | 1.792 |
| D-B | 2.458 | 1.792 | 3.875 | 3.000 | 1.875 | 0.708 |
| D-C | 0.771 | 2.375 | 0.167 | 0.083 | -0.917 | 1.375 |
| D-A | 3.042 | 3.083 | 3.292 | 3.250 | 2.875 | 2.125 |

## Interaction

The interaction is `(D − C) − (B − A)`.

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Luna | -0.187 | 2.625 | -2.500 | -0.500 | -2.000 | 0.500 |
| Gemini | 3.563 | 2.625 | 6.250 | 3.875 | 2.000 | 1.375 |
| DeepSeek | -2.544 | -2.500 | -1.750 | -2.625 | -4.375 | -1.750 |
| Combined | 0.277 | 0.917 | 0.667 | 0.250 | -1.459 | 0.042 |

## Quantitative advancement screen

- `PASS` — d_minus_a_aggregate_at_least_3.
- `FAIL` — d_minus_a_coverage_at_least_5.
- `PASS` — d_minus_b_aggregate_at_least_2.
- `PASS` — d_minus_b_coverage_at_least_3.
- `PASS` — d_minus_c_aggregate_positive.
- `PASS` — d_minus_c_accuracy_nonnegative.
- `PASS` — d_minus_a_positive_at_least_3_of_4_matters.
- `PASS` — d_minus_a_positive_at_least_2_of_3_models.
- `PASS` — d_minus_a_communication_at_least_minus_1.

The separate manual review finds that the full advancement screen fails. D did
not pass the private-checklist gate, and repeated material errors remained.

## Mean candidate resources per answer path

| Model | Condition | Calls | Tokens | Latency ms | Answer words | Cost USD |
|---|---|---:|---:|---:|---:|---:|
| luna | A | 1.000 | n/a | 31783.439 | 226.500 | n/a |
| luna | B | 1.000 | n/a | 27601.522 | 203.500 | n/a |
| luna | C | 2.000 | n/a | 64659.807 | 278.250 | n/a |
| luna | D | 2.000 | n/a | 61629.197 | 240.125 | n/a |
| gemini | A | 1.000 | 128093.375 | 56633.209 | 680.750 | n/a |
| gemini | B | 1.000 | 104390.875 | 55485.335 | 578.125 | n/a |
| gemini | C | 2.000 | 249464.000 | 106332.450 | 640.875 | n/a |
| gemini | D | 2.000 | 228354.000 | 109211.312 | 599.250 | n/a |
| deepseek | A | 1.000 | 67130.875 | 36156.760 | 814.000 | n/a |
| deepseek | B | 1.000 | 70564.000 | 19731.493 | 652.000 | n/a |
| deepseek | C | 2.000 | 135886.125 | 60278.208 | 723.750 | n/a |
| deepseek | D | 2.000 | 142659.625 | 40991.882 | 655.375 | n/a |

## Integrity boundary

The automated result does not replace lawyer review. It does not establish complete Regulation B, FCRA, Regulation V, privacy, state-law, or circuit-law coverage.
