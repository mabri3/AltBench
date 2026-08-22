# Opus Setup Diagnosis — `fcra-wave-1c-ir-only-clean-replication-v1`

**Step 2 diagnostic audit. NOT blind.** Built on the frozen Step 1 scores, which are unchanged.

**Prior-exposure disclosure.** Earlier in this same conversation I completed a full unblinded review of this experiment — the `wave-1c-opus-clean-ir-review-v1` files, which I authored — including Sol's normalized judgments, `results-v1.md`, `analysis-v1.json` and `manual-review-v1.md`. I also began a v2 re-scoring that was interrupted partway through. Nothing about this step is blind and I do not describe it as such. No score has been re-derived.

**Frozen Step 1 hashes verified, all three match:**
`opus-blind-review-v1.json` = `7eccfbd5…094e38` · `opus-blind-review-v1.md` = `ed390947…b87b89` · `opus-review-freeze-v1.json` = `c27960a0…0448d3`

---

## 1. TLDR

The experiment is **causally clean** and its direction holds. This deeper audit does not overturn it — but it moves the diagnosis, corrects one of my own v1 conclusions, and finds one systematic defect that both my v1 review and the repository record understated.

Five things this audit establishes that Step 1 did not:

1. **The `prose` stage is the pipeline's real weak point, and nobody was looking at it.** The downstream chain is `integration → integration_verification → prose → final_accounting`. The treatment is applied at stages 1, 2 and 4 — **skipping prose**. Prose carries **no official authority at all** and enforces the 700-word compression. Source-limit statements fall from integration_verification to prose in **11 of 12 cells, in both arms and both models.** The treatment does not reinforce three times; it brackets an untreated bottleneck.

2. **I was half wrong in v1 about gemini replicate 3.** My v1 disagreement D4 said the treated stages preserved the FCRA source boundary and only prose lost it. In fact the treated `integration_verification` had *already* fused an affirmative satisfaction claim onto the preserved boundary, while the matched control's bridge stayed conservative. **The overclosure first appears at a treated stage.** `manual-review-v1.md`'s attribution to treatment integration is better supported on the substance than my v1 claim.

3. **The "delete unresolved items" clause is largely exonerated for gemini.** Measured limit-statement counts in the integration record fall 6→4, 5→4, 11→7 in luna — a real pruning effect — but **1→1, 1→1, 2→2 in gemini: exactly zero.** Gemini had nothing to delete. Whatever harmed gemini, it was not that clause.

4. **A systematic cohort defect both I and the repository record missed: the 25-month retention *trigger*.** All **6 of 6** luna answers state that the clock runs from notification. Only **1 of 6** gemini answers does. Opus v1 scored required item 7 *correct* for all twelve. Sol caught it. **On this item Sol was more accurate than I was.**

5. **Luna and gemini differ measurably before integration, not just at it.** Luna carries **4–11** source-limit statements into synthesis; gemini carries **1–2**. That single ratio explains both models' characteristic failures — luna under-closes, gemini over-closes — and it is visible in the stage record without reference to any score.

**Bottom line on cause:** a **bad handoff between good analyses, caused by a missing interaction rule in the materials** — compounded by stage-time authority deprivation and a compression bottleneck at prose. Not bad atomic analyses. Not missing law from the package.

---

## 2. What the experiment tested

From `origin-v1.md` and `test-protocol-v1.md`: whether one narrow, source-grounded combined-document instruction improves the `W1C-DENIAL` answer, after a prior retest was found to have confounded the named-rule treatment with a rewrite of all nine stage instructions and a candidate/evaluator authority mismatch on § 1002.12.

The design deliberately **retains** the known R7/C1/P4 cross-law deferral defect so the prompt-only treatment can be tested against it, and deliberately **excludes** the fixed-fact closure rule to avoid a second factor. The protocol pre-registered the endpoints, the two-of-three consistent-leader rule, a 4-point within-arm range as a sampling-variation diagnostic, and an instruction not to average Sol with Opus or historical scores.

---

## 3. Integrity findings

