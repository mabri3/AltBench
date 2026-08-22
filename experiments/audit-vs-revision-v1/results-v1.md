# Audit Versus Neutral Revision Experiment, Version 1

Status: complete; automated analysis and manual review complete

## Completion

- Candidate terminal records: `48/48`.
- Paired Sol judgments: `24/24`.
- Candidate statuses: `{"answered": 48}`.
- Judge statuses: `{"complete": 24}`.
- Validation errors: `0`.
- Mechanically degenerate outputs: `0`.

Every delta below is `C2 - E` from the same fresh, blinded pair.

### Operational result: all nonempty outputs

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| luna | 3.163 | 1.875 | 5.375 | 3.500 | 2.875 | 1.250 |
| gemini | 0.069 | 0.875 | -0.250 | -1.125 | 0.375 | 0.375 |
| deepseek | 0.575 | 0.875 | 0.125 | 0.375 | 0.625 | 1.125 |
| combined | 1.269 | 1.208 | 1.750 | 0.917 | 1.292 | 0.917 |

### Operational result by matter

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| JR-01 | 2.475 | 2.833 | 2.833 | 1.667 | 2.667 | 1.833 |
| JR-02 | 1.158 | 0.000 | 2.833 | 1.833 | 0.333 | 0.333 |
| JR-03 | 0.517 | 1.333 | -0.667 | 0.333 | 1.000 | 0.667 |
| JR-04 | 0.925 | 0.667 | 2.000 | -0.167 | 1.167 | 0.833 |

### Average condition scores

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| luna C2 | 93.688 | 93.875 | 92.500 | 94.500 | 93.250 | 95.125 |
| luna E | 90.525 | 92.000 | 87.125 | 91.000 | 90.375 | 93.875 |
| gemini C2 | 89.369 | 87.750 | 89.125 | 90.875 | 89.000 | 92.375 |
| gemini E | 89.300 | 86.875 | 89.375 | 92.000 | 88.625 | 92.000 |
| deepseek C2 | 89.556 | 88.750 | 89.125 | 90.000 | 89.250 | 92.625 |
| deepseek E | 88.981 | 87.875 | 89.000 | 89.625 | 88.625 | 91.500 |
| combined C2 | 90.871 | 90.125 | 90.250 | 91.792 | 90.500 | 93.375 |
| combined E | 89.602 | 88.917 | 88.500 | 90.875 | 89.208 | 92.458 |

### Content-only sensitivity result

| Scope | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| luna | 3.163 | 1.875 | 5.375 | 3.500 | 2.875 | 1.250 |
| gemini | 0.069 | 0.875 | -0.250 | -1.125 | 0.375 | 0.375 |
| deepseek | 0.575 | 0.875 | 0.125 | 0.375 | 0.625 | 1.125 |
| combined | 1.269 | 1.208 | 1.750 | 0.917 | 1.292 | 0.917 |

## Descriptive interval

The aggregate `C2 - E` mean across 12 model-by-matter clusters is `1.269`. Its descriptive 90% t interval is `0.332` to `2.205`.

## Frozen automated screens

- `FAIL` — operational `c2_superiority_automated_pass`.
- `FAIL` — operational `e_superiority_automated_pass`.
- `PASS` — operational `practical_similarity_automated_pass`.

Manual review found no repeated material error unique to either condition.
C2 added modest latency and prompt cost. It did not meet the frozen aggregate
or coverage thresholds. See `manual-review-v1.md`.

## Mean incremental revision resources

| Model | Condition | Tokens | Latency ms | Words | Cost USD |
|---|---|---:|---:|---:|---:|
| luna | C2 | n/a | 16686.300 | 310.750 | n/a |
| luna | E | n/a | 14680.975 | 229.000 | n/a |
| gemini | C2 | 74087.250 | 13934.569 | 419.375 | n/a |
| gemini | E | 73001.875 | 13424.955 | 466.750 | n/a |
| deepseek | C2 | 25100.250 | 6617.331 | 408.000 | n/a |
| deepseek | E | 24947.750 | 5720.575 | 445.375 | n/a |

## Integrity boundary

This automated result does not replace lawyer review and does not establish complete Regulation B or FCRA coverage.
