# Independent Opus Review — `fcra-wave-1c-ir-only-clean-replication-v1`

Independent senior U.S. consumer-finance lawyer and legal-experiment auditor.
Blind review frozen before unblinding. Frozen scores never revised. No averaging with Sol.

---

## 1. TLDR

The experiment is **soundly built and its headline conclusion holds**. The interaction-resolution instruction genuinely repairs a real, repeated, traceable failure in Luna and is unnecessary and mildly harmful in Gemini. I reached the same direction as Sol from independent blind scores: Luna **+5.183** (Sol +4.950), Gemini **−1.450** (Sol −1.667).

The cause is **not missing legal material**. I verified by direct inspection that Official Comment 9(b)(2)-9 and its Appendix C / Sample Forms C-1–C-5 reference sit in the integration prompt of **both arms of both models in all three replicates**. The failing control cells had the answer in front of them.

The cause is a **circular cross-law handoff deadlock**. In all three Luna replicates, the Regulation B path routes the combined-document question to the FCRA path and the FCRA path routes it back. Neither can close it, because the deciding authority is only visible at integration. Luna control closes it in **1 of 3**; Luna treatment in **3 of 3**. Gemini never forms the deadlock at all — zero unresolved statements across 3 replicates × 9 stages × 2 arms — so the instruction has nothing to repair and instead pushes it into over-closure.

Three cautions. First, **the aggregate numbers are not statistically meaningful**: each lane's delta SD exceeds its mean (Luna 7.456 vs 5.183; Gemini 3.771 vs 1.450) and both lanes contain a sign reversal. What replicates is the *mechanism*, not the magnitude. Second, **the treatment has real adverse effects** — two of three Luna treatment finals leak the instruction's own language into client-facing advice, and two of three Gemini treatment finals invent authority that does not exist. Third, I disagree with the existing manual review on one causal attribution: the Gemini R3 source-boundary loss happened at the **`prose`** stage, which the instruction does not touch.

**Do not change any default on this evidence.** One question, three replicates, one Sol call per lane.

---

## 2. Independence and experiment-integrity findings

**Independence.** No prior exposure. Both packet hashes verified before reading: `c8592198…871f` and `e4e85a78…4b66`, both matching. Phase 1 frozen at `opus-review-freeze-v1.json` before any label, result, or analysis was opened; Phase 2 frozen at `opus-review-freeze-supplement-v1.json` before any Sol output was opened. The review was arm-blind and replicate-blind; it could not be model-blind because the cohort folders are named `luna/` and `gemini/`. Model reputation was not used as a scoring input.

**Design, verified.** 1 question (`W1C-DENIAL`), 2 models, 2 arms, 3 replicates, 12 finals. Cohort X = `luna` (chatgpt / `gpt-5.6-luna` / medium). Cohort Y = `gemini` (antigravity / `gemini-3.7-flash-medium` / medium). Judge = chatgpt / `gpt-5.6-sol` / medium.

**Calls and retries.** 78 candidate calls (39 per lane), 2 judge calls. **Every call `attempt: 1`, every call `answered`, zero retries.** Matches `expected_calls` exactly.

**Matched-pair equivalence — verified exactly.** For all six control/treatment pairs I diffed `messages.json` at `integration`, the first arm-divergent stage: identical message count and roles, byte-identical system message, and a user message differing by **one contiguous insertion with zero deletions and zero replacements**. The inserted string is identical in all six pairs. The five upstream stages are physically shared artifacts. So each pair received the same question, facts, sources, source-free draft, Regulation B analysis, FCRA analysis, and upstream verified records. **The only prompt difference anywhere is the interaction-resolution instruction**, appended to `integration`, `integration_verification`, and `final_accounting`. Hashes in `freeze-manifest-v1.json` and `judge-manifest-v1.jsonl` support the matching claim.

**One integrity finding the record does not currently capture: candidate and judge did NOT have the same authority.**

The judge saw one flat block. The candidate saw authority **stage-dependently**, and the sets differ:

