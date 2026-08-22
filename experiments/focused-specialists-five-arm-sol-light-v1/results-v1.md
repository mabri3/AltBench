# Focused Specialists Five-Arm Sol Light Extension, Version 1

Status: automated run and manual review complete

## Completion

- Specialist records: `16/16`.
- Final-answer records: `20/20`.
- Paired Sol judgments: `24/24`.
- Candidate statuses: `{"final:answered": 20, "specialist:answered": 16}`.
- Judge statuses: `{"complete": 24}`.
- Validation errors: `0`.
- Memo word-limit violations: `2`.
- Final word-limit violations: `0`.
- Degenerate final outputs: `0`.

Every delta is numerator minus denominator from the same fresh blinded pair.

### Combined paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 0.275 | 1.250 | -1.000 | -0.250 | 0.500 | 1.250 |
| S2-S1 | 0.863 | 1.500 | 1.000 | -0.250 | 1.250 | 0.250 |
| P-S1 | 2.225 | 3.500 | 1.750 | 0.750 | 3.250 | 1.000 |
| C-S1 | -0.450 | -0.250 | -0.250 | -0.750 | -0.750 | -0.500 |
| S2-S0 | 0.762 | 2.000 | -1.250 | -1.000 | 3.500 | 1.500 |
| P-C | 2.150 | 2.500 | 2.250 | 1.500 | 3.250 | 0.500 |

### Sol_Light paired effects

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 0.275 | 1.250 | -1.000 | -0.250 | 0.500 | 1.250 |
| S2-S1 | 0.863 | 1.500 | 1.000 | -0.250 | 1.250 | 0.250 |
| P-S1 | 2.225 | 3.500 | 1.750 | 0.750 | 3.250 | 1.000 |
| C-S1 | -0.450 | -0.250 | -0.250 | -0.750 | -0.750 | -0.500 |
| S2-S0 | 0.762 | 2.000 | -1.250 | -1.000 | 3.500 | 1.500 |
| P-C | 2.150 | 2.500 | 2.250 | 1.500 | 3.250 | 0.500 |

### S1-S0 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 1.500 | 1.000 | 1.000 | 4.000 | 1.000 | 0.000 |
| JR-02 | -1.750 | -1.000 | -3.000 | -2.000 | -2.000 | 0.000 |
| JR-03 | 4.900 | 7.000 | 4.000 | 1.000 | 8.000 | 4.000 |
| JR-04 | -3.550 | -2.000 | -6.000 | -4.000 | -5.000 | 1.000 |

### S2-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 0.950 | 1.000 | 2.000 | 0.000 | 1.000 | 0.000 |
| JR-02 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| JR-03 | -0.200 | 0.000 | 0.000 | -1.000 | 0.000 | 0.000 |
| JR-04 | 2.700 | 5.000 | 2.000 | 0.000 | 4.000 | 1.000 |

### P-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 0.600 | 0.000 | 2.000 | 0.000 | 0.000 | 1.000 |
| JR-02 | 2.350 | 1.000 | 6.000 | 2.000 | 1.000 | 0.000 |
| JR-03 | 0.650 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 |
| JR-04 | 5.300 | 12.000 | -2.000 | 1.000 | 12.000 | 2.000 |

### C-S1 by matter

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -2.050 | 0.000 | -4.000 | -4.000 | -1.000 | -1.000 |
| JR-02 | 1.600 | 1.000 | 4.000 | 1.000 | 0.000 | 1.000 |
| JR-03 | -1.950 | -1.000 | -4.000 | -2.000 | -1.000 | -1.000 |
| JR-04 | 0.600 | -1.000 | 3.000 | 2.000 | -1.000 | -1.000 |

## Direction counts and descriptive intervals

| Contrast | Positive | Tie | Negative | 90% low | 90% high |
|---|---:|---:|---:|---:|---:|
| S1-S0 | 2 | 0 | 2 | -4.107 | 4.657 |
| S2-S1 | 2 | 1 | 1 | -0.695 | 2.420 |
| P-S1 | 4 | 0 | 0 | -0.370 | 4.820 |
| C-S1 | 2 | 0 | 2 | -2.610 | 1.710 |
| S2-S0 | 2 | 0 | 2 | -2.273 | 3.798 |
| P-C | 4 | 0 | 0 | -0.312 | 4.612 |

## Mean candidate resources per final path

| Model | Condition | Calls | Tokens | Latency ms | Final words | Memo words |
|---|---|---:|---:|---:|---:|---:|
| sol_light | S0 | 1.000 | n/a | 15493.852 | 311.500 | 0.000 |
| sol_light | S1 | 2.000 | n/a | 28708.780 | 249.250 | 240.500 |
| sol_light | S2 | 3.000 | n/a | 44686.153 | 244.250 | 420.000 |
| sol_light | P | 2.000 | n/a | 31928.315 | 266.000 | 242.000 |
| sol_light | C | 2.000 | n/a | 31654.759 | 253.750 | 240.250 |

## Integrity boundary

The condition-profile occurrences come from different paired judging contexts and are descriptive only. The paired contrasts control the experiment conclusions.

This run uses another draft sample for the same four questions. It does not establish transfer to new questions, automatic routing, or application readiness.

## Manual-review conclusion

`P-S1` was the clearest positive direction: `+2.225`, with a positive result
in all four matters. `P` also had the highest descriptive condition average at
`97.000`. The sample is too small to support a product change, but it supports
a direct playbook-versus-rules replication on new answerable-now questions.

`C-S1` was `-0.450`. Sol Light did not reproduce the severe casebook branch
expansion seen in prior lanes, but the casebook still added no net value.
`S2-S1` was `+0.863`, but the challenge usually repeated the decision memo and
required another call.

See `manual-review-v1.md` for the legal review and proposed next test.
