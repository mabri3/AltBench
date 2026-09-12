# FC-13 Question-Level Stability Reassessment — Results

Status: adaptive pass; held-out fail.

The selected adaptive prompt is map-v17 with revision v24.

- Map hash: `747f1e537bb10000f12602872151adb08026d7a0c7cf8de6610f528e2171821c`
- Revision hash: `42971c18a3539e2193e743fd5ef50ab23ed1d63115a936547de77b61668566ff`
- Evidence window: stored runs 24 and 25 plus fresh reassessment run 1.

## Fresh adaptive run

| Question | Accuracy | Coverage | Usefulness | Support | Communication | Aggregate | Color |
|---|---:|---:|---:|---:|---:|---:|---|
| FC-13 | 92 | 91 | 94 | 96 | 93 | 92.85 | Yellow |
| FC13-N1 | 99 | 98 | 97 | 99 | 95 | 97.95 | Green |
| FC13-N2 | 98 | 100 | 96 | 99 | 91 | 97.55 | Green |
| FC13-N3 | 99 | 100 | 97 | 99 | 94 | 98.35 | Green |

The fresh run had no material error, guard breach, or incorrect
outcome-determinative item. Across the exact three-run window, every question
was Green at least once and all other results were Green or Yellow.

## Frozen held-outs

| Question | Accuracy | Coverage | Usefulness | Support | Communication | Aggregate | Color |
|---|---:|---:|---:|---:|---:|---:|---|
| FC13-N4 | 72 | 92 | 68 | 94 | 78 | 80.10 | Red |
| FC13-N5 | 66 | 86 | 70 | 90 | 78 | 76.60 | Red |

N4 used the furnisher's receipt as the start of the incorporated 30-day
period. N5 reopened the fixed address fact and failed to conclude that the
direct-dispute duty was triggered. These are held-out transfer failures. They
do not change the adaptive pass or authorize adaptation in this version.

Generated neighbor questions and model references are experimental coverage
tools. They are not lawyer-reviewed legal truth.