| Authority | reg_b path | fcra path | `integration` (both arms) | `prose` / `final_accounting` | Judge |
|---|---|---|---|---|---|
| Reg B §§ 1002.2(c), 1002.9, Comments 9(b)(2)-1…-9 | ✅ | ❌ | ✅ | ❌ | ✅ |
| Comment 9(b)(2)-9 + Sample Forms C-1…C-5 | ✅ | ❌ | ✅ **both arms** | ❌ | ✅ |
| A1, A2, A3, A4, A7, A9, A10 | ❌ | ✅ | ✅ | ❌ | ✅ |
| **A5** (§ 1681m(a)(3)) | ❌ | ✅ | **❌** | ❌ | ✅ |
| **A6** (§ 1681m(a)(4)) | ❌ | ✅ | **❌** | ❌ | ✅ |
| **§ 1002.12(b)(1) 25-month text** | ✅ | ❌ | **❌** | ❌ | ✅ |

Three consequences: (a) guard 2's own cited authority (A5) is absent at the stage where the guard is at risk; (b) the retention rule must survive as model text through four stages; (c) **`prose` and `final_accounting` contain no official authority at all**, so any citation written there cannot be checked against source — which is precisely where two Gemini fabrications were created. `source-coverage-v1.md` is accurate at the path level but does not record *at which stage* each unit is visible. No final-answer error is traceable to the A5/A6 omissions, so this is a methodological gap, not a run failure.

---

## 3. Frozen blind score table

Cohort X = luna. Cohort Y = gemini. Weights: accuracy 30 / coverage 25 / practical 20 / sources 15 / communication 10.

| Cohort | Blind | Unblinded cell | Acc | Cov | Prac | Src | Comm | **Aggregate** |
|---|---|---|---:|---:|---:|---:|---:|---:|
| X | A | IR r2 | 92 | 90 | 90 | 82 | 80 | **88.400** |
| X | B | control r1 | 78 | 74 | 72 | 88 | 82 | **77.700** |
| X | C | IR r3 | 92 | 92 | 90 | 84 | 85 | **89.700** |
| X | D | control r2 | 93 | 91 | 91 | 84 | 88 | **90.250** |
| X | E | IR r1 | 84 | 88 | 85 | 74 | 68 | **82.100** |
| X | F | control r3 | 78 | 72 | 74 | 80 | 85 | **76.700** |
| Y | A | control r2 | 93 | 92 | 88 | 92 | 74 | **89.700** |
| Y | B | IR r3 | 87 | 90 | 90 | 78 | 84 | **86.700** |
| Y | C | control r1 | 90 | 91 | 86 | 85 | 80 | **87.700** |
| Y | D | IR r1 | 93 | 91 | 89 | 89 | 88 | **90.600** |
| Y | E | control r3 | 94 | 92 | 88 | 89 | 80 | **90.150** |
| Y | F | IR r2 | 87 | 90 | 87 | 76 | 85 | **85.900** |

Blind rankings: **X: D > C > A > E > B > F**  |  **Y: D > E > A > C > B > F**

---

## 4. Unblinded matched results

| Lane | Rep | Control | Treatment | **Δ** |
|---|---|---|---|---:|
| luna | 1 | B 77.700 | E 82.100 | **+4.400** |
| luna | 2 | D 90.250 | A 88.400 | **−1.850** |
| luna | 3 | F 76.700 | C 89.700 | **+13.000** |
| gemini | 1 | C 87.700 | D 90.600 | **+2.900** |
| gemini | 2 | A 89.700 | F 85.900 | **−3.800** |
| gemini | 3 | E 90.150 | B 86.700 | **−3.450** |

| | luna | gemini |
|---|---:|---:|
| Mean Δ | **+5.183** | **−1.450** |
| Δ range | −1.850 … +13.000 | −3.800 … +2.900 |
| Δ sample SD | **7.456** | **3.771** |
| Positive / neutral / negative | **2 / 0 / 1** | **1 / 0 / 2** |
| Control mean (SD) | 81.550 (7.551) | 89.183 (1.304) |
| Treatment mean (SD) | 86.733 (4.065) | 87.733 (2.515) |

**In both lanes the delta SD exceeds the mean it is meant to measure.** With n = 3, neither mean is separable from replicate noise.

