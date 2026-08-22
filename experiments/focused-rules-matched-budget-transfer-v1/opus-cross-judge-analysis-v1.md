# Cross-Judge Analysis — Focused Rules Matched-Budget Transfer, Version 1

- **Analysis date:** 2026-08-18
- **Analyst:** Claude Opus 5 (`claude-opus-5`)
- **Status:** Post-unblinding secondary analysis. Does not alter the frozen independent review, the primary review, or the recorded decision.

This is a secondary analysis of two already-frozen reviews. It re-reads the recorded scores; it regrades nothing, reruns no candidate answer, and changes no conclusion. The decision recorded in `results-v1.md` — that the focused-rules memo instruction does not advance — is unchanged. What changes is the account of *why*, and the confidence that belongs to each part of the result.

Inputs, by SHA-256:

- `analysis-v1.json` — `7c6842c9dd0397c06868c1fa45723ecd6313a609b6c60dd6850d45f6c55424e4`
- `opus-independent-review-v1.json` — `594065acf9c87bf3bb1b8409a061102c23ecc0fdebe80de7b479cfba43b2aabc`
- `withheld-arm-map-v1.json` — `2c50be52dc65e3cf2b9bb048576fd4dc6201a12cfddd50ae89d2d1c095f9c0aa`

Unit of analysis: the 12 lane x matter cells, each an `R-final minus G-final` aggregate. Standard deviations are population SDs over those cells.

## 1. The judges differ in gain, not in judgment

At the cell level the two reviews rank the experiment almost identically: **Pearson r = +0.846**, **10/12** sign agreement. The fitted relationship is

```
Sol  =  9.36 x Opus  +0.11      (Sol dispersion is 11.1x Opus)
```

This is a calibration difference, not a substantive one. Sol applies roughly a nine-fold gain to the same underlying signal, so its striking per-lane figures (DeepSeek `+2.987`, Gemini `-4.325`) are amplified readings of `+0.069` and `-0.181`. The reconciliation on `results-v1.md` recorded this as a magnitude disagreement; the cell-level correlation shows it is better described as one judge measuring in centimetres and the other in inches.

Divide the gain out and the two reviews converge on every question the protocol asks:

| Quantity | Sol | Opus |
|---|---|---|
| Overall effect, standardized | -0.082 SD | -0.124 SD |
| RB-11 versus other matters | -1.53 SD | -1.67 SD |

The same holds per dimension. Rescaling Sol's deltas by the fitted slope puts four of five dimensions in agreement, and the two that flip sign are both negligible on a common scale:

| Dimension | Sol R−G | Sol rescaled | Opus R−G | Agree |
|---|---|---|---|---|
| legal accuracy | -0.167 | -0.018 | -0.125 | yes |
| material issue coverage | -1.333 | -0.142 | -0.167 | yes |
| practical usefulness | -0.500 | -0.053 | +0.000 | yes |
| source support | -0.083 | -0.009 | +0.208 | **no** |
| communication quality | +0.833 | +0.089 | -0.083 | **no** |

Sol's headline communication gain of `+0.833` is `+0.089` in Opus units. **Neither judge found a real dimension effect.** The `results-v1.md` sentence reporting that the judges disagree about which dimension R helps is literally true but reads as a larger split than exists: it is a disagreement between two quantities that both round to zero.

## 2. The overall result is a null, not a negative

| Judge | Mean | SD | SEM | t | Range |
|---|---|---|---|---|---|
| Sol | -0.412 | 5.016 | 1.448 | **-0.28** | -10.15 to +9.85 |
| Opus | -0.056 | 0.453 | 0.131 | **-0.43** | -0.68 to +0.75 |

With n = 12, neither judge is remotely distinguishable from zero. The correct summary of the overall contrast is *no detectable effect*, with a slight negative lean that the data cannot support as real.

## 3. Two advancement gates do not measure what they appear to measure

**Gate 1 — the judges agree on the sign of overall `R-G`.** Because the two judges are correlated at r = 0.846, their overall means are strongly coupled. Under a true effect of exactly zero, two judges this correlated land on the same side of zero about **82%** of the time (`1/2 + arcsin(r)/pi`), not 50%. The gate therefore mostly measures whether the judges are calibrated to each other, and will rarely return `judge-dependent` when they are — regardless of whether any effect exists. In this run the gate passed on two nulls.

The gate is also fragile in the other direction. Sol's Luna cell is `+0.100`, effectively zero. Had it landed marginally negative, Sol's lane count would still have been met but nothing else would have changed; had Sol's overall mean crossed zero, the same evidence would have been labelled `judge-dependent`. A decision label should not pivot on a quantity that small.

**Gate 6 — the gain is large enough to justify the instruction.** This is written against raw aggregate points, a unit this run shows to be judge-specific by roughly an order of magnitude (11.1x). "Large enough" is not portable between judges in that unit.

**Recommendation for the next protocol:** express sign, agreement, and magnitude gates in standardized units (effect / within-judge SD), in ranks, or in per-cell sign counts. Add an explicit power or minimum-detectable-effect statement before freezing, so a null is recorded as a null rather than as a narrow negative.

## 4. The one replicated effect is matter-specific