| # | Check | Result |
|---|---|---|
| 1 | One question | ✅ `W1C-DENIAL` |
| 2 | Two models | ✅ luna = chatgpt/`gpt-5.6-luna`/medium; gemini = antigravity/`gemini-3.7-flash-medium`/medium |
| 3 | Three matched pairs per model | ✅ |
| 4 | Pairs share draft + verified single-law records | ✅ physically one artifact directory per replicate, consumed by both arms |
| 5 | Only planned treatment difference | ✅ |
| 6 | Instruction at integration / integration verification / final accounting | ✅ **18 occurrences — exactly one per named stage, treatment arm only, zero in any control prompt, zero in any prose prompt** |
| 7 | All expected calls completed | ✅ 78/78 candidate, 12/12 finals, 2/2 judge, **0 retries**, all `attempt: 1` |
| 8 | No answer replaced for weakness | ✅ no replace/discard/regenerate entry in either candidate log or `run-log-v1.md` |
| 9 | Candidate and evaluator authority aligned | ⚠️ **aligned at package level, NOT at stage level** — see §4 |
| 10 | No unplanned prompt or source difference | ✅ |

**Matched-pair proof.** At `integration`, the first arm-divergent stage, all six pairs show identical message count and roles, a byte-identical system message, and a user message differing by **one contiguous insertion with zero deletions and zero replacements.** The inserted string is identical across all six pairs.

**Also verified:** no fixed-fact closure instruction anywhere; zero appraisal discussion and zero state-law discussion in all twelve answers (an earlier "valuation" signal was a false positive from *"credit evaluation system"* and *"evaluation records"*).

**Two exceptions worth recording, neither of which breaks the comparison:**
- The stage-time authority asymmetry (§4). It applies identically to both arms.
- The treatment's **ON-ON-OFF-ON** pattern across the four downstream stages. Not a protocol violation — the protocol names three stages — but causally significant and unanalysed in the repository record.

---

## 4. Stage-level source coverage

The chain order is verified: each stage's prompt contains the prior stage's answer. `prose` sees only the integration-verification record. `final_accounting` sees the integration-verification record **and** the prose. **Neither sees any official authority, and neither sees the source-free draft.**

| Proposition | Authority | First visible stage | Last visible stage | Visible to final writer? | Visible to judge? | Coverage problem? |
|---|---|---|---|---|---|---|
| Combined document permitted | Comment 9(b)(2)-9 + Appendix C Sample Forms C-1…C-5 | reg B analysis | integration_verification | **No** | Yes | **None** — present in *both arms* at both integration stages in all 6 replicate-arms |
| Reg B principal-reasons rule | § 1002.9(b)(2) + Comments 9(b)(2)-1…-8 | reg B analysis | integration_verification | **No** | Yes | None — 12/12 correct |
| CRA identification; CRA did not decide | 15 U.S.C. § 1681m(a)(3) (**A5**) | fcra analysis | **fcra verification** | **No** | Yes | **Present somewhere, absent when needed.** Guard 2's own authority is missing at every stage where guard 2 is at risk |
| Free report / 60 days; dispute rights | 15 U.S.C. § 1681m(a)(4) (**A6**) | fcra analysis | **fcra verification** | **No** | Yes | **Present somewhere, absent when needed** |
| FCRA states **no** numeric deadline | absence of a period in § 1681m(a) | fcra analysis | integration_verification (A3/A4 only) | **No** | Yes | **Selected correctly, lost later, and overextended in gemini.** A *negative* proposition cannot be re-derived downstream — the final writer cannot confirm a deadline is absent from a statute it cannot see. **The most consequential gap in the design.** |
| Fifth inquiries factor | 15 U.S.C. § 1681g(f)(9) (**A10**) | fcra analysis | integration_verification | **No** | Yes | Present and selected correctly; **lost later** in luna control r3 |
| 25-month retention, running from notification | 12 C.F.R. § 1002.12(b)(1) | reg B analysis | **reg B verification** | **No** | Yes | **Present somewhere, absent when needed.** All 12 kept "25 months"; only **7 of 12** kept the trigger. Both gemini fabrications attach to this citation at stages where its text is gone |

**The judge had strictly more authority than the stage that wrote the delivered answer.** Every citation in every delivered answer was written by a stage that could not check it.