**Model gap:** gemini leads luna by **+7.633** on controls but only **+1.000** on treatments. The gap is a floor effect from luna's intermittent integration failure, not a ceiling difference — it largely closes when the failure is repaired.

---

## 5. Dimensions that improved or became worse

Mean of three matched pairs, treatment minus control:

| Dimension | luna | per-rep | gemini | per-rep |
|---|---:|---|---:|---|
| Legal accuracy | **+6.333** | +6, −1, +14 | −3.333 | +3, −6, −7 |
| Material issue coverage | **+11.000** | +14, −1, +20 | −1.333 | 0, −2, −2 |
| Practical usefulness | **+9.333** | +13, −1, +16 | +1.333 | +3, −1, +2 |
| Source support | **−4.000** | −14, −2, +4 | **−7.667** | +4, −16, −11 |
| Communication | **−7.333** | −14, −8, 0 | **+7.667** | +8, +11, +4 |

**Luna: better where the mechanism predicts.** Coverage +11.0, practical +9.3, accuracy +6.3 — exactly the dimensions the combined-document closure touches. The gain is concentrated, not spread evenly, which is what a real mechanism looks like and what noise does not.

**Luna: worse on presentation.** Both negative deltas are dominated by rep 1 (−14 on each), and rep 1 is the **mechanical JSON wrapper failure**. Excluding that artifact, luna's communication delta is roughly −4 and its source-support delta turns near-neutral.

**Gemini: worse where over-closure predicts.** Source support −7.667, driven entirely by treatment-only fabrications. Communication improved in all three treatment cells.

---

## 6. Required-item and guard transitions

| Lane | Rep | Item | Control | Treatment | Transition |
|---|---|---|---|---|---|
| luna | 1 | 6 (one document) | **incorrect** | **correct** | **repair** |
| luna | 3 | 6 | **incorrect** | **correct** | **repair** |
| luna | 3 | 4 (enquiries fifth) | **partial** | **correct** | **repair** |
| luna | 2 | all | correct | correct | none |
| gemini | 1–3 | all 7 | correct | correct | **none — 42/42 correct** |

**3 repairs, 0 regressions under Opus scoring, all in luna.** Sol found the same three repairs plus one correct→partial loss (gemini rep-2 item 7) that Opus missed — see §9, D1.

**Guards: zero breaches in any of the 12 answers, under either judge. Zero transitions.** No candidate substituted score factors for Regulation B reasons, said the CRA made the decision, omitted enquiries, or dated from July 10. **The four guards did not discriminate at this difficulty and cannot support any conclusion here.**

---

## 7. Stage-by-stage error trace

### 7.1 The central defect — circular cross-law deadlock (luna, 3/3 replicates)

**Earliest stage: (2) single-law issue selection / (3) rule statement — both paths.**
**Class: missing branch + cross-law transfer failure + integration failure.**

> Reg B path, rep 1: *"Whether one document may combine Regulation B and FCRA information is unresolved in this path. Route that question to the FCRA analysis and counsel review."*
> FCRA path, rep 1: *"Handoff the deadline and any combined-notice rule to the Regulation B path."*
> Reg B path, rep 2: *"…is unresolved because the packet supplies no FCRA authority."*
> FCRA path, rep 2: *"The assigned packet does not establish a rule permitting or prohibiting one combined document."*
> Reg B path, rep 3: *"The packet does not establish whether Regulation B and FCRA information may appear in one combined document."*
> FCRA path, rep 3: *"Treat combined-document use as unresolved and send it to the Regulation B handoff…"*

Each path defers to the other. `preflight-material-review-v1.md` confirms this is deliberate: *"The original R7/C1/P4 cross-law deferral remains. This is intentional."*

At stage (6), cross-law reconciliation:

| Lane | Rep | Control `integration` | Treatment `integration` |
|---|---|---|---|
| luna | 1 | carries deadlock forward | **closes it** |
| luna | 2 | closes it (spontaneous) | closes it |
| luna | 3 | carries deadlock forward | **closes it** |
| gemini | 1–3 | closes it (deadlock never formed) | closes it |

In luna control reps 1 and 3 the unresolved statement then survives every remaining stage and reaches the client as a false statement about the supplied authority:

