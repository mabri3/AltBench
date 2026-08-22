# Active Casebook Probe, Version 1

Status: automated run and manual review complete

## Completion

- Specialist records: `24/24`.
- Final-answer records: `36/36`.
- Paired Sol judgments: `36/36`.
- Candidate statuses: `{"final:answered": 36, "specialist:answered": 24}`.
- Judge statuses: `{"complete": 36}`.
- Validation errors: `0`.
- Degenerate final outputs: `0`.

Every delta is numerator minus denominator from the same fresh blinded pair.

### Combined paired effects

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 0.342 | 1.417 | -1.000 | -0.750 | 1.333 | 1.167 |
| S2-S0 | 0.100 | -0.167 | -0.083 | -0.583 | 1.750 | 0.250 |
| S2-S1 | -2.246 | -2.667 | -2.083 | -2.083 | -2.500 | -1.333 |

### Luna paired effects

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 0.300 | 0.500 | 1.250 | 0.000 | -1.250 | 0.250 |
| S2-S0 | 1.062 | 2.250 | -0.250 | -0.500 | 3.500 | 0.250 |
| S2-S1 | -2.300 | -1.250 | -4.250 | -3.750 | 0.250 | -1.500 |

### Gemini paired effects

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | 0.988 | 2.500 | -1.500 | -0.750 | 4.250 | 1.250 |
| S2-S0 | 0.175 | -1.500 | 0.500 | 1.500 | 1.500 | -0.250 |
| S2-S1 | -1.475 | -1.250 | -1.500 | -1.750 | -2.000 | -0.750 |

### Deepseek paired effects

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S1-S0 | -0.262 | 1.250 | -2.750 | -1.500 | 1.000 | 2.000 |
| S2-S0 | -0.938 | -1.250 | -0.500 | -2.750 | 0.250 | 0.750 |
| S2-S1 | -2.962 | -5.500 | -0.500 | -0.750 | -5.750 | -1.750 |

### Main S2-S1 effect by matter

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 0.967 | 0.333 | 1.333 | 2.333 | 0.667 | -0.333 |
| JR-02 | -3.833 | -4.333 | -4.000 | -3.667 | -4.667 | -1.000 |
| JR-03 | -3.733 | -5.000 | -2.333 | -2.667 | -5.667 | -2.667 |
| JR-04 | -2.383 | -1.667 | -3.333 | -4.333 | -0.333 | -1.333 |

### Descriptive condition scores

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S0 | 89.681 | 87.958 | 91.542 | 91.583 | 85.500 | 92.667 |
| S1 | 90.519 | 89.083 | 91.542 | 91.667 | 88.000 | 93.750 |
| S2 | 89.223 | 87.333 | 90.750 | 90.625 | 86.208 | 92.792 |

## Main-contrast direction

The `S2-S1` aggregate mean is `-2.246`. Its descriptive 90% t interval over 12 model-matter cells is `-3.629` to `-0.862`.

Win/loss/tie count: `{"negative": 9, "positive": 3, "tie": 0}`.

- `FAIL` — `aggregate_strictly_positive`.
- `FAIL` — `accuracy_nonnegative`.
- `FAIL` — `automated_directional_screen_pass`.
- `PASS` — no repeated identical material legal error was unique to S2.

The directional screen still fails. Manual review found a repeated process
failure: open analogy questions led the auditor into unsupported or peripheral
legal branches. Do not run the second repetition of this treatment.

## Mean candidate resources per final path

| Model | Condition | Calls | Tokens | Latency ms | Final words | Memo words |
|---|---|---:|---:|---:|---:|---:|
| luna | S0 | 1.000 | n/a | 15389.900 | 244.250 | 0.000 |
| luna | S1 | 2.000 | n/a | 27453.948 | 266.250 | 224.000 |
| luna | S2 | 2.000 | n/a | 28448.890 | 256.000 | 192.250 |
| gemini | S0 | 1.000 | 76818.750 | 14467.407 | 417.750 | 0.000 |
| gemini | S1 | 2.000 | 153883.250 | 26234.663 | 377.750 | 237.750 |
| gemini | S2 | 2.000 | 111914.000 | 26044.232 | 431.750 | 193.250 |
| deepseek | S0 | 1.000 | 25038.000 | 5356.997 | 379.250 | 0.000 |
| deepseek | S1 | 2.000 | 49228.250 | 9143.654 | 367.250 | 141.500 |
| deepseek | S2 | 2.000 | 27979.250 | 9970.217 | 388.000 | 184.250 |

## Integrity boundary

This is a one-repetition mechanism probe. It does not establish cross-family generalization or application readiness.

## Manual conclusion

S2 does not advance. The casebook memos usually found valid analogies and did
not copy stored facts. The main failure was the handoff: casebook-only memos
left legal questions open, and final auditors filled them with peripheral or
unsupported analysis. Read `manual-review-v1.md` for the complete trace review.