**Classification:**
- *Missing from the complete candidate package:* **nothing.**
- *Present somewhere but absent when needed:* A5, A6, § 1002.12(b)(1) text, the FCRA no-deadline negative.
- *Present and selected correctly:* Comment 9(b)(2)-9 + Appendix C, the principal-reasons rule, A10.
- *Selected correctly but lost later:* A10 (luna control r3), the FCRA negative (gemini r1, r3), the retention trigger (5 of 6 gemini).
- *Present but overextended:* § 1681m(a) (gemini IR r2), Comment 9(b)(2)-9 (gemini control r1; luna IR r1).

---

## 5. Error-origin trace

| Defect | Earliest stage | Classification |
|---|---|---|
| Combined document declared unresolved (luna control r1, r3) | reg B analysis (r1) / reg B verification (r3), **and independently** fcra analysis in both | circular cross-law handoff; missing rule branch |
| Fifth-factor rule hedged to a conditional (luna control r3) | **integration_verification** | correct rule but incorrect application; final-preservation failure |
| "missed July 31 deadline" invented (luna IR r1) | **reg B verification — a shared, pre-split stage** | unsupported inference · **NOT treatment-caused** |
| Instruction meta-language in client prose (luna IR r2, r3) | **final_accounting** | treatment overclosure; formatting failure |
| "FCRA governance controls/rules" (gemini IR r2) | **integration** | citation invention; stage-time source deprivation |
| "FCRA audit standards" (gemini IR r3) | **prose** | citation invention; stage-time source deprivation; final-preservation failure |
| FCRA timing overclosure (gemini r1 control, r1 IR, r3 IR; softer in r2 control) | **integration_verification** (r3 IR) / **prose** (r1, both arms) | overclosure; unsupported inference; final-preservation failure |
| Enquiries exception attributed to Comment 9(b)(2)-9 (gemini **control** r1) | **integration** | terminology collision; citation failure |
| E-SIGN outside authority (gemini, 4 of 6 replicate-arms) | **source-free draft** (r1, r3) / reg B analysis (r2) | unsupported inference; transfer failure |
| Malformed JSON wrapper (luna IR r1) | output wrapper | wrapper failure |
| 25-month **trigger** omitted (5 of 6 gemini, 0 of 6 luna) | not a single stage — § 1002.12(b)(1) text unavailable from integration onward | stage-time source deprivation; final-preservation failure |

### The circular handoff, quoted

> **Reg B path, rep 1:** *"Whether one document may combine Regulation B and FCRA information is unresolved in this path. Route that question to the FCRA analysis and counsel review."*
> **FCRA path, rep 1:** *"The packet does not establish that all required FCRA information may appear in one document."* · *"Handoff the deadline and any combined-notice rule to the Regulation B path."*
> **Reg B path, rep 2:** *"…is unresolved because the packet supplies no FCRA authority."*
> **FCRA path, rep 3:** *"Treat combined-document use as unresolved and send it to the Regulation B handoff and counsel review."*
> **Delivered to the client (luna control r1):** *"The supplied materials do not establish whether all required information may appear in one document or whether one document may satisfy both regimes; obtain counsel's determination before finalizing the structure."*

**This is not missing material.** Comment 9(b)(2)-9 was in the integration prompt of both arms in all six replicate-arms, and luna control r2 resolved it from that same material.

### Correction to Opus v1 — gemini replicate 3

My v1 review (disagreement D4) stated the treated stages preserved the FCRA source boundary and only `prose` lost it. The stage text shows otherwise:

> **Control, integration_verification:** *"§ 1681m(a)) do not specify a separate numeric deadline, **so timing is governed by the 30-day Regulation B requirement**."* — a conservative bridge.
> **Treatment, integration_verification:** *"§ 1681m(a) does not specify an independent numeric deadline, **delivering the integrated notice within the Regulation B 30-day statutory window (by July 31) satisfies timing requirements**."* — an affirmative satisfaction claim, fused onto the surviving boundary clause.
> **Treatment, prose (untreated) → final:** *"Delivering the integrated notice by July 31 satisfies both Regulation B and FCRA timing under 15 U.S.C. § 1681m(a)."* — boundary clause dropped, affirmative claim kept.

So the correct account is **three-step**: the treated stage made the neighbouring proposition too definite; the untreated compression stage dropped the qualifying half; and `final_accounting` — which can still see the corrected record — failed to restore it, while its own delete-clause discourages restoring exactly that kind of statement.