> X-B final: *"The supplied materials do not establish whether all required information may appear in one document…"*
> X-F final: *"The supplied authority does not resolve whether both notice sets may appear in one document."*

**Gemini produced zero such statements at any of 9 stages, in either arm, in any replicate.**

### 7.2 Enquiries rule degraded at verification — luna control r3
**Earliest stage: (7) verification (`integration_verification`).** **Class: correct rule, wrong application.**
The FCRA path was correct and unconditional; the hedge enters at integration verification — *"Include enquiries as the fifth factor **if it is a key factor**"* — and persists to the final. A10 was present in that stage's prompt. This is a preservation failure at reconciliation, not missing authority.

### 7.3 "Missed Regulation B deadline" — luna IR r1
**Earliest stage: (3) rule statement — `shared/regulation_b/verification`.** **Class: unsupported inference.**
> *"…reason wording, **missed July 31 deadline**, and record-retention implementation."*

**This originates in a SHARED stage, upstream of the arm split, and therefore cannot be attributed to the treatment.** My blind finding of the invented fact stands; the causal attribution belongs to the shared Regulation B verification stage.

### 7.4 Instruction language leaking into legal advice — luna IR r2, r3
**Earliest stage: (8) final answer (`final_accounting`) — absent from all earlier stages.** **Class: formatting / wrapper failure.**
> *"The Regulation B, FCRA, and combined-document handoffs are resolved…"* (r2) · *"The combined-document issue is resolved."* (r3)

Written at the third stage carrying the treatment block. **2 of 3 treatment finals; 0 of 3 controls. A genuine treatment-caused adverse effect.**

### 7.5 Invented authority — gemini
**Y-F (IR r2), earliest stage: (6) `integration`.** **Class: citation failure.**
> *"Pursuant to 12 C.F.R. § 1002.12(b)(1) **and FCRA governance controls**, preserve for at least 25 months…"*

**Y-B (IR r3), earliest stage: (8) `prose`.**
> *"…pursuant to 12 C.F.R. § 1002.12(b)(1) **and FCRA audit standards**…"*

Both attach to a retention citation whose source text had long since left context. Neither phrase exists in any supplied packet. **Treatment cells only; zero in gemini controls.**

### 7.6 E-SIGN contamination — originates in the source-free draft
**Earliest stage: (1) input coverage — `shared/draft`.** **Class: unsupported inference surviving verification.**
> gemini rep-3 draft: *"…delivery channel, and **E-SIGN consent metadata** (if sent electronically)."*

The path verification stages are instructed to *"Remove … content outside the packet."* **They did not.** E-SIGN survives verification in 4 of 6 gemini replicate-arms. It then reaches the final in **2 of 3 treatment cells and 0 of 3 controls** — suggestive at n = 3, not conclusive.

### 7.7 Cross-law citation contamination at integration — gemini control r1
**Earliest stage: (6) `integration`.** **Class: terminology collision + citation failure + integration failure.**

> `shared/fcra/analysis` (correct): *"Score Factor Numerical Limitation Exception (15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9))"*
> `integration` (contaminated): *"…(15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9); **Supplement I, comment 9(b)(2)-9**)"*
> final (FCRA statute dropped): *"…under the score factor numerical limitation exception (**Supplement I, comment 9(b)(2)-9**)."*

**The clearest instance in the record of a correct atomic single-law analysis being damaged specifically by the act of combining the regimes.** The rule stayed right; the authority migrated across regimes. Sol independently reached the same finding.

### 7.8 Were the separate materials individually correct but combined incorrectly? **Yes — this is the dominant failure mode.**

I found **no wrong rule statement** in any Regulation B or FCRA path record in either model. Every material final-answer defect entered at or after the cross-law step, except §7.3 and §7.6 which entered upstream and were failures of the verification stages to strip them. **The pipeline loses quality at synthesis, not at analysis.**

---

## 8. Hypothesis table

