# Active Casebook Matched-Deprivation Extension, Version 2

Status: automated run and manual review complete

## Completion

- New specialist records: `12/12`.
- New final-answer records: `12/12`.
- Fresh paired Sol judgments: `24/24`.
- Validation errors: `0`.

### Combined paired effects

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S2-S1p | -2.758 | -3.333 | -2.667 | -2.250 | -3.167 | -1.667 |
| S1p-S0 | 2.429 | 3.083 | 1.667 | 2.250 | 3.083 | 1.750 |

### Luna paired effects

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S2-S1p | -1.825 | 1.000 | -5.500 | -3.500 | 0.500 | -1.250 |
| S1p-S0 | 1.150 | -0.250 | 3.000 | 2.500 | -0.500 | 0.500 |

### Gemini paired effects

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S2-S1p | -1.712 | -2.750 | -0.750 | -1.250 | -2.500 | -0.750 |
| S1p-S0 | 3.225 | 4.000 | 1.750 | 3.750 | 4.750 | 1.250 |

### Deepseek paired effects

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| S2-S1p | -4.737 | -8.250 | -1.750 | -2.000 | -7.500 | -3.000 |
| S1p-S0 | 2.913 | 5.500 | 0.250 | 0.500 | 5.000 | 3.500 |

### S2-S1p by matter

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | -0.983 | -3.000 | 1.000 | 0.667 | -2.667 | -0.667 |
| JR-02 | -5.350 | -7.333 | -4.333 | -5.000 | -6.000 | -1.667 |
| JR-03 | -2.367 | -3.000 | -2.333 | -0.333 | -3.667 | -2.667 |
| JR-04 | -2.333 | 0.000 | -5.000 | -4.333 | -0.333 | -1.667 |

## Confound correction

The original S2-S1 aggregate was `-2.246`. The matched-deprivation S2-S1p aggregate is `-2.758`.

Its descriptive 90% t interval is `-4.204` to `-1.313` over `12` cells.

Win/loss/tie: `{"negative": 9, "positive": 3, "tie": 0}`.

## Boundary-violation sensitivity

The primary result retains every cell. The predeclared sensitivity omits Gemini JR-02, DeepSeek JR-02, and DeepSeek JR-03 because their reused casebook memos cited material outside the supplied casebook.

Sensitivity S2-S1p aggregate: `-1.639` across `9` cells.

## Integrity boundary

This extension changes only the rules specialist's source access and its dependent S1p artifacts. S0 and S2 are exact reused answers. It does not test playbooks, no-analogy restraint, routing, Workspace, or application behavior.