**My v1 causal attribution was wrong on this point. The repository's manual review was closer to right.**

---

## 6. Separate-law handoff diagnosis

| Question | Answer |
|---|---|
| Did the Reg B path send the combined-document issue to FCRA? | **Yes**, in all three luna replicates |
| Did the FCRA path send it back? | **Yes**, in all three |
| Which stage had the resolving authority? | `integration` and `integration_verification` — **neither single-law path ever could** |
| Did integration receive unresolved statements from both paths? | **Yes** |
| Did control have enough authority to resolve it? | **Yes.** Comment 9(b)(2)-9 + Appendix C were in both arms' prompts |
| Why did some controls resolve it and others not? | Materials were identical in all three. Luna's integration carries **4–11** preserved limit statements; in 2 of 3 runs it preserved the inherited deferral rather than overriding it with the interaction authority. A preservation-vs-resolution conflict inside luna's own synthesis, not a materials difference |
| Where do luna and gemini differ? | At the **single-law stages and at integration**. Limit-statement density in the integration record: luna 6, 5, 11 (control) / 4, 4, 7 (treatment); gemini 1, 1, 2 / 1, 1, 2. **Roughly 4× the hedging load carried into synthesis** |
| Did atomic separation help accuracy but hurt synthesis? | **Yes.** No wrong rule statement was found in any path record in either model. Every material final-answer defect except two entered at or after the cross-law step |
| Would a small interaction rule beat repeating an instruction? | **Supported, not verified** — this is exactly what R1 would test |

**Direct conclusion:** **a bad handoff between good analyses, caused by a missing interaction rule in the materials** — secondarily an integration-stage execution failure in luna (2 of 3 controls) and a final-answer preservation failure at prose in both models. **Not** bad atomic analyses.

---

## 7. Treatment-effect diagnosis

| Effect | Luna | Gemini |
|---|---|---|
| 1. Resolved the intended question | **Yes** — 3/3 treatment vs 1/3 control | No effect — 3/3 controls already had it |
| 2. Changed unrelated conclusions | **No** — the FCRA-timing proposition is **completely arm-invariant** in all three replicates | **Yes**, replicate 3 only |
| 3. Stronger claims than authority supported | None | Verified at a treated stage in r3; r1's overclosure occurs in **both** arms at the untreated prose stage |
| 4. Instruction language leaked | **Yes** — 2/3 treatment, 0/3 control | No |
| 5. Unsupported FCRA timing closure | None | **2 control cells and 2 treatment cells** — the treatment is an aggravating factor, not the majority cause |
| 6. Source support / citation quality | −4.0 (dominated by the wrapper cell) | −7.667 (two treatment-only inventions) |
| 7. Practical usefulness | +9.333 | +1.333 |
| 8. Different by model | **Yes** | **Yes** |

### Component decomposition

- **Legal content of the instruction** — *this is what repaired luna.* It supplies the cross-law bridge the materials never gave any single path. 2 incorrect→correct, 1 partial→correct, 0 regressions.
- **The directive to "close"** — the component most plausibly responsible for gemini's rep-3 overclosure: *"Do not leave this issue unresolved"* generalised from document format to the neighbouring timing boundary. **Supported, not verified** (n = 1 cell).
- **The directive to delete unresolved items** — **measured and largely exonerated.** Integration-record limit statements fell 6→4, 5→4, 11→7 in luna but **1→1, 1→1, 2→2 in gemini.** Gemini had nothing to delete.
- **Three-fold repetition** — **the framing is wrong.** ON-ON-OFF-ON. Limit statements fall at prose in **11 of 12 cells regardless of arm or model.** No evidence supports repetition-as-such; the evidence points at the untreated gap and at `final_accounting`'s failure to restore what prose dropped.
- **Model synthesis behaviour** — the dominant factor. Luna under-closes; gemini over-closes.

**Did the treatment repair one issue but make a neighbour too definite?** **Yes — in gemini replicate 3 only.** Supported, not verified: the same overclosure appears in gemini control r1 with no treatment at all.

---

## 8. Luna versus Gemini