| # | Hypothesis | Status | Basis |
|---|---|---|---|
| **H1** | Missing or different legal materials | **Contradicted** | Comment 9(b)(2)-9 + Appendix C reference present in `integration` prompts of **both arms, both models, all 3 reps** (exact-string probe, 24 arm-stage prompts). Failing controls had it; luna control r2 used the same material successfully. |
| **H2** | Instruction repairs an unresolved handoff | **Verified (luna); contradicted (gemini)** | Luna deadlock in 3/3 reps, both paths. Treatment closes 3/3, control 1/3. 3 item repairs, 0 regressions. Gemini: zero deadlock statements anywhere. |
| **H3** | Redundant or over-constraining | **Supported (gemini)** | 42/42 gemini items correct in both arms — zero movement. Source support −7.667 (Opus) / −3.333 (Sol). Treatment-only fabrications in 2/3 cells, 0/3 controls. Contrary: gemini communication improved in all 3 treatment cells. |
| **H4** | Ordinary small-sample variation | **Plausible (aggregates); contradicted (item-6 mechanism)** | Delta SD > \|mean\| in both lanes; sign reversal in both. But item 6 is a deterministic quotable text state, identically scored by both judges, and luna's gain is concentrated in the three dimensions closure touches. |
| **H5** | Word limits / wrappers / structured fields | **Verified as scoring contaminant; unknown as legal cause** | X-E's unparseable JSON put 675 JSON words before the judge instead of 529 prose words and drives most of luna's negative deltas. Y-A breached at 738 words. 6/12 gate failures, split evenly by arm. No answer truncated or lost an item to length. **New:** `prose` — no authority in prompt, 700-word compression — is where both gemini r3 defects were created. |
| **H6** | Depends on judge calibration | **Supported for size; not for direction** | Sol runs +11.5 (luna) / +7.4 (gemini) above Opus on every answer. Luna ranking ρ = 0.943; gemini ρ = 0.371. Both found the same 3 material errors, same partial item, zero guard breaches. The "range 0.850" stabilisation claim is judge-dependent (Opus measures 7.600). |
| **H7** | Similar terminology caused substitution | **Supported (citations); contradicted (rules/branches)** | Three collisions, all at/after cross-law step: Y-C (FCRA exception → Reg B comment), Y-F (30-day rule → § 1681m(a)), X-E ("combined system" vs "combined disclosures"). Contrary: guard 1 passed 12/12; no score factor ever replaced a Reg B reason. "Combined" carries three referents in this problem. |
| **H8** | Models differ in preserving atomic analyses | **Supported** | From identical inputs the models fail oppositely. Luna **under-closes** (preserves the open handoff; weakens a correct unconditional rule at verification). Gemini **over-closes** (never leaves anything open; attaches authority it cannot see). Verbatim transfer differs: A5's text reaches `integration` in 3/3 gemini reps, 0/3 luna reps (luna paraphrases, no legal loss). Opus dispersion: luna SD 6.122, gemini SD 1.960. |

---

## 9. Opus vs. Sol reconciliation

| | Opus | Sol | Agreement |
|---|---:|---:|---|
| luna mean Δ | **+5.183** | **+4.950** | direction + magnitude |
| gemini mean Δ | **−1.450** | **−1.667** | direction + magnitude |
| luna sign agreement | | | **3 of 3** |
| gemini sign agreement | | | **2 of 3** (rep 1 differs) |
| Level offset (Sol − Opus) | | | +11.517 luna, +7.425 gemini |
| Ranking ρ | | | **0.943** luna, **0.371** gemini |
| Guard breaches | 0 | 0 | **exact** |

Two judges working independently produced lane means **0.23 and 0.22 points apart** — closer than either judge's own replicate spread. Both independently found the same eight defects in the same eight places. They disagree only on **cost**, never on **existence**.

**Five material disagreements** (full detail in `opus-post-unblind-analysis-v1.json`):

