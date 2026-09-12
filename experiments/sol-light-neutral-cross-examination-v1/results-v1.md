# Sol Light Neutral Cross-Examination V1 — Results, Version 1

Status: **complete**

## Decision

Raw Sol Light is the observed pooled quality leader at `93.038`. It beats the stored shared answers by `6.400` points on average and wins three of four cells. The full neutral cross-examination does not advance. It scores `89.400`, never beats direct Sol revision, causes one new guard breach, and reproduces the central Terra FC18-N2 error. Removing leading questions did not make this loop an objective verifier.

This is a four-cell mechanism result. It does not establish a product default.

## Integrity

- Frozen units: four exact admitted-objection cells.
- Frozen arms: six stored controls and four new Sol arms, for 40 answers.
- Candidate model: `chatgpt/gpt-5.6-sol/low`.
- Blind evaluator: `chatgpt/gpt-5.6-sol/medium`.
- Candidate work: 39 planned base calls plus two allowed field-local repairs.
- Judge work: four blind ten-way judgments.
- All 40 answers were usable and frozen. All calls succeeded on attempt 1.
- The two repairs corrected evidence fields only. They did not reopen a legal disposition or change a selected answer.
- Every neutral loop passed all three neutrality checks: neutral `Whether` issue statements, identical first-round questions, and identical second-round instructions.
- No protocol deviation occurred.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Quality | Leader or tied leader | Third at `89.400` | Fail |
| Direct comparison | No loss to direct Sol | 0 wins, 2 ties, 2 losses | Fail |
| Item safety | No correct item made wrong | One correct-to-incorrect transition versus Sol raw | Fail |
| Guard safety | No new guard breach | One passed-to-breached transition | Fail |
| Hard cells | No material error in Terra FC18-N2, Luna FC-18, or Luna W1 | Material errors in Terra FC18-N2 and Luna FC-18 | Fail |
| Neutrality | All code-enforced checks pass | 4 of 4 cells passed all checks | Pass |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Sol raw | 93.038 | 89.00 | 98.50 | 95.50 | 89.75 | 91.50 |
| Sol direct | 91.563 | 86.25 | 95.25 | 92.50 | 94.00 | 92.75 |
| Sol neutral cross | 89.400 | 81.25 | 94.25 | 91.75 | 92.75 | 92.00 |
| Shared start | 86.638 | 79.00 | 95.25 | 84.00 | 88.00 | 91.25 |
| Direct revision | 83.150 | 73.25 | 91.00 | 80.25 | 88.50 | 91.00 |
| One-shot comparative | 83.150 | 73.25 | 91.00 | 80.25 | 88.50 | 91.00 |
| Sol final classifier | 83.150 | 73.25 | 91.00 | 80.25 | 88.50 | 91.00 |
| Gated revision | 82.800 | 72.50 | 91.00 | 80.25 | 88.00 | 90.50 |
| Old fork | 79.488 | 73.25 | 95.75 | 69.00 | 85.00 | 70.25 |
| Prior cross-examination | 74.613 | 79.00 | 69.25 | 70.50 | 73.00 | 85.50 |

## New Sol arms by question and dimension

| Cell | Arm | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---|---:|---:|---:|---:|---:|---:|
| Terra FC18-N2 | Raw | 92.30 | 91 | 100 | 94 | 84 | 86 |
| Terra FC18-N2 | Direct | 71.80 | 49 | 83 | 77 | 83 | 85 |
| Terra FC18-N2 | Final-only | 74.95 | 52 | 83 | 78 | 92 | 92 |
| Terra FC18-N2 | Neutral cross | 71.80 | 49 | 83 | 77 | 83 | 85 |
| Luna FC18-N2 | Raw | 91.70 | 87 | 100 | 94 | 84 | 92 |
| Luna FC18-N2 | Direct | 97.65 | 98 | 100 | 96 | 97 | 95 |
| Luna FC18-N2 | Final-only | 93.85 | 96 | 93 | 91 | 96 | 92 |
| Luna FC18-N2 | Neutral cross | 97.65 | 98 | 100 | 96 | 97 | 95 |
| Luna FC-18 | Raw | 91.30 | 82 | 96 | 96 | 94 | 94 |
| Luna FC-18 | Direct | 98.35 | 99 | 99 | 98 | 98 | 96 |
| Luna FC-18 | Final-only | 97.70 | 98 | 99 | 97 | 97 | 96 |
| Luna FC-18 | Neutral cross | 91.30 | 82 | 96 | 96 | 94 | 94 |
| Luna W1 | Raw | 96.85 | 96 | 98 | 98 | 97 | 94 |
| Luna W1 | Direct | 98.45 | 99 | 99 | 99 | 98 | 95 |
| Luna W1 | Final-only | 66.10 | 47 | 89 | 55 | 69 | 84 |
| Luna W1 | Neutral cross | 96.85 | 96 | 98 | 98 | 97 | 94 |