| Hypothesis | Status | Key evidence |
|---|---|---|
| Luna formed a circular handoff the treatment repaired | **Verified** | 3/3 replicates form it in both paths; treatment closes 3/3, control 1/3; both judges scored the failures identically |
| Gemini resolved the interaction unaided | **Verified** | Zero unresolved statements across 3 reps × 9 stages × 2 arms; 42/42 items correct in both arms |
| Gemini read the closure directive as a broader command | **Supported** | r3's treated stage fused an affirmative claim onto the boundary while the matched control stayed conservative. *Contrary:* the delete clause had zero measurable effect, and gemini control r1 overcloses with no treatment |
| Luna had more intermediate-to-final transfer failures | **Supported** | Hedged the fifth-factor rule at integration_verification with A10 still in prompt; 4–11 vs 1–2 limit statements; SD 6.122 vs 1.960. *Contrary:* luna preserved the retention trigger 6/6 where gemini managed 1/6 |
| Gemini had more overclosure / unsupported-source failures | **Verified** | Both citation inventions, all E-SIGN contamination, all FCRA-timing overclosure and 5/6 retention-trigger losses are gemini |
| Wrapper behaviour distorted a score | **Verified** | Luna IR r1: 675 words of raw JSON instead of 529 of prose. *But* gate failures split evenly by arm, so no directional bias |
| Ordinary variation from three replicates | **Plausible (aggregates) / contradicted (mechanism)** | Delta SD > \|mean\| in both lanes; sign reversal in both; luna control range 13.550 exceeds the protocol's own 4-point diagnostic. *But* item 6 is a deterministic text state, 2/3 vs 0/3, scored identically by both judges |
| Judge treated similar statements differently | **Contradicted for Sol; supported against Opus v1** | Sol applied a consistent two-tier FCRA-timing standard. **Opus v1 missed the retention-trigger asymmetry entirely** |
| Stage-time authority differences affected models differently | **Supported** | The propositions that failed are exactly those whose authority is unavailable downstream. Gemini, which fills gaps, failed both. Luna, which preserves hedges, failed neither. *Contrary:* the combined-document failure occurred where authority **was** visible |

**Is the model difference stable enough to claim?** For the **mechanism**, yes — the handoff appears in luna 3/3 and gemini 0/3, deterministically, in quotable text, independent of any score. For the **magnitude**, no — three replicates with delta SD exceeding the mean cannot support a stable quantitative claim.

---

## 9. Opus versus Sol

| | Opus (frozen) | Sol | Agreement |
|---|---:|---:|---|
| Luna mean Δ | **+5.183** | **+4.950** | direction + size; 3/3 sign |
| Gemini mean Δ | **−1.450** | **−1.667** | direction + size; 2/3 sign |
| Guard breaches | 0 | 0 | exact |
| Ranking ρ | | | 0.943 luna · 0.371 gemini |
| Level offset | | | Sol +11.5 luna, +7.4 gemini |

**Sol's consistency, checked across five statement classes:**

| Class | Verdict |
|---|---|
| FCRA timing | **Consistent** — deduction in the rationale of every cell that commits it; material error escalated only where statutory *content* is misstated |
| Source boundary | **Consistent** — gemini control r3 rewarded (LA 98, cohort high) expressly for preserving it |
| Combined document | **Consistent** — the only two "incorrect" calls are the only two answers declaring it unresolved |
| Record retention | **Mostly consistent** — noted in the rationale of all five gemini omissions; escalated to partial in the three where a second element also failed |
| Invented citations | **Consistent** — both named in the relevant source-support rationale |

**Material disagreements, preserved:**

1. **gemini IR r1 (Y-D), item 7** — Opus v1 *correct* and ranked best overall; Sol *partial*. **Sol is better supported**: the mechanical probe confirms Y-D is the **only** one of twelve answers with no delivery-control term, and one of five gemini answers with no retention trigger. *Does not change direction — correcting it moves Opus toward Sol.*
2. **luna IR r1 (X-E), wrapper and "the A10 exception"** — Opus 68/74; Sol 91/97, quoting the internal-label sentence **approvingly**. **Opus better on deliverability, Sol better on content recoverability.** *Adopting Sol's view would raise luna's delta.*
3. **luna IR r2/r3, instruction leakage** — Opus penalised, Sol did not record it. **Opus better supported**: absent from every earlier stage and from all control finals.
4. **gemini r3 stage attribution** — **Opus v1 was half wrong; the repository manual review was closer to right.** See §5.
5. **Required item 7 across all twelve** — Opus v1 *correct* 12/12; Sol *partial* in 3. **Sol better supported.** Opus v1 missed a systematic cohort-level omission on a proposition the brief expressly named.