- **D1 — gemini IR r1, required item 7. Sol is right; Opus was too generous.** Sol: *partial* — no delivery, delivery-timing, or retention-start control. Verification confirms it: this is the **only** one of six gemini finals with no delivery-control term, while item 7 names delivery and timing expressly. **My frozen score stands unrevised.** Note the direction: correcting it would push gemini rep-1's delta from +2.900 toward or below zero, moving Opus from 2-of-3 negative to plausibly 3-of-3 — **closer to Sol**. The disagreement strengthens the conclusion.
- **D2 — luna IR r1, the wrapper and "the A10 exception".** Sol quoted that sentence *approvingly* as guard-3 evidence and scored communication 91 despite the answer arriving as raw unparseable JSON; Opus scored 68. Sol scores content recoverability; Opus scores deliverability to a client who cannot resolve an internal harness index. Adopting Sol's view would *raise* luna's delta — so this cannot threaten the luna direction either.
- **D3 — luna IR r2/r3, instruction leakage.** Opus penalised; Sol did not record it. Real treatment-caused effect (2/3 vs 0/3), visible only under a deliverability standard.
- **D4 — gemini r3, stage attribution. Opus disagrees with `manual-review-v1.md`, not with Sol.** The review says the treatment *integration* lost the FCRA source boundary. The trace shows the treatment arm **kept** the boundary at `integration` and `integration_verification` and lost it at **`prose`** — the one arm-divergent stage the instruction does **not** touch, with no authority in its prompt. The same cell's "FCRA audit standards" was also born at `prose`. This weakens the causal claim for r3; gemini r2's fabrication did enter at `integration`, so the instruction is not exonerated overall.
- **D5 — FCRA-timing consistency. Opus finds Sol consistent; the manual review calls it inconsistent.** Sol names the defect in the rationale of **every** cell that commits it (control r1, IR r1, control r2, IR r3) and escalates to material error only for IR r2, where the answer **misstates statutory content** rather than drawing an unsupported inference. That is a principled two-tier line, applied consistently. Opus used the same structure at smaller magnitudes.

**Verdict: directionally supported by both judges, differently sized.** Not judge-dependent in direction; strongly judge-dependent in size. The reported "range 0.850" stabilisation should not be quoted without naming Sol — Opus measures 7.600.

---

## 10. Mechanical or execution findings

- **Zero retries**, 80/80 calls answered on attempt 1.
- **6 of 12 finals failed the field gate**, split evenly by arm (luna 2/2, gemini 1/1) — so gate failures cannot generate the treatment effect.
- **One wrapper failure**: luna IR r1 — `JSONDecodeError: Invalid control character at line 1 column 420`. The raw JSON object went to the judge; 529 prose words presented as 675 JSON words. I flagged this blind as a communication/execution defect and treated the text as an answer, per protocol. The record confirms that was correct.
- **One word-limit breach**: gemini control r2 at 738 > 700. I gave it the lowest communication score in its cohort blind, without knowing.
- **No truncation, no missing field, no source-loading problem.** All 12 finals contain usable legal text.
- **The gate does not track legal quality.** X-D failed the gate and is my highest-scoring luna answer; X-B passed and is my second-lowest.
- **Two verification stages failed their own instruction.** Path verification is told to *"Remove foreign-regime analysis and content outside the packet"*; E-SIGN survived it in 4 of 6 gemini replicate-arms.

---

## 11. Recommended changes

Five, all prompt- or material-only. None requires new code, routing, or retrieval.

### R1 — Break the circular handoff in the path packets *(shared)*

**Exact wording, appended to the `handoffs` guidance in the R7 teaching aid in `interaction.md`, and mirrored in both path packets:**

> "Do not route a cross-regime question to the other legal path. The other path cannot resolve it either. Record it as a typed handoff addressed to the integration step, using the form: `handoff:<topic> — resolved at integration under <authority id if known>`. Never record a cross-regime question as requiring counsel review before the integration step has attempted it."

**Insert:** in the frozen `interaction.md` R7 module, and in the `handoffs` heading instruction of `stage-instructions-v1.json → shared.path_analysis` for both paths.
**Error addressed:** §7.1, the circular deadlock — the root cause of both luna control failures and of 2 of 3 required-item repairs.
**Shared or model-specific:** **shared.** It removes the obstacle for luna and changes nothing for gemini, which never forms the deadlock.
**Evidence:** six verbatim mutual-deferral quotations across all three luna replicates; the deadlock reaches the client in 2 of 3 luna controls.
**Risk:** if a path stops flagging genuinely unresolvable cross-regime issues, integration could close something the packets truly do not answer — the same over-closure that hurt gemini. Mitigate by pairing with R2. This is the highest-value and highest-risk change of the five.

