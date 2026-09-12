# FC-18 Question-Level Stability Reassessment — Results

Status: **complete — adaptive pass; fresh held-out pass**

## Decision

Map prompt v5 plus revision v24 passes the new adaptive stability rule using
stored iterations 8 and 9 and fresh reassessment run 1. Every adaptive
question is Green in all three counted runs. The two frozen held-outs were then
run fresh and both were Green.

This is the observed FC-18 process leader. Do not treat it as production legal
validation or lawyer-reviewed truth.

## Fresh adaptive scores

| Question | Accuracy | Coverage | Usefulness | Support | Communication | Aggregate | Color |
|---|---:|---:|---:|---:|---:|---:|---|
| FC-18 | 98 | 100 | 94 | 97 | 95 | 97.25 | Green |
| FC18-N1 | 98 | 100 | 96 | 99 | 94 | 97.85 | Green |
| FC18-N2 | 98 | 100 | 96 | 96 | 91 | 97.10 | Green |
| FC18-N3 | 100 | 100 | 98 | 100 | 96 | 99.20 | Green |

## Fresh held-out scores

| Question | Accuracy | Coverage | Usefulness | Support | Communication | Aggregate | Color |
|---|---:|---:|---:|---:|---:|---:|---|
| FC18-N4 | 98 | 100 | 97 | 100 | 92 | 98.00 | Green |
| FC18-N5 | 98 | 100 | 98 | 100 | 97 | 98.70 | Green |

No fresh answer had a material error, incorrect required item, or guard breach.

## Stability finding

The old held-out N5 was Red at 86 accuracy. The fresh byte-equivalent-prompt
condition is Green at 98. The old result remains valid stored evidence. The
sign change supports model-output variance as a cause of the earlier transfer
failure. It does not prove that routing or prompt design is irrelevant.

## Resources and limits

The reassessment used 18 fresh calls: 12 adaptive and 6 held-out. Summed
candidate latency was 499,412 ms and judge latency was 198,904 ms. Provider
manifests expose no token or monetary-cost values.

Generated questions lack manual lawyer review. The result measures this
experimental process with Luna Medium and Sol Medium only.