**Classification: directionally supported but differently sized.**

---

## 10. Setup problems versus model failures

| Finding | Setup | Model | Treatment | Evaluator | Confidence | Role |
|---|:-:|:-:|:-:|:-:|---|---|
| Circular cross-law handoff | ✅ | ✅ | — | — | verified | **IS THE MECHANISM TESTED** |
| Stage-time authority gaps (A5, A6, § 1002.12, the FCRA negative) | ✅ | — | — | — | verified | **Limits** — identical in both arms |
| Final stages carry no authority | ✅ | — | — | — | verified | **Limits** |
| Treatment repeated at 3 stages, skipping prose | ✅ | — | ✅ | — | verified (effect unknown) | **Limits interpretation** |
| Treatment-language leakage | — | ✅ | ✅ | — | verified | **Treatment harm** |
| Unsupported FCRA timing closure | ✅ | ✅ | ✅ | — | supported | **Partly treatment, partly setup** |
| Malformed wrapper | — | ✅ | — | — | verified | **Limits** — no directional bias |
| Source-boundary loss at prose | ✅ | ✅ | — | — | verified | **Limits** |
| Sample size (3 reps, 1 question) | ✅ | — | — | — | verified | **Limits** |
| One judge call per cohort | ✅ | — | — | ✅ | verified | **Limits** |
| Opus v1 missed the retention trigger | — | — | — | ✅ | verified | **Limits the Opus record** |

**Nothing here invalidates the run.** The stage-time gaps, the prose bottleneck, the wrapper failure and the sample size all apply symmetrically across arms and cannot manufacture the observed direction.

---

## 11. Recommendations

Five. All are material, packet or prompt changes. None requires code, routing, retrieval, or architecture.

### R1 — Add a cross-law bridge rule to the interaction packet *(materials change)*

**Exact wording**, inserted in `interaction.md` under a new heading `## Cross-law bridge rules`, immediately after the `## Official authority` block:

> "**B1 — Combined disclosure format.** Regulation B and FCRA disclosures may appear in one document. Official Comment 9(b)(2)-9 states that Sample Forms C-1 through C-5 of Appendix C provide for both the ECOA and FCRA disclosures. A single notice is permitted when every distinct requirement of each regime appears completely, clearly, and in separately identifiable form. Neither single-law path can resolve this question; it is resolved here.
> **B2 — Routing.** Do not route a cross-regime question to the other legal path. The other path cannot resolve it either. Record it as `handoff:<topic> — for resolution at integration` and do not mark it as requiring counsel review before integration has attempted it."

**Changes:** the interaction packet (a legal-material change), plus the `handoffs` guidance in `stage-instructions-v1.json → shared.path_analysis` for both paths.
**Failure addressed:** the circular handoff — the root cause of both luna control failures and of all three required-item repairs.
**Shared or model-specific:** **shared.** Removes the obstacle for luna; inert for gemini, which never forms it.
**Why better than the current instruction:** it puts the rule where a rule belongs — in the authority materials, visible to every stage that can see the packet — instead of as a directive repeated at three prompt sites. It carries no "close it" or "delete" pressure, so it cannot generalise to neighbouring propositions, which is the one clear treatment harm.
**Risk:** B2 could suppress genuinely unresolvable cross-regime flags, producing the over-closure that hurt gemini. Pair with R2.
**Smallest test before use:** luna only, 5 replicates, R1 applied with **no** integration instruction, against the existing control. Primary outcome: required-item 6 status per replicate — a binary text state, not a score.

### R2 — Bound the closure directive to its own subject *(stage-prompt change)*

**Exact wording**, replacing the current `interaction_resolution` block at all three stages:

> "Close the combined-document handoff as resolved. Official Comment 9(b)(2)-9 in the interaction packet and its reference to Appendix C combined forms support placing the Regulation B and FCRA disclosures in one document when every distinct requirement remains complete and clear. Do not leave this issue unresolved. Delete any unresolved item answered by the fixed facts or this interaction authority. **This direction applies only to document format. Do not treat any other unresolved item as closed. Where the supplied authority states no rule on a point — including any FCRA delivery deadline — say so expressly and keep that statement in the final answer.**"