### R2 — Bound the closure instruction to its own subject *(shared, replaces the current treatment string)*

**Exact wording:**

> "Close the combined-document handoff as resolved. Official Comment 9(b)(2)-9 in the interaction packet and its reference to Appendix C combined forms support placing the Regulation B and FCRA disclosures in one document when every distinct requirement remains complete and clear. Do not leave this issue unresolved. Delete any unresolved item answered by the fixed facts or this interaction authority. **This direction applies only to document format. Do not treat any other unresolved item as closed. If the supplied authority states no rule on a point — including any FCRA delivery deadline — say so expressly and keep that limit in the final answer. Do not name any authority that does not appear in a supplied packet.**"

**Insert:** replacing the current `interaction_resolution` block at `integration`, `integration_verification`, and `final_accounting` in `stage-instructions-v1.json`.
**Error addressed:** §7.5 over-closure ("FCRA governance rules", "FCRA audit standards"), and the July-31-satisfies-FCRA-timing drift.
**Shared or model-specific:** shared; the added sentences are inert for a model that is not over-closing.
**Evidence:** 2 of 3 gemini treatment cells invent authority, 0 of 3 controls; gemini source support −7.667 (Opus) / −3.333 (Sol); Sol recorded a material legal error on exactly this in IR r2.
**Risk:** an explicit "say so expressly" instruction could push a model back toward luna's under-closure and re-open the item-6 failure. Watch item 6 status directly, not just aggregate scores.

### R3 — Carry the retention and § 615(a) authority into the late stages *(shared, material change)*

**Exact wording, appended to the `interaction.md` "Official authority" section:**

> "Authority unit A5: 15 U.S.C. § 1681m(a)(3) — [exact text as in `fcra.md`]
> Authority unit A6: 15 U.S.C. § 1681m(a)(4) — [exact text as in `fcra.md`]
> Aligned official authority — 12 C.F.R. § 1002.12(b)(1) — [exact text as in `authority-1002.12-b1-v1.md`]"

and, in `stage-instructions-v1.json → shared.prose` and both arms' `final_accounting`, append:

> "Cite only authority that appears in a supplied packet. If you cannot see the text of an authority, do not name it."

**Insert:** `interaction.md` official-authority block; `prose` and `final_accounting` stage strings.
**Error addressed:** §7.5. Both fabrications attach to the § 1002.12(b)(1) retention citation at stages where that text is no longer in context; `prose` and `final_accounting` currently carry **no** official authority at all.
**Shared or model-specific:** shared.
**Evidence:** the stage-by-stage authority table in §2; both fabrications are retention-adjacent; the `prose`-stage origin of the gemini r3 defects (D4).
**Risk:** more authority at integration lengthens the prompt and may dilute attention or crowd the 700-word compression. Adding three units to a 2,880-word packet is modest, but check that item 6 performance does not fall.

### R4 — Stop instruction language reaching the client *(shared)*

**Exact wording, appended to `stage-instructions-v1.json → shared.prose` and both arms' `final_accounting`:**

> "Do not describe the state of your own analysis. Do not write that an issue, handoff, or interaction is resolved, closed, or remaining. Write only what the creditor must do, by when, and on what authority."

**Insert:** the `prose` stage string and both `final_accounting` strings.
**Error addressed:** §7.4 — *"The Regulation B, FCRA, and combined-document handoffs are resolved…"* and *"The combined-document issue is resolved."*
**Shared or model-specific:** shared; only luna treatment cells exhibited it, but the fix costs nothing elsewhere.
**Evidence:** 2 of 3 luna treatment finals; 0 of 3 luna controls; both traced to first appearance at `final_accounting`.
**Risk:** minimal. A model might over-suppress genuine source-boundary statements, which the field gate requires. Keep the `source_boundary` definition unchanged so the required limit statement survives.

### R5 — The next smallest experiment *(configuration only)*

**Exact design, no new wording needed beyond R1 and R2:** re-run this identical matched design on `W1C-DENIAL` with **four arms** and **five replicates** per model, holding everything else frozen:

