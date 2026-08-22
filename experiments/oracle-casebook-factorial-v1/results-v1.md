# Corrected-oracle casebook factorial v1 results

## Result

The playbook produced a useful but non-promoting signal. The clean rules did not produce a useful independent gain. The smallest supported packet from this run is the corrected oracle plus repaired casebook plus playbook. The rules-plus-playbook packet had the highest raw score, but its gain over the playbook packet was too small and unstable to justify the extra rules file.

All `60/60` candidate answers and `15/15` blinded four-way Sol Medium judgments completed. One Gemini call received a temporary `429` response and succeeded under the frozen one-retry rule. No candidate answer, judge result, or schema failed. No Opus call was made.

## Absolute scores

| Arm | Aggregate | Accuracy | Coverage | Actionability | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Casebook | 92.383 | 91.200 | 94.733 | 91.600 | 90.933 | 93.800 |
| Casebook + rules | 92.540 | 91.467 | 93.333 | 92.067 | 92.800 | 94.333 |
| Casebook + playbook | 94.247 | 93.667 | 95.533 | 93.933 | 94.467 | 93.067 |
| Casebook + rules + playbook | **94.923** | **94.200** | **96.000** | **95.600** | 93.933 | **94.533** |

Sol's direct preferences were six for casebook plus playbook, six for casebook plus rules plus playbook, and three for casebook plus rules. Casebook alone was never the four-way preference. There were no preference ties.

## Factorial effects

The rules main effect is the average of rules added without and with the playbook. The playbook main effect is the corresponding average for adding the playbook.

| Effect | Aggregate | 95% exploratory interval | dz | Coverage | Actionability |
|---|---:|---:|---:|---:|---:|
| Rules | +0.417 | -1.661 to +2.494 | 0.111 | -0.467 | +1.067 |
| Playbook | **+2.123** | **+0.322 to +3.925** | **0.653** | +1.733 | **+2.933** |
| Rules × playbook interaction | +0.520 | -2.709 to +3.749 | 0.089 | +1.867 | +1.200 |

The frozen aggregate screen was `0.723 dz`, and the coverage screen was `+2.0` points. Neither main effect passed both screens. The playbook actionability effect did pass the effect-size screen: `+2.933`, `dz 1.044`, with an exploratory interval of `+1.378` to `+4.489`.

## Direct contrasts

| Contrast | Aggregate | dz | Coverage | Actionability |
|---|---:|---:|---:|---:|
| Rules − casebook | +0.157 | 0.029 | -1.400 | +0.467 |
| Playbook − casebook | +1.863 | 0.676 | +0.800 | **+2.333** |
| Rules + playbook − casebook | +2.540 | 0.581 | +1.267 | +4.000 |
| Rules + playbook − rules | +2.383 | 0.431 | +2.667 | +3.533 |
| Rules + playbook − playbook | +0.677 | 0.170 | +0.467 | +1.667 |
| Playbook − rules | +1.707 | 0.311 | +2.200 | +1.867 |

The playbook-versus-casebook actionability contrast was `dz 1.064`, above the frozen effect-size screen. Its aggregate effect was just below the screen. Adding rules to the playbook produced only `+0.677` aggregate with `dz 0.170`.

## Model and matter pattern

The playbook main effect was `+1.510` for Luna, `-0.295` for Gemini, and `+5.155` for DeepSeek. The rules effect was small in every lane: Luna `+0.570`, Gemini `+0.505`, and DeepSeek `+0.175`.

The combined packet's largest matter advantage over casebook was H3, the accepted-counteroffer matter: `+6.917`. The rules-only packet's main loss was H4, the mixed-source FCRA matter: it scored `5.117` below casebook. This model-and-matter spread explains why the average rules effect is close to zero.

## Repaired evaluator checks

The new checks changed what the experiment could detect.

- H3 citation-validity check: casebook was correct in `1/3` lanes; rules `2/3`; playbook `3/3`; rules plus playbook `3/3`.
- H3 no-late-combined-notice check: casebook `2/3`; rules `2/3`; playbook `2/3`; rules plus playbook `3/3`.
- H4 provisional non-CRA disclosure check: casebook `1/3`; rules `0/3`; playbook `1/3`; rules plus playbook `2/3`.

The combined packet was the only arm that cleared every repaired H3 check. No arm reliably cleared the repaired H4 check. That is the most important remaining legal defect.

## Resource cost

| Arm | Mean words | Mean reported input tokens | Token cells | Mean latency |
|---|---:|---:|---:|---:|
| Casebook | 545.7 | 21,400.7 | 10/15 | 14.9 s |
| Casebook + rules | 506.5 | 24,401.8 | 10/15 | 21.7 s |
| Casebook + playbook | 639.8 | 24,077.4 | 10/15 | 21.2 s |
| Casebook + rules + playbook | 582.6 | 27,411.3 | 10/15 | 17.3 s |

Luna did not report tokens, so token means cover Gemini and DeepSeek only. No provider reported cost. Latency is noisy and was not part of the legal-quality aggregate.

The playbook added about `17.2%` more answer words and `12.5%` more reported input tokens than casebook alone. Adding rules to the playbook added another `13.8%` reported input tokens while reducing mean answer length and adding no reliable quality gain.

## Decision and next experiment

Do not promote the clean rules file. Do not promote the full rules-plus-playbook packet as a default. The evidence supports keeping casebook plus playbook as the leading small packet for a narrower repair test.

The next candidate should be a compact final-check card, not another broad rule summary. Add only four checks:

1. Do not send a combined counteroffer/adverse-action notice after acceptance or use. A combined notice belongs at the counteroffer stage.
2. A provisional non-CRA disclosure never replaces a later-required CRA adverse-action notice.
3. Complete the right-to-request-reasons procedure, including contact details, both 30-day steps, the 60-day request period, and written confirmation after oral reasons.
4. Do not shift a creditor-obtained consumer report into the applicant-incompleteness path.

Test this card against casebook plus playbook in the same answer call. Do not add a verifier call unless the same-call card fails.

## Limits

This is one generation per arm in 15 shared cells. The judge scored four answers in one blinded call per cell. Scores are high and have a ceiling effect. The intervals are exploratory. Do not pool these results with earlier experiments, and do not average them with a later Opus review.

Exact machine results are in `analysis-v1.json`. The legal defect review is in `manual-review-v1.md`.