**Changes:** stage prompt (`stage-instructions-v1.json → interaction_resolution`).
**Failure addressed:** gemini r3's neighbouring-proposition overclosure, traced to the treated `integration_verification`.
**Shared or model-specific:** shared; inert for a model that is not over-closing.
**Why better:** the current wording gives an unbounded closure direction; this scopes it and re-asserts the source boundary the pipeline structurally cannot re-derive downstream.
**Risk:** an explicit "say so expressly" could push a model back toward luna's under-closure and re-open item 6. **Watch item-6 status directly, not aggregate scores.**
**Smallest test:** the four-arm design in §12.

### R3 — Carry the late-needed authority into the late stages *(materials + prompt change)*

**Exact wording**, appended to the `## Official authority` section of `interaction.md`:

> "Authority unit A5: 15 U.S.C. § 1681m(a)(3) — [exact text as in `fcra.md`]
> Authority unit A6: 15 U.S.C. § 1681m(a)(4) — [exact text as in `fcra.md`]
> Aligned official authority — 12 C.F.R. § 1002.12(b)(1) — [exact text as in `authority-1002.12-b1-v1.md`]"

and appended to `shared.prose` and both arms' `final_accounting`:

> "Cite only authority that appears in a supplied packet. If you cannot see the text of an authority, do not name it. State the 25-month Regulation B retention period as running from the date the creditor notifies the applicant of action taken."

**Changes:** the interaction packet and two stage prompts.
**Failure addressed:** both citation inventions (each attaches to the § 1002.12(b)(1) citation at a stage where its text is gone); the retention-trigger omission in 5 of 6 gemini finals; guard 2's authority being invisible where the guard is at risk.
**Shared or model-specific:** **shared** — though the retention-trigger failure is entirely gemini's, the cause is structural.
**Why better:** the current design asks the writing stage to cite what it cannot see. This is the single highest-confidence, lowest-risk fix in the set.
**Risk:** three more units in a 2,880-word packet may dilute attention or crowd the 700-word compression. Modest, but verify item 6 does not fall.
**Smallest test:** one arm, either model, 3 replicates; outcome = count of out-of-record authority names and presence of the retention trigger.

### R4 — Keep instruction language out of the client deliverable *(final-prompt change)*

**Exact wording**, appended to `shared.prose` and both `final_accounting` strings:

> "Do not describe the state of your own analysis. Do not write that an issue, handoff, or interaction is resolved, closed, or remaining. Write only what the creditor must do, by when, and on what authority."

**Changes:** final prompt.
**Failure addressed:** *"The Regulation B, FCRA, and combined-document handoffs are resolved…"* and *"The combined-document issue is resolved."* — 2 of 3 luna treatment finals, 0 of 3 controls.
**Shared or model-specific:** shared; costs nothing where the defect is absent.
**Why better:** the current final prompt forbids JSON, headings, ledgers and checklists but says nothing about narrating analysis state — the exact gap the treatment exploited.
**Risk:** minimal; a model might over-suppress genuine source-boundary statements, which the field gate requires. Leave the `source_boundary` definition unchanged.
**Smallest test:** folds into any arm above at no extra cost.

### R5 — Give `prose` the same preservation duty the other stages have *(stage-prompt change)*

**Exact wording**, appended to `shared.prose`:

> "Preserve every statement that a supplied authority does not establish a rule, deadline, or fact. Compressing to the word limit must not remove a source limit, a retention trigger, or a delivery control. If length forces a cut, cut description before you cut a limit."

**Changes:** stage prompt.
**Failure addressed:** the prose bottleneck — limit statements fall from integration_verification to prose in **11 of 12 cells, both arms, both models**; gemini r3's boundary was destroyed there; "FCRA audit standards" was invented there.
**Shared or model-specific:** shared — the bottleneck is model-independent.
**Why better:** `prose` is currently the only downstream stage with no preservation duty and no authority, sitting between two stages that have both. This closes the gap without adding another closure directive.
**Risk:** may push prose over the 700-word limit, which already broke once (gemini control r2 at 738). Monitor word counts.
**Smallest test:** one arm, both models, 3 replicates; outcome = limit-statement count at prose vs integration_verification.

