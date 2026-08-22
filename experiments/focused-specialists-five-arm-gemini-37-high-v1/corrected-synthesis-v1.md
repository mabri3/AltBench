# Corrected Higher-Deliberation Synthesis, Version 1

This note replaces only the Gemini lane in the earlier higher-deliberation
synthesis. It preserves the earlier Gemini 3.6 Flash High run as historical
evidence and uses the requested Gemini 3.7 Flash High run for the corrected
three-model interpretation.

## Clean Gemini effort comparison

| Measure | 3.7 Medium | 3.7 High | High minus Medium |
|---|---:|---:|---:|
| Aggregate | 89.400 | 90.305 | 0.905 |
| Accuracy | 87.500 | 88.650 | 1.150 |
| Coverage | 90.900 | 91.850 | 0.950 |
| Usefulness | 91.300 | 91.750 | 0.450 |
| Support | 86.000 | 86.950 | 0.950 |
| Communication | 92.650 | 93.550 | 0.900 |

Direction across twenty direct pairs: `12` positive, `1` tie, `7` negative.

## Corrected higher-deliberation arm effects

| Contrast | Luna x-high | DeepSeek max | Gemini 3.7 High | Corrected mean |
|---|---:|---:|---:|---:|
| S1-S0 | 2.388 | 1.475 | 2.175 | 2.013 |
| S2-S1 | -1.150 | -3.600 | 1.025 | -1.242 |
| P-S1 | -1.775 | 0.225 | -0.462 | -0.671 |
| C-S1 | -0.900 | -0.988 | 1.800 | -0.029 |
| S2-S0 | 2.887 | -0.687 | 1.675 | 1.292 |
| P-C | 0.412 | 0.912 | -1.663 | -0.113 |

The corrected conclusion is unchanged. One focused rules associate remains the
only treatment that is positive for all three higher-deliberation models. More
specialists do not provide a repeatable gain.

## Historical 3.6 comparison

Gemini 3.7 Flash High minus Gemini 3.6 Flash High was `-0.263` overall, with
`6` wins, `1` tie, and `13` losses. This does not test effort because both runs
used high effort and changed the model version.

## Boundary

The same four answerable-now matters and stored repetition-two drafts were
used. This tests correction and replication inside the current matter family.
It does not test transfer to new questions, automatic routing, or application
readiness.
