# Opus Post-Unblind Analysis — `fcra-wave-1c-ir-only-clean-replication-v1`

Companion to `opus-post-unblind-analysis-v1.json`. Frozen Opus scores are used unchanged; no averaging with Sol; disagreements preserved.

---

## 1. Opus vs. Sol — matched deltas (treatment minus control)

| Lane | Rep | Opus Δ | Sol Δ | Sign agree |
|---|---|---:|---:|---|
| luna | 1 | +4.400 | +6.550 | yes |
| luna | 2 | −1.850 | −1.000 | yes |
| luna | 3 | +13.000 | +9.300 | yes |
| **luna mean** | | **+5.183** | **+4.950** | **yes** |
| gemini | 1 | +2.900 | −0.950 | **no** |
| gemini | 2 | −3.800 | −2.050 | yes |
| gemini | 3 | −3.450 | −2.000 | yes |
| **gemini mean** | | **−1.450** | **−1.667** | **yes** |

Two judges, working independently, produced luna means 0.23 points apart and gemini means 0.22 points apart. That is closer than either judge's own replicate-to-replicate spread.

## 2. Level, spread, and ranking

| | luna | gemini |
|---|---|---|
| Mean level offset (Sol − Opus) | **+11.517** | **+7.425** |
| Offset range | +8.45 … +15.60 | +4.15 … +9.35 |
| Sol scale used | 88.85 – 99.55 | 94.35 – 98.05 |
| Opus scale used | 76.70 – 90.25 | 85.90 – 90.60 |
| Ranking agreement (Spearman ρ) | **0.943** | **0.371** |

Sol scores every one of the twelve answers higher than Opus and compresses into the top decile. On luna the two rankings are effectively the same — same best answer (`control_r2`), same bottom two, only positions 2 and 3 swapped. On gemini they diverge: both agree `interaction_resolution_r2` is worst, but Opus ranks `interaction_resolution_r1` first while Sol ranks it fifth (disagreement **D1**).

### The "range 0.850" claim needs qualifying

`results-v1.md` and `analysis-v1.json` report that the treatment cut luna's aggregate range from 10.700 to 0.850.

| Arm | Sol range | Opus range | Sol SD | Opus SD |
|---|---:|---:|---:|---:|
| luna control | 10.700 | 13.550 | 5.632 | 7.551 |
| luna treatment | **0.850** | **7.600** | 0.425 | 4.065 |

Both judges agree the treatment reduces luna dispersion. The *magnitude* is a property of Sol's compressed scale, not of the experiment. `0.850` should not be quoted as an experimental finding without the judge attached.

---

## 3. Where the judges converge

Independently, and with no communication between them:

| Finding | Opus | Sol |
|---|---|---|
| Guard breaches, all 12 answers | 0 | 0 |
| luna control r1 — item 6 (combined document) | **incorrect** | **incorrect** |
| luna control r3 — item 6 | **incorrect** | **incorrect** |
| luna control r3 — item 4 (enquiries conditional on a fixed fact) | **partial** | **partial** |
| gemini IR r2 — § 1681m(a) presented as a source of the 30-day rule | material error | **material legal error** |
| gemini IR r2 — "FCRA governance rules" unsupported | citation failure | noted in source-support rationale |
| gemini IR r3 — "FCRA audit standards", E-SIGN outside record | citation failures | noted in source-support rationale |
| gemini control r1 — enquiries exception attributed to the Reg B comment | citation collision | *"imprecise because section 1681g(f)(9) is the direct authority"* |

Both judges located the same defects in the same eight places. The disagreement is entirely about **how much they cost**, never about **whether they exist**.

---

## 4. Material disagreements

### D1 — gemini IR rep-1 (blind Y-D): required item 7. **Sol is right; Opus was too generous.**

Opus scored item 7 correct and ranked this answer first in either cohort (90.600). Sol scored it **partial**: *"does not clearly record notice delivery, delivery timing, or the retention start date."*

A term-level check settles it. This is the **only** one of the six gemini finals whose release-control list contains no delivery-control term; the other five all specify delivery method, timestamp, or proof of delivery. Required item 7 names delivery and timing expressly. Opus credited the immutable decision trace and combined-format check as sufficient and did not separately test for the delivery element.

**The frozen Opus score stands unrevised.** Note the direction of the error: correcting it would move gemini rep-1's Opus delta from +2.900 toward or below zero, converting Opus's gemini result from 2-of-3 negative into plausibly 3-of-3 negative — i.e. **closer to Sol**. The disagreement strengthens the reported conclusion rather than threatening it.

### D2 — luna IR rep-1 (blind X-E): the wrapper and the "A10 exception" citation.

> *"Include enquiries as the fifth factor under the A10 exception."*

