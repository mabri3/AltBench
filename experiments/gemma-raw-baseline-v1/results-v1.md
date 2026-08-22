# Gemma 4 31B Raw-Baseline Results, Version 1

Status: automated run and manual review complete

## Completion

- Gemma answers: `4/4`.
- Paired judgments: `4/4`.
- Validation errors: `0`.

## Gemma minus Sol Light raw

| Aggregate | Accuracy | Coverage | Usefulness | Support | Communication | Wins | Ties | Losses |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| -22.950 | -21.000 | -21.250 | -17.250 | -44.250 | -12.500 | 0 | 0 | 4 |

Descriptive 90% interval for aggregate difference: `-34.642` to `-11.258`.

## Descriptive raw profiles

| Model | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Gemma 4 31B | 66.688 | 72.000 | 63.750 | 73.750 | 41.500 | 81.750 |
| Sol Light | 89.638 | 93.000 | 85.000 | 91.000 | 85.750 | 94.250 |

## By matter

| Matter | Gemma | Sol Light | Delta |
|---|---:|---:|---:|
| JR-01 | 56.000 | 86.600 | -30.600 |
| JR-02 | 86.300 | 94.650 | -8.350 |
| JR-03 | 67.750 | 94.650 | -26.900 |
| JR-04 | 56.700 | 82.650 | -25.950 |

Mean Gemma answer length: `272` words.

These results measure four raw answers in one legal family. They do not establish transfer or scaffold performance for Gemma.

## Manual-review conclusion

Gemma reached the correct bottom-line result in all four matters, but it lost
every direct pair to Sol Light. Its repeated problems were broad consent rules,
incorrect notice statements, missing statutory branches, and weak
traceability. JR-02 was the only strong raw answer.

This test measures raw performance only. It does not show whether authority,
rules, or a playbook can close Gemma's gap. See `manual-review-v1.md` for the
legal findings.
