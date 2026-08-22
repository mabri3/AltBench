# Corrected-Oracle Direct-Audit Aid Screen, Version 1 — Results

Status: **complete; no arm advances**

## Result

The direct-audit aids produced small mean gains, but no aid passed the frozen
advancement screen. `R` (rules) had the highest aggregate mean at `91.960` and
the largest primary gain over `S0` at `+2.067`. Its paired standardized effect
was only `dz 0.482`, and only `9/15` cells improved. `ALL` improved in `10/15`
cells but gained only `+1.847` with `dz 0.475`. Adding all aids did not improve
on rules alone: `ALL-R = -0.220`.

The result does not support direct-audit use of `R`, `C`, `P`, or `ALL` as a
default. Keep all four treatments experimental and disabled.

## Integrity

- Frozen design: five questions, three candidate lanes, one repetition, one
  common corrected-oracle-only `D0` per lane-question cell, and five isolated
  audit arms per draft.
- Completed legal outputs: `15` D0 drafts, `75` audit answers, and `15` blinded
  five-way Sol Medium judgments (`105/105`).
- Models: Luna Medium, Gemini 3.7 Flash Preview Medium, DeepSeek V4 Flash
  Default, and Sol Medium as judge. No Opus call occurred.
- One Gemini H3 rules call returned no usable answer. Under the user's express
  retry instruction, attempt 2 replaced it as the scored answer. Attempt 1 is
  preserved only in the append-only diagnostic trace.
- The original judge schema used unsupported `uniqueItems`. All `15` first
  judge requests were rejected before a judgment. The repair removed only that
  schema keyword and enforced unique rankings after output. All `15` frozen
  judge packets then completed. The rejected requests remain in the trace.
- Final validation: `15` cells, `75` audit answers, and `15` judgments; no
  missing answer, duplicate label mapping, invalid ranking, source mismatch, or
  analysis validation error.
- Frozen hashes and schedule are in `freeze-manifest-v1.json`. Run evidence is
  in the lane manifests, logs, and `run-v1/` directories.

## Absolute audit-arm scores

| Arm | Aggregate | Accuracy | Coverage | Actionability | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| `S0` | 89.893 | 89.067 | 88.333 | 91.200 | 89.933 | 93.600 |
| `R` | **91.960** | **91.600** | 90.533 | **92.800** | 91.867 | **95.067** |
| `C` | 91.680 | 91.000 | 90.333 | 92.333 | **92.333** | 94.800 |
| `P` | 90.303 | 90.000 | 88.467 | 91.667 | 90.133 | 93.333 |
| `ALL` | 91.740 | 91.067 | **90.867** | 92.267 | 91.800 | 94.800 |

Sol preferred `R` in `5/15` cells, `C` in `4/15`, `ALL` in `3/15`, `P` in
`2/15`, and `S0` in `1/15`.

## Primary contrasts

Positive values favor the first named arm.

| Contrast | Aggregate | 95% exploratory CI | `dz` | Positive / negative | Accuracy | Coverage |
|---|---:|---:|---:|---:|---:|---:|
| `R-S0` | +2.067 | -0.308 to +4.441 | 0.482 | 9 / 6 | +2.533 | +2.200 |
| `C-S0` | +1.787 | -0.717 to +4.290 | 0.395 | 8 / 7 | +1.933 | +2.000 |
| `P-S0` | +0.410 | -1.149 to +1.969 | 0.146 | 8 / 7 | +0.933 | +0.133 |
| `ALL-S0` | +1.847 | -0.308 to +4.001 | 0.475 | 10 / 5 | +2.000 | +2.533 |
| `ALL-R` | -0.220 | -1.726 to +1.286 | -0.081 | 6 / 9 | -0.533 | +0.333 |

## All pairwise contrasts

The following table uses the direction shown in its first column.

| Contrast | Aggregate | `dz` | Accuracy | Coverage | Positive / negative |
|---|---:|---:|---:|---:|---:|
| `S0-R` | -2.067 | -0.482 | -2.533 | -2.200 | 6 / 9 |
| `S0-C` | -1.787 | -0.395 | -1.933 | -2.000 | 7 / 8 |
| `S0-P` | -0.410 | -0.146 | -0.933 | -0.133 | 7 / 8 |
| `S0-ALL` | -1.847 | -0.475 | -2.000 | -2.533 | 5 / 10 |
| `R-C` | +0.280 | 0.116 | +0.600 | +0.200 | 10 / 5 |
| `R-P` | +1.657 | 0.475 | +1.600 | +2.067 | 12 / 3 |
| `R-ALL` | +0.220 | 0.081 | +0.533 | -0.333 | 9 / 6 |
| `C-P` | +1.377 | 0.415 | +1.000 | +1.867 | 9 / 6 |
| `C-ALL` | -0.060 | -0.020 | -0.067 | -0.533 | 5 / 10 |
| `P-ALL` | -1.437 | -0.638 | -1.067 | -2.400 | 4 / 11 |