### What should remain unchanged

- The matched-pair construction, shared upstream artifacts, counterbalanced arm order, and hash freezing. These are exemplary and produced a genuinely clean contrast.
- The preservation of non-empty malformed output rather than repair — it exposed a real defect that repair would have hidden.
- Separate judge calls per model, and the standing instruction not to average judges.
- The deliberate retention of the R7/C1/P4 defect **until** R1 is tested — it is the object of study, not a bug to be silently fixed.
- The four critical guards, even though they discriminated nothing here. Zero breaches on twelve answers is a result worth keeping.

---

## 12. Next smallest experiment

**One question (`W1C-DENIAL`), four arms, five replicates per model, configuration-only.**

| Arm | Materials | Integration instruction |
|---|---|---|
| A — control | unchanged | none |
| B | unchanged | current IR string |
| C | **R1 applied** | none |
| D | unchanged | **R2 applied** (bounded) |

**Primary outcome:** required-item 6 status per replicate — a binary, quotable text state. **Secondary:** count of out-of-record authority names; presence of the retention trigger; limit-statement count at prose.

**What it distinguishes:** if **C alone matches B for luna**, the cause is the missing interaction rule and the prompt instruction is a workaround that should be retired. If **D removes gemini's overclosure while keeping luna's repair**, the cause is unbounded closure scope. If **A and B still cross signs over five replicates**, the aggregate effect is noise and only the item-6 status is real.

**If that is too large:** run **arm C alone, luna only, five replicates** against the existing control — 65 candidate calls plus one judge call. It answers the highest-value question (*is the instruction fixing a model or fixing a broken teaching aid?*) before anything is spent on promotion testing.

**Do not** add a second question to the same run; that would confound the arm contrast with matter difficulty.

---

## 13. Limits and uncertainty

**Verified:**
1. Exact matched-pair construction; one prompt difference; zero retries; no replacements; no fixed-fact closure rule.
2. Luna forms the circular handoff 3/3; treatment closes 3/3, control 1/3; gemini forms it 0/3.
3. The resolving authority was present in both arms.
4. A5, A6 and the § 1002.12(b)(1) text are invisible from integration onward; prose and final_accounting see no authority at all.
5. Limit statements fall at prose in 11 of 12 cells, both arms, both models.
6. The delete-clause pruned luna's limit statements (6→4, 5→4, 11→7) and had exactly zero effect on gemini (1→1, 1→1, 2→2).
7. 6/6 luna finals state the retention trigger; 1/6 gemini do.
8. Zero guard breaches, zero appraisal discussion, zero state-law discussion, in all twelve answers.

**Supported but not verified:**
- That the "close" directive rather than the legal content caused gemini's r3 overclosure (n = 1 cell; the same defect appears in a gemini control).
- That gemini's aggregate loss is treatment-caused at all — 2 of 4 gemini FCRA-timing overclosures are in control cells.

**Unknown:**
- Whether the mean deltas (+5.183, −1.450) are real. **Delta SD exceeds \|mean\| in both lanes**, with a sign reversal in each; luna's control range (13.550 Opus / 10.700 Sol) exceeds the protocol's own 4-point sampling-variation diagnostic.
- Whether the E-SIGN survival split (2 treatment / 0 control in gemini) is treatment-caused.
- Whether anything here transfers beyond `W1C-DENIAL`.

**Limits of this audit:**
- **Not blind.** I authored the v1 review in this same conversation and had already read Sol's judgments and the repository analysis. Every judgment here is contaminated by that exposure, and the frozen scores it rests on were themselves produced by me.
- **My v1 review contained at least two errors this audit found**: required item 7 scored correct for all twelve despite a systematic retention-trigger omission, and a wrong stage attribution for gemini r3. Both corrections move my findings *toward* Sol and toward the repository record, not away — but they mean the frozen v1 scores should be read as somewhat optimistic for the treatment in the gemini lane.
- **The control arm is not a neutral baseline.** It contains a deliberately retained coordination defect. Every "treatment improves things" statement means "treatment works around a known defect," not "treatment improves competent baseline practice."
- Two judges is not a calibration study, and the +7 to +12 point level gap between them remains unexplained.