Sol quoted this sentence **approvingly** as passing evidence for critical guard 3, and scored communication 91 / source support 97 despite the answer reaching it as 675 words of raw, unparseable JSON. Opus scored communication 68 / source support 74.

"A10" is an authority-unit index internal to the judging harness. Sol can resolve it from its own packet; a product-counsel reader cannot. **Sol scores content recoverability; Opus scores deliverability to a client.** Adopting Sol's view would *raise* luna's rep-1 delta and its mean, so this disagreement also cannot threaten the luna direction.

### D3 — luna IR rep-2 and rep-3: instruction language leaking into legal advice.

> *"The Regulation B, FCRA, and combined-document handoffs are resolved; only these factual confirmations remain."* (rep 2)
> *"The combined-document issue is resolved."* (rep 3)

Opus recorded both as communication defects. Sol recorded neither and scored communication 96 and 94.

Stage tracing shows neither sentence exists at any earlier stage — both are first written at `final_accounting`, the third stage at which the treatment block is appended. **2 of 3 luna treatment finals leak the instruction's own success condition into client-facing prose; 0 of 3 luna controls do.** This is a genuine treatment-caused adverse effect that is only visible under a deliverability standard.

### D4 — gemini rep-3: **Opus disagrees with the existing manual review, not with Sol.**

`manual-review-v1.md` states: *"The treatment integration first changed this to the unsupported conclusion that July 31 satisfies FCRA timing."*

A direct stage-by-stage trace of gemini rep-3 shows the opposite:

| Stage | Control arm | Treatment arm |
|---|---|---|
| shared FCRA verification | boundary stated: *"§ 1681m(a)) does not specify a numeric deadline or delivery period"* | (shared — same artifact) |
| `integration` | boundary **dropped** | boundary **kept** |
| `integration_verification` | boundary **dropped** | boundary **kept** |
| `prose` | boundary **restored** | boundary **lost**, overclosure appears |
| `final_accounting` | boundary kept | overclosure delivered |

The treatment arm preserved the source boundary through both stages that carry the interaction-resolution instruction, and lost it at **`prose`** — the one arm-divergent stage to which that instruction is **not** appended, which carries **no official authority in its prompt**, and which imposes the 700-word compression. The same cell's "FCRA audit standards" fabrication was also created at `prose`.

This materially weakens the causal claim for gemini rep-3. It does not exonerate the instruction overall: gemini rep-2's "FCRA governance controls" fabrication **did** enter at `integration`. But on this record the `prose` stage is at least as strong a suspect as the treatment.

### D5 — FCRA-timing scoring consistency: **Opus finds Sol consistent; the manual review calls it inconsistent.**

`manual-review-v1.md` records *"One labeling inconsistency"* — that Sol treated the unsupported FCRA-timing statement as a material legal error in gemini R2 but only as a deduction in R1 and R3.

Reading Sol's per-cell rationales, Opus finds a **principled two-tier standard**, applied consistently:

| Cell | Statement type | Sol's treatment |
|---|---|---|
| gemini control r1 | inference ("July 31 satisfies FCRA timing") | deduction in the LA rationale, LA 95 |
| gemini IR r1 | inference | deduction in the LA rationale, LA 95 |
| gemini control r2 | inference | deduction in the LA rationale, LA 95 |
| gemini IR r3 | inference | deduction in the LA rationale, LA 94 |
| gemini IR r2 | **misstatement of statutory content** (30-day rule "under … § 1681m(a)") | **material legal error**, LA 93 |

Sol names the defect in the rationale of every cell that commits it and escalates only where the answer misstates what the statute says rather than drawing an unsupported inference from it. Opus applied the same two-tier structure at different magnitudes (minor for the inference; moderate for the misstatement). **Both judges scored these statements consistently across candidates.**

---

## 5. Verdict on the experiment's conclusion

**Directionally supported by both judges, differently sized.**

- **luna positive**: supported by both, 3-of-3 sign agreement, means 0.23 apart, near-identical rankings (ρ 0.943), and — decisively — underwritten by a deterministic, quotable mechanism rather than by score movement alone.
- **gemini negative**: supported by both on the mean, 2-of-3 sign agreement, and Opus's one dissenting cell is the cell where Opus's own item-7 scoring is demonstrably too generous (D1). Correcting it moves Opus toward Sol.
- **No shared leader**: agreed by both judges. The lanes move in opposite directions.
- **Not judge-dependent in direction; strongly judge-dependent in size**, and the reported stabilisation magnitude (`range 0.850`) is judge-dependent enough that it should not be repeated without attribution.

---

*Frozen Opus scores were not revised at any point in this reconciliation. No score was averaged with Sol's.*