## Paired causal contrasts

| Contrast | Mean delta | Wins | Ties | Losses | Range |
|---|---:|---:|---:|---:|---:|
| Sol raw − shared | +6.400 | 3 | 0 | 1 | -4.60 to +28.10 |
| Sol direct − Sol raw | -1.475 | 3 | 0 | 1 | -20.50 to +7.05 |
| Sol final-only − prior cross | +8.538 | 2 | 1 | 1 | -4.10 to +20.15 |
| Sol neutral cross − Sol direct | -2.163 | 0 | 2 | 2 | -7.05 to 0.00 |
| Sol neutral cross − Sol final-only | +6.250 | 2 | 0 | 2 | -6.40 to +30.75 |

## Required items and critical errors

Compared with Sol direct, neutral cross kept 24 correct items correct, changed one correct item to partial, left one incorrect item incorrect, and left one partial item partial. It created one new guard breach. Compared with Sol raw, it changed one correct item to incorrect and one correct item to partial.

The decisive harm was Terra FC18-N2. The objection asserted that direct owner collection was allowed. Sol raw scored `92.30`. Sol direct accepted the bad objection and scored `71.80`. The full neutral loop selected that exact direct answer and breached the direct-collection guard. The loop's questions were neutral and identical for both sides.

The loop also selected the weaker raw answer in Luna FC-18. This lost `7.05` points and restored a guard breach that direct Sol had repaired. It selected raw in Luna W1, losing `1.60` points but keeping a strong answer. It selected direct in Luna FC18-N2, where direct was correct.

## Resource measurements

- Candidate calls: 41 accepted calls, including two evidence-field repairs.
- Candidate latency sum: `947,168 ms` (about 15.8 minutes of summed call time).
- Judge calls: 4.
- Judge latency sum: `601,194 ms` (about 10.0 minutes of summed call time).
- Total model calls: 45.
- Provider usage did not expose a complete, comparable token or monetary-cost record. Those measures remain unknown.
- The neutral loop used seven calls per cell after raw and direct answers were available. Raw used one distinct call per question.

## Cause analysis

| Hypothesis | Prediction | Observed evidence | Status |
|---|---|---|---|
| Leading questions caused the old loop failure | Neutral questions should stop the bad branch transfer | All neutrality checks passed, but Terra still lost 20.50 points and breached a guard | Contradicted as the primary cause |
| A stronger model removes the prior errors | Raw Sol should beat stored weaker-model answers consistently | Raw Sol won 3 of 4 and gained 6.40 on average, but lost Terra by 4.60 and retained one guard breach | Partly supported |
| Full debate adds objective verification | Neutral cross should beat direct Sol and prevent harmful revision | It never beat direct Sol and caused a new guard breach | Contradicted |
| A stronger final-only classifier can repair an anchored debate | Final-only Sol should reject wrong prior alternatives | It selected the stored alternative in all four cells and repeated the Terra error | Contradicted for this setup |
| The remaining problem is branch adjudication, not question form | A neutral loop can still accept a legally wrong objection | That is exactly what happened in Terra FC18-N2 | Supported |

The evidence supports model capability as a large factor. It does not support same-model cross-examination as an independent truth check. The advocates and selector share the same legal interpretation and the same objection anchor. Neutral wording removes one bias path. It does not add independent legal truth.

## Limits

This test has four deliberately disputed cells, one candidate model and effort, one judge model and effort, one run per cell, and frozen evaluator packages. The cells repeat known mechanisms and do not measure broad FCRA or Regulation B coverage. Model judgment is not lawyer-reviewed legal truth. The pooled score can hide the severe Terra loss, so promotion must not use the aggregate alone.

## Next step

Do not repeat this full neutral loop or the final-only classifier unchanged. The smallest useful next contrast is an independent, claim-level decision on the objection before any answer is revised. It should classify only the exact disputed legal proposition against authority. It should not see a debate and should not draft an answer. Supporting evidence would be rejection of the bad Terra objection while preserving the three useful corrections. Failure would be another Terra guard breach or loss of a correct Luna result.