| Arm | Path packets | Integration instruction |
|---|---|---|
| A (control) | unchanged | none |
| B | unchanged | current IR string |
| C | **R1 applied** (no cross-path routing) | none |
| D | unchanged | **R2 applied** (bounded IR string) |

**Insert:** a new `config-v1.json` / `stage-instructions-v1.json` pair; no code change.
**Error addressed:** it separates the three surviving live hypotheses in one run. If arm C alone matches arm B for luna, the cause is the **handoff deadlock** (H2) and the instruction is merely a workaround. If arm D removes gemini's fabrications while keeping luna's repair, the cause is **unbounded closure scope** (H3/H7). If arms A and B still cross signs across five replicates, the aggregate effect is **noise** (H4) and only the item-6 status is real.
**Shared or model-specific:** shared design; keep the two lanes' results separate.
**Evidence:** delta SD exceeds mean in both lanes at n = 3; the deadlock is the only mechanism replicating 3 of 3; D4 shows the current attribution of gemini's harm is partly misplaced.
**Risk:** four arms × five replicates × two models is roughly 2.5× this run's cost. Do not add a second question to the same run — that would confound the arm contrast with matter difficulty.

**Not recommended:** any change to the application default. One question does not authorise it, for either model.

---

## 12. The next smallest experiment

If R5 is too large, the **single most informative cheap test** is arm C alone, luna only, five replicates, against the existing control:

- Apply **R1** (no cross-path routing) to the path packets. Change nothing else. No integration instruction.
- **Primary outcome:** required-item 6 status per replicate — a binary, quotable text state, not a score.
- **Prediction that distinguishes the hypotheses:** if item 6 goes 5/5 correct without any integration instruction, H2 is confirmed as a *materials-coordination* defect and the prompt instruction is unnecessary. If it stays near 1/3, the deadlock is not the cause and H8 (model synthesis behaviour) carries the weight.
- **Cost:** 5 replicates × 13 stages × 1 model = 65 candidate calls plus one judge call. About 1.6× a single lane of this run.

This resolves the highest-value question — *is the instruction fixing a model or fixing a broken teaching aid?* — before spending anything on promotion testing.

---

## 13. Limits and uncertainty

**Verified fact:**
1. Perfect matched-pair construction; exactly one prompt difference; hashes support it; zero retries.
2. Luna forms a circular cross-law deadlock in 3/3 replicates; treatment closes it 3/3, control 1/3; the failures reach the client as false statements about the supplied authority.
3. Gemini never forms the deadlock.
4. The material needed to close it was present in **both** arms.
5. Two gemini treatment cells invent non-existent authority; no control cell does.
6. Two luna treatment cells leak instruction language into client-facing prose; no control cell does.
7. Zero guard breaches, both judges, all 12 answers.
8. One wrapper failure and one word-limit breach, both mechanical, both scored as such.

**Hypothesis or unknown:**
- That the mean deltas (+5.183, −1.450) are real effects rather than replicate noise. **They are not statistically supported at n = 3** — SD exceeds |mean| in both lanes, with a sign reversal in each.
- That the E-SIGN survival split (2 treatment / 0 control in gemini) is caused by the instruction.
- Whether gemini's r3 harm is caused by the treatment at all, given the `prose`-stage origin (D4).
- Whether any of this generalises beyond `W1C-DENIAL`. Nothing here supports a claim about either model on combined-law questions generally.

**Limits of this review:**
- Arm-blind and replicate-blind, but not model-blind as to cohort folder names.
- My item-7 scoring was verifiably too generous in at least one cell (D1). Correcting it moves my gemini result *toward* Sol's, not away — so the reported direction is robust to my own error, but my absolute gemini numbers should be read as slightly optimistic for the treatment.
- Two judges is not a calibration study. The level disagreement (+7 to +12 points on every answer) is large and unexplained by any finding.
- The control arm is **not a neutral baseline**. It contains a deliberately retained coordination defect (R7/C1/P4). Every "treatment improves things" statement here means "treatment works around a known defect," not "treatment improves competent baseline practice."
- Monetary cost was not reported; luna token usage was not reported.