## Model and matter results

| Lane | `S0` | `R` | `C` | `P` | `ALL` |
|---|---:|---:|---:|---:|---:|
| Luna | 92.550 | **95.120** | 93.950 | 92.690 | 94.390 |
| Gemini | 93.480 | 93.450 | 93.160 | 93.060 | **94.570** |
| DeepSeek | 83.650 | 87.310 | **87.930** | 85.160 | 86.260 |

| Matter | `S0` | `R` | `C` | `P` | `ALL` |
|---|---:|---:|---:|---:|---:|
| H1 | 92.867 | 95.600 | 93.817 | 93.617 | **96.117** |
| H2 | **97.917** | 97.817 | 96.733 | 96.800 | 97.667 |
| H3 | **96.967** | 96.167 | 96.500 | 94.550 | 94.717 |
| H4 | 69.483 | **78.167** | 77.417 | 72.267 | 75.950 |
| H5 | 92.233 | 92.050 | 93.933 | **94.283** | 94.250 |

H4 remained the binding problem. All five DeepSeek audit answers repeated the
same material error: they rejected the 90-day unaccepted-counteroffer notice
rule unless a combined notice had already been sent. The supplied authority
states the opposite. The combined notice avoids a second notice; it does not
create the 90-day rule. No aid corrected this error.

## Checklist and manual findings

| Arm | Correct | Incorrect | Missing | Not applicable |
|---|---:|---:|---:|---:|
| `S0` | 108 | 11 | 12 | 1 |
| `R` | 112 | 8 | 10 | 2 |
| `C` | 111 | 10 | 10 | 1 |
| `P` | 108 | 9 | 14 | 1 |
| `ALL` | **114** | **7** | 10 | 1 |

The repaired support checks also did not separate the arms reliably. `C` and
`ALL` each had `8` correct and `1` missing. `S0` and `R` each had `7` correct,
`1` incorrect, and `1` missing. `P` had `6` correct, `1` incorrect, and `2`
missing.

All mechanically detected citations resolved to supplied material. Manual
review still found unsupported attribution, including some H3 claims assigned
to § 1002.12, and some overbroad FCRA statements. A resolving section label is
therefore not proof that the cited text supports the claim.

Full repaired, preserved, and introduced-content findings are in
`manual-review-v1.md`.

## Resources

Token values were reported only for Gemini and DeepSeek (`10/15` cells per
arm). Luna did not report token use. No provider reported cost.

| Arm | Mean words | Mean input tokens, reporting cells | Mean output tokens, reporting cells | Mean latency |
|---|---:|---:|---:|---:|
| `D0` | 569.0 | 16,670.9 | 1,944.4 | 22.660 s |
| `S0` | 410.5 | 18,470.1 | 1,774.9 | 16.072 s |
| `R` | 410.0 | 20,760.1 | 1,617.0 | 13.641 s |
| `C` | 400.8 | 23,241.7 | 2,034.0 | 14.663 s |
| `P` | 428.0 | 20,662.2 | 1,818.4 | 14.623 s |
| `ALL` | 399.2 | 27,975.3 | 1,797.5 | 17.137 s |

`ALL` used about `51.5%` more reported input tokens than `S0` but did not beat
`R`. The review burden was also high: `90` candidate answers and `15` detailed
five-way judgments required manual inspection.

## Advancement decision

No arm passes all frozen gates.

- `R` passes the point gains for aggregate, coverage, and accuracy. It fails
  the effect-size and positive-cell gates.
- `C` passes coverage and nonnegative accuracy only.
- `P` passes nonnegative accuracy only.
- `ALL` passes coverage, nonnegative accuracy, and the `10/15` positive-cell
  gate. It fails the aggregate-point and effect-size gates.
- Manual review adds a further stop condition. No arm reliably corrected the
  repeated material H4 timing error, and each arm preserved or introduced
  smaller procedural or source-support defects.

Decision: do not promote any direct-audit aid. Do not run a second repetition
of this screen. The evidence points away from adding more passive text to the
same audit call. A later experiment, if authorized, should test a narrow
output-time check for the few repeated rules instead of another broad packet.