| Matter | Sol mean | vs rest (SD) | Opus mean | vs rest (SD) | Lanes negative (Sol / Opus) | Opus ranks |
|---|---|---|---|---|---|---|
| RB-11 | -6.183 | -1.53 | -0.625 | -1.67 | 3/3 and 3/3 | [1, 2, 3] |
| RB-13 | +2.183 | +0.69 | +0.158 | +0.63 | 1/3 and 1/3 | [4, 8, 12] |
| CX-09 | +1.800 | +0.59 | +0.017 | +0.21 | 0/3 and 1/3 | [5, 7, 9] |
| CX-10 | +0.550 | +0.26 | +0.225 | +0.83 | 2/3 and 1/3 | [6, 10, 11] |

RB-11 is the only matter negative in **3 of 3 lanes under both judges**. It sits about **-1.6 SD** below the other matters under each judge independently, and under Opus its three cells are the three most negative of twelve — a sweep with probability **0.0045** by rank alone.

This is the finding the overall null conceals. The experiment is powered for matter-level effects and not for a global treatment effect; four matters across three lanes will keep producing overall nulls with a real signal inside them.

## 5. The mechanism is content, not volume

| | G | R |
|---|---|---|
| Mean memo words (cap 250) | 147.7 | 224 |
| Share of cap used | 59% | 90% |
| Cells where R memo is longer | — | 12 of 12 |

The focused instruction reliably produces about half again as much memo, in every cell. But the cell-level correlation between memo-length delta and outcome is **+0.310** — weakly *positive*. More memo content is mildly helpful on average, so RB-11's harm is not a crowding or budget effect.

It is a content effect, and it is legible directly from the frozen instruction text. The focused memo is told to *"identify material errors or irrelevant branches to avoid."* That rewards pruning. RB-11 is the one matter in the set whose correct answer required **preserving** an unresolved branch: the fixed facts never state applicant residence, so the community-property prong of 12 CFR 1002.5(d)(1) stays live for an applicant-specific inquiry even though the universal required field is impermissible. Two of three models pruned it. The treatment failed in precisely the way its own wording predicts.

**Transferable design rule:** an instruction that asks a model to discard irrelevant branches is unsafe on any matter whose correct answer is "this branch is unresolved on the given facts." A future version should pair the prune clause with an explicit instruction to preserve branches that the facts leave open.

## 6. Genuine judge divergence lands on the defective matters

Residuals from the fitted relationship isolate real disagreement from scale:

| Pair | Lane | Matter | Sol | Opus | Residual |
|---|---|---|---|---|---|
| PAIR-07 | deepseek | CX-09 | +3.250 | -0.250 | **+5.48** |
| PAIR-12 | gemini | CX-10 | -1.250 | +0.350 | **-4.64** |
| PAIR-09 | gemini | RB-11 | -10.150 | -0.650 | **-4.18** |
| PAIR-06 | deepseek | RB-13 | +9.850 | +0.750 | **+2.72** |
| PAIR-05 | deepseek | RB-11 | -4.250 | -0.675 | **+1.95** |

The largest residual falls on **CX-09**, the matter both reviewers independently flagged as containing an unresolved conflict between a fixed fact (the score threshold is the sole reason) and 12 CFR 1002.9(b)(2) with comment 9(b)(2)-4 (failure to achieve a qualifying score is not a sufficient specific reason). The judge divergence is not random noise; it is the matter defect propagating into two judges differently. That is confirmatory evidence for repairing CX-09 rather than re-scoring it.

## 7. The treatment never touched the binding constraint

Across all 24 answers, the weakest dimension for both arms was source support:

| Dimension | Mean level, both arms |
|---|---|
| source support | 7.98 |
| legal accuracy | 8.27 |
| communication quality | 8.42 |
| practical usefulness | 8.71 |
| material issue coverage | 8.88 |

The recurring defects were verification failures, not reasoning failures: a Regulation B official interpretation on "divorced or widowed" that does not exist in the loaded authority; a citation to 15 U.S.C. `1681a(k)(1)(A)(iv)`, where subparagraph (A) has no clauses; Supplement I comment `9(b)(2)-8` ("Automatic denial") used for the ECOA/FCRA non-substitution rule that lives at `-9`; and two answers citing the internal "matched rule summary" as though it were authority. All of these appeared on both arms. Memo structure does not address any of them.

**Candidate implied for the next experiment:** a citation-verification pass that checks every pinpoint against the loaded authority before the answer is shown. It targets the dimension both arms are actually worst at, it is deterministically checkable, and it is a mechanism rather than another prompt-wording contrast. It should be built as a bounded, disabled-by-default candidate and measured against this same frozen baseline.

## 8. What this analysis changes and does not change

Unchanged: the decision. The focused-rules memo instruction does not advance, and RB-11 remains the reason. Advancement gates 2, 5, and 6 still fail, and gate 3 still fails on the primary evidence.

Sharpened: the honest one-line result is **"overall null, with a large replicated harm on one matter traceable to an identifiable clause in the instruction,"** not "R is worse than G." The two reviews are far more concordant than their raw numbers suggest, and the protocol's sign-agreement gate deserves rewriting before it is relied on again.

---

Reproduce with the recorded input hashes above; all figures in this document are computed, none are transcribed by hand. The frozen artifacts `opus-independent-review-v1.json`, `opus-independent-review-v1.md`, and their manifest `opus-review-freeze-v1.json` are unmodified.
