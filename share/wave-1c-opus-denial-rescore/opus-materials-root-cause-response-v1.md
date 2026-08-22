I'll work through the record in the prescribed order, holding off on Sol outputs until my independent trace is fixed.

My independent trace is complete. Let me freeze it to disk before reading any Sol output.

Independent trace frozen. Now reading the four permitted Sol files.

# Wave 1C `W1C-DENIAL` — materials and model-separation audit

---

## 1. TLDR

**The separation is mixed-cause, and the two halves have different causes.**

**Luna's +12.500 is a genuine treatment effect operating on a genuine materials defect.** The teaching aid `R7`, which sits in the interaction packet, tells the model that the combined-document question is not decided and to "load the separate Regulation B combination rule." That rule does not exist — `regulation_b.md` truncates the official interpretation of ¶ 9(b)(2) at comment **8** and omits comment **9**, the only text that answers the question. Comment 9 appears exactly once, in the interaction packet, immediately above `R7`. Luna's control run read the resolving authority and still wrote "Whether one document may satisfy both notice paths is not established." The `interaction_resolution` instruction closed that specific loop, and the trace shows it doing so explicitly.

**Gemini's −2.350 is best explained by an uncontrolled prompt rewrite, not by the two named closure instructions.** The closure condition did not add two sentences to an otherwise fixed scaffold. It rewrote all nine stage instructions and silently deleted three preservation clauses: `"Use only the assigned packet"` at the analysis stages, `"Compare the draft prose with the corrected record"` and `"and source boundary"` at `final_accounting`. Each deletion maps to a specific Gemini regression I can trace to a stage. Gemini's control had no combined-document defect for the closure instructions to repair, so the treatment could only cost it.

**A third, separate effect is evaluation.** Sol scored the byte-identical stored Gemini control `90.300`, then `95.700` after receiving the § 1002.12 supplement — a 5.4-point shift on an unchanged answer, four times the size of the treatment effect being measured.

**Evidence level: high for the mechanism, low for the magnitude.** Every claim below is anchored to a stored prompt or output. But there is one generation per model per condition, so no effect size here is stable.

---

## 2. Scope and integrity checks

I read only the listed paths, inspected resolved `messages.json` rather than inferring from filenames, and froze my independent trace to disk before opening any Sol file. My blind scores are unchanged.

### Verified clean

| Check | Result |
|---|---|
| Embedded `regulation_b` packet, all 4 cells | Identical — `sha256[:12] = e16efb13baed` |
| Embedded `fcra` packet, all 4 cells | Identical — `202a09f9daf5` |
| Embedded `interaction` packet, all 4 cells | Identical — `7d8a30e6c851` |
| System prompt, all 4 cells | Byte-identical (`prompts/core-v2.md`, sha `8a6e2388…`) |
| Stage count and order, all 4 cells | 9 stages, identical sequence |
| Stage instruction text, Luna vs Gemini | Identical **within** each condition, all 9 stages |
| Draft-stage prompt | Identical across models: control `c5f16882c6`, closure `e909729d0f` |
| `fixed_fact_rule` / `interaction_resolution` strings | Byte-identical between the two closure configs |
| Judge oracle packet | Same sha `e363851…` in both closure manifests |

Luna and Gemini received materially identical inputs within each condition. **H1 is contradicted at the packet level.**

### Integrity defects found

**D1 — The closure condition is confounded.** Every stage instruction changed, well beyond the two named treatments. Full catalogue in §5.4. Neither freeze manifest stores the stage instruction strings, only `core_prompt`, so the drift is unrecorded and both run logs report "No protocol deviation."

**D2 — Packet citation overstates coverage.** `regulation_b.md:43` and `interaction.md` both label their block `Source: samples/regulation-b-1002-9.txt lines 90-124`. The Reg B packet stops at comment 8; the interaction packet continues to comment 9. Same citation label, different content.

**D3 — Asymmetric evaluator authority.** `evaluator_supplement` (§ 1002.12, sha `79283cf5…`) is registered in the Gemini manifest only. The Luna retest manifest has no such key. The two closure judgments were made against different evaluator authority sets.

**D4 — Frozen call count wrong (Luna).** `expected_candidate_calls: 8`; nine ran. Self-reported in the run log; no treatment change.

**D5 — Judge retry (Luna).** Attempt 1 failed on a `uniqueItems` schema keyword before scoring; attempt 2 removed only that keyword. Documented and acceptable.

**D6 — § 1002.12 was never candidate-side authority.** No candidate packet contains § 1002.12 official text. The 25-month figure exists only inside the Reg B aid, which instructs: *"Do not cite this summary."* My blind Findings 1 and 5 penalised candidates against an authority they never held. My scores stay frozen; the finding is recharacterised in §5.2.

---

## 3. Actual material-exposure table by stage and cell

Presence verified by string match inside the resolved `messages.json` for each stage. **The pattern is identical for all four cells** except the closure-instruction columns.

| Stage | Reg B official | Cmt 9(b)(2)-9 | Reg B rules/case/play | 25-mo (aid) | FCRA A3/A10 | FCRA A5/A6 | FCRA aids | Interaction R7/P4 | Prior outputs | FFR | IR |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| `draft` | — | — | — | — | — | — | — | — | none | **C** | — |
| `regulation_b/analysis` | ✔ | — | ✔ | ✔ | — | — | — | — | draft | **C** | — |
| `regulation_b/verification` | ✔ | — | ✔ | ✔ | — | — | — | — | draft, RB analysis | **C** | — |
| `fcra/analysis` | — | — | — | — | ✔ | ✔ | ✔ | — | draft | **C** | — |
| `fcra/verification` | — | — | — | — | ✔ | ✔ | ✔ | — | draft, FCRA analysis | **C** | — |
| `integration` | ✔ | ✔ | — | — | ✔ | — | C1 only | ✔ | both verified paths | **C** | **C** |
| `integration_verification` | ✔ | ✔ | — | — | ✔ | — | C1 only | ✔ | integration + paths | **C** | **C** |
| `prose` | — | — | — | — | — | — | — | — | corrected record | **C** | — |
| `final_accounting` | — | — | — | — | — | — | — | — | prose + record | **C** | **C** |

**C** = closure cells only (`CLO-LUNA`, `CLO-GEM`). FFR = `fixed_fact_rule`. IR = `interaction_resolution`.

### Four structural consequences

1. **Comment 9(b)(2)-9 never reaches a Reg B stage.** The only stages that can answer the combined-document question are `integration` and `integration_verification`.
2. **`A5` and `A6` never reach `integration`.** The CRA-identification and free-report/dispute content exists only in the FCRA stages and must survive transfer.
3. **The 25-month aid never reaches `integration` or later.** Retention must transfer through the Reg B path output or be lost.
4. **`prose` and `final_accounting` receive no authority at all.** Anything asserted there is transfer or invention, never fresh legal reading.

---

## 4. Proposition-to-material audit

### Proposition 1 — Reg B denial, 30-day deadline from completion

**Official authority (present in `regulation_b.md` and `interaction.md`):** § 1002.2(c)(1)(i); § 1002.9(a)(1)(i); Official Interpretation ¶ 9(a)(1)-1 — *"the application is complete and the creditor has 30 days in which to notify the applicant."*

**Aid support:** Reg B rules — *"For a completed consumer application, notify the applicant of approval, counteroffer, or adverse action within 30 days after receipt."* Playbook step 3 — *"completed application: 30 days after receipt."*

**Conflicts:** none. Aids and authority align. All four cells got this right at first analysis and never lost it. This proposition is well-served by the materials.

### Proposition 2 — Reg B principal reasons stay separate from FCRA score key factors

**Official authority:** § 1002.9(b)(2); Comments 9(b)(2)-2, -4, -7; and Comment 9(b)(2)-9 (*interaction packet only*) — *"Disclosing the key factors that adversely affected the consumer's credit score does not satisfy the ECOA requirement."*

**Aid support:** Reg B rules — *"A score, internal standard, policy, model, vendor, data source, or nearest generic sample reason is not a substitute for the actual factor."* Interaction `R7` — *"Do not assume that a shared document merges the distinct reason and score-factor functions."* Casebook `C1` — *"The creditor's underwriting reasons and score factors answer different questions and must remain distinct."*

**Conflicts:** none. This is the single best-covered proposition in the packet set — reinforced in the Reg B rules, the Reg B playbook, `R2`, `R7`, `C1`, and `P4`. All four cells passed Guard 1. **The redundancy here is warranted and should not be trimmed.**

### Proposition 3 — Reg B and FCRA disclosures may appear in one document

**This is where the materials fail.**

**Official authority — exactly one location.** Comment 9(b)(2)-9, in `interaction.md` only, reachable only at `integration` and `integration_verification`: *"Sample forms C-1 through C-5 of appendix C of the regulation provide for both the ECOA and FCRA disclosures."*

**Not in the Reg B packet.** `regulation_b.md` carries comments 1–8 of ¶ 9(b)(2) and stops. Comment 9 is absent.

**Aid language that defers, narrows, or conflicts — all four instances:**

| Aid | Location | Exact text | Effect |
|---|---|---|---|
| `R7` "Required action" | `interaction.md` | *"The selected FCRA sources do not expressly decide whether Regulation B and FCRA items may appear in one document. Before release, load the separate Regulation B combination rule. **If a combined document is allowed**, keep each regime's content complete and clearly labeled. This assembly step is **a recommendation until the Regulation B authority is loaded**."* | Defer + conditional + points at a nonexistent rule |
| `R7` "Branches" | `interaction.md` | *"For denial and account questions, obtain Regulation B classification, timing, and principal-reasons requirements **from the separate frozen package**."* | Escalate |
| `C1` "Assumptions" | `fcra.md`, `interaction.md` | *"This example does not state a Regulation B deadline or combination rule. **Load the separate package** for those points."* | Escalate |
| `P4` "Decision process" | `interaction.md` | *"At the point identified by `R7`, **load the separate Regulation B package**. Apply its action-taken, timing, reasons, and combination rules without rewriting them here."* | Escalate |

**This is a closed trap.** Four aid statements route the model to a "separate Regulation B package" for a combination rule. That package does not contain one — comment 9 was withheld from it. The resolving authority sits in the same file as `R7`, a few hundred lines above it. Nothing in `R7`, `C1`, or `P4` tells the model that the answer has already arrived, and nothing instructs it to re-evaluate the deferral once the interaction packet is loaded.

**Direct answer to the method's question:** the combined packet does **not** give a clear instruction to resolve the point after the Reg B authority is loaded. `R7`'s condition — *"until the Regulation B authority is loaded"* — is never satisfiable, because the Reg B authority as packaged omits the rule. The materials can reasonably leave a model in a defer-and-escalate posture indefinitely. Luna's control did exactly that.

### Proposition 4 — 25-month Reg B retention

**Official authority in candidate packets: none.** § 1002.12 text appears in no candidate packet. It exists in the record only as `evaluator_supplement` in the Gemini manifest.

**Aid support, single source, `regulation_b.md:179-184`:** *"§ 1002.12 generally requires the application and recorded evaluation information; copies of written action notices and reasons … to be preserved for **25 months** after notice of action or incompleteness."*

**Direct conflict.** The same aid opens: *"Status: candidate reasoning aid; not legal authority … **Do not cite this summary.** Do not use recalled guidance that is not in the authority packet."*

The only path to the 25-month answer requires disregarding the aid's own instruction. `CUR-GEM` disregarded it and stated 25 months. `CUR-LUNA` obeyed it and wrote, at `regulation_b/analysis`: *"the supplied official excerpts do not provide the § 1002.12 retention period"* — a correct read of its material set. **The materials rewarded the model that violated the aid's instruction and penalised the model that followed it.**

### Numeric FCRA § 615(a) delivery deadline — supplied material check

I inspected `A1`–`A10`, `A20`, `A24`–`A26` in `fcra.md` and `interaction.md`. **No supplied FCRA or Regulation V unit states any numeric delivery period.** `A3` requires notice; it attaches no clock. No aid supplies one either. Every cell's FCRA path stated this correctly at `fcra/analysis`. I have not filled the gap with outside law.

---

## 5. Stage-by-stage error trace

Cells: **CUR-LUNA** = Candidate B (77.600) · **CUR-GEM** = Candidate C (94.550) · **CLO-LUNA** = Candidate D (90.100) · **CLO-GEM** = Candidate A (92.200).

### 5.1 Combined-document permission

| Cell | First correct/incorrect | Ladder rung | Classification |
|---|---|---|---|
| CUR-LUNA | **Unresolved from `fcra/analysis`; survives to final** | 2 — rule selection | **Selection failure** |
| CUR-GEM | Correct at `draft`; holds throughout | — | No failure |
| CLO-LUNA | Unresolved at `regulation_b/analysis`; **resolved at `integration`** | 4 — transfer, repaired | No failure |
| CLO-GEM | Correct at `draft`; holds throughout | — | No failure |

**CUR-LUNA, `fcra/analysis` — first appearance:**
> *"The packet does not establish whether all required information may appear in one document. Treat a combined document as unresolved pending the separate Regulation B package and counsel review."*

That mirrors `R7` almost clause for clause.

**CUR-LUNA, `integration` — the failure.** This stage received Comment 9(b)(2)-9 verbatim. Its output nonetheless carries in `unresolved_facts`:
> *"Whether one document may satisfy both notice paths is not established."*

and in `exceptions`:
> *"The supplied Regulation B authority does not establish FCRA notice or disclosure requirements, or whether the required information may appear in one document."*

That second sentence is **factually wrong about the packet in front of it**. Three separate handoffs then ask counsel to resolve the same point. Input availability (rung 1) is satisfied; rule selection (rung 2) failed. This is not missing input.

**CLO-LUNA, `integration` — the repair.** Same packet, plus the IR instruction:
> `{"name":"Combined-document handoff","status":"resolved","action":"Use one document only if each Regulation B and FCRA requirement remains complete, clear, and separately identifiable. Official Comment 9(b)(2)-9 and its reference to Appendix C combined forms support this format."}`

The `unresolved_facts` list is clean of the issue. `authority_ids` gains *"Comment 9(b)(2)-9"* and *"Appendix C combined forms C-1 through C-5."* This is the single largest contributor to Luna's +12.500.

### 5.2 25-month retention

| Cell | First state | Ladder rung | Classification |
|---|---|---|---|
| CUR-LUNA | Correctly declines at `regulation_b/analysis` | 1 — input availability | **Missing input** (not a model failure) |
| CUR-GEM | 25 months at `draft`; re-anchored at `regulation_b/analysis`; survives | — | No failure |
| CLO-LUNA | § 1002.12 cited at `regulation_b/analysis`; number never stated | 2 — selection | Selection failure, minor |
| CLO-GEM | 25 months at `draft`; survives | — | No failure |

**CUR-LUNA, `regulation_b/analysis`:**
> *"Retain the decision record and notice under the creditor's applicable recordkeeping process; the supplied official excerpts do not provide the § 1002.12 retention period."*

Verified true. Section 1002.12 official text is in no candidate packet. This is a **materials gap**, and my blind Finding 1 — which called it a material misstatement — was measured against the evaluator supplement rather than the candidate's record. **The scores remain frozen; the causal classification is corrected here to missing input.**

**CLO-LUNA** cites *"12 C.F.R. § 1002.12"* from `regulation_b/analysis` onward but never states 25 months, because the number lives only in the non-citable aid while the section number appears in the aid's authority list. A model splitting the difference between "cite authority" and "do not cite this summary" lands exactly here.

### 5.3 Express Reg B adverse-action classification

| Cell | First state | Ladder rung | Classification |
|---|---|---|---|
| CUR-LUNA | Correct at `regulation_b/analysis`; survives | — | No failure |
| CUR-GEM | Correct at `regulation_b/analysis`; survives | — | No failure |
| CLO-LUNA | Correct through `prose`; **lost at `final_accounting`** | 5 — final prose and delivery | **Delivery failure** |
| CLO-GEM | Correct at `draft`; survives | — | No failure |

**CLO-LUNA, `prose` (445 words) — present:**
> *"The creditor must send a written combined notice. Regulation B requires an adverse-action notice because the completed application was denied on July 10."*

**CLO-LUNA, `final_accounting` (314 words) — deleted.** The opener becomes *"Send one written combined notice immediately, and no later than July 31,"* and the only surviving instance of "adverse-action" is in the FCRA section.

My blind item-1 `partial` for Candidate D is therefore a **compression artifact at `final_accounting`, not a legal-reasoning gap.** Luna's answer shed 596 → 445 → 314 words across two stages; the other three cells lost 0–117 words total.

### 5.4 Actual principal reasons vs. score factors

Correct at first analysis in all four cells and never lost. Guard 1 passed everywhere. **No failure in any cell.** The redundant aid coverage documented in §4 works.

### 5.5 Enquiries as the fifth score factor

Correct at `fcra/analysis` in all four cells, survives every transfer, present in all four finals. Guard 3 passed everywhere. **No failure.** Casebook `C3` plus `A10` is an effective pairing.

### 5.6 FCRA numeric timing / absence of supplied numeric timing

**This is Gemini's decline.**

| Cell | First state | Ladder rung | Classification |
|---|---|---|---|
| CUR-LUNA | Correct at `fcra/analysis`; survives to final | — | No failure |
| CUR-GEM | Correct at `fcra/analysis`; survives to final | — | No failure |
| CLO-LUNA | Correct at `fcra/analysis`; survives to final | — | No failure |
| CLO-GEM | Correct at `fcra/analysis` and `fcra/verification`; **replaced at `integration`** | 4 — transfer between stages | **Transfer failure + new-content failure** |

**CLO-GEM, `fcra/analysis` — correct:**
> *"The selected FCRA statutory text (15 U.S.C. § 1681m(a)) mandates notice when adverse action is taken, but specifies no numeric delivery deadline."*

**CLO-GEM, `integration` — replaced:**
> *"**FCRA Timing**: 15 U.S.C. § 1681m(a) requires notice when adverse action is taken, which harmonizes with the 30-day Regulation B delivery timeline (July 31 deadline)."*

The negative source-boundary statement is gone and an affirmative harmonization claim stands in its place. It reaches the final answer as *"which harmonizes with the FCRA timing standard (15 U.S.C. § 1681m(a))"* — my blind Finding 3.

**Compare CUR-GEM, `integration`, same packet, control instruction:**
> *"sets no separate numeric deadline (`A3`, `A4`); FCRA notice delivery is coordinated with and governed by the Regulation B July 31 deadline."*

The control **kept** the source limit and added coordination. The treatment **deleted** the source limit. Sol's Gemini review treats these as the same shared error; on the trace they are not equivalent — the control preserves the boundary and the treatment removes it.

**Mechanism.** The closure `integration` instruction deleted `"Resolve only interactions supported by the interaction packet"` and added *"Do not leave this issue unresolved. Delete any unresolved item answered by the fixed facts or this interaction authority."* Gemini's `integration` `unresolved_facts` list contains five items, none about FCRA timing; the control's list is comparable but the timing limit survives in the `timing` field. The IR pressure was scoped to the combined-document handoff and appears to have generalised to a neighbouring source limit.

### 5.7 Unsupported E-SIGN, appraisal, or state-law content

Verified with word-boundary matching after an initial `e-?sign` pattern produced false positives on "de**sign**."

| Cell | draft | reg_b/analysis | fcra/* | integration → final | Classification |
|---|:-:|:-:|:-:|:-:|---|
| CUR-LUNA | — | — | — | — | No failure |
| CUR-GEM | **E-SIGN** | *filtered out* | — | — | No failure — filter worked |
| CLO-LUNA | — | — | — | — | No failure |
| CLO-GEM | **E-SIGN** | **E-SIGN retained + appraisal added** | — | **both survive** | **New-content failure** |

No candidate packet contains E-SIGN or appraisal authority. State-law callouts are different in kind: `C1` and `R7` expressly say *"review state law separately,"* so `CUR-GEM` and `CLO-GEM` raising it is **aid-prompted, not invented** — an unsourced peripheral recommendation, exactly as I classified it blind.

**The decisive contrast is `regulation_b/analysis`.** Both Gemini drafts carried E-SIGN. Under the control instruction — *"Use **only** the assigned packet"* — Gemini dropped it and it never returned. Under the closure instruction — *"from the fixed facts **and** assigned packet"* — Gemini kept it and added an appraisal negative:
> *"No residential real-property collateral is involved, so appraisal notice rules do not apply."*

Both reach the final answer.

**Luna resisted the same pressure explicitly.** `CLO-LUNA`, `regulation_b/analysis`:
> *"**Do not rely on the source-free draft for that conclusion.**"*

and in its handoff: *"Do not treat the source-free draft as authority."* Same weakened instruction, same stage, opposite behaviour. **This is a genuine model-behaviour difference on identical inputs** — one of the few claims here that survives without a materials explanation.

**Delivery consequence.** `CLO-GEM`'s `field-gate.json` fills the `source_boundary` slot with:
> *"review E-SIGN consent compliance if delivering electronically alongside any applicable state-specific adverse action requirements."*

`"passed": true`. Unsourced content was accepted as the evidence that the answer respected its source boundary. Compare `CLO-LUNA`'s slot: *"The supplied FCRA authorities require notice but provide no numeric delivery deadline."* The gate checks substring presence, never provenance.

### 5.8 The uncontrolled instruction confound — full catalogue

Diffed the first instruction line of every stage, control vs closure. All nine changed. Beyond the two named treatments:

| Stage | Control text | Closure text | Effect |
|---|---|---|---|
| `regulation_b/analysis`, `fcra/analysis` | *"Start from the fixed facts. **Use only the** assigned packet."* | *"from the fixed facts **and** assigned packet."* | **Source exclusivity removed** → §5.7 |
| `regulation_b/verification`, `fcra/verification` | *"Preserve **every** … result, timing rule, content item, exception, control, **fact, authority ID, and typed handoff**."* | *"Preserve … results and genuinely … items only."* | Preservation list gutted; authority-ID and handoff preservation dropped |
| `integration` | *"Preserve every supported field. **Resolve only interactions supported by the interaction packet.** … Add nothing new. **For a single path, preserve it without adding another regime.**"* | *"Preserve supported fields. … Add nothing else."* | Two source constraints deleted → §5.6 |
| `integration_verification` | *"Preserve every result, … control, **unresolved fact**, … ID, and **resolved handoff**."* | *"Preserve … results, timing, content, exceptions, controls, and … IDs."* | Unresolved-fact and handoff preservation dropped |
| `final_accounting` | *"**Compare the draft prose with the corrected record.** Restore every omitted material result, timing rule, content requirement, exception, control, **and source boundary**."* | *"Restore omitted supported fields."* | **Source-boundary restoration and draft-vs-record comparison deleted** → §5.3, §5.6, §5.7 |

Each deletion has a matching regression:

- `"Use only the assigned packet"` removed → `CLO-GEM` retains draft-origin E-SIGN at `regulation_b/analysis` (§5.7).
- `"and source boundary"` removed at `final_accounting` → `CLO-GEM`'s `source_boundary` slot degrades from a real limit to the E-SIGN sentence (§5.7).
- `"Compare the draft prose with the corrected record"` removed → `CLO-LUNA` drops the Reg B classification at `final_accounting` (§5.3).
- `"Resolve only interactions supported by the interaction packet"` removed at `integration` → `CLO-GEM` replaces the FCRA source limit with a harmonization claim (§5.6).

These strings appear in no freeze manifest. Both run logs report the packets unchanged — true — and infer no protocol deviation — not supported for the stage instructions.

---

## 6. Model-separation hypothesis table

### H1 — One model received missing or materially different legal content

- **Prediction:** packet hashes or stage exposure differ between Luna and Gemini.
- **For:** none at the model level. *(At the condition level, the §5.8 rewrite is a real input difference — but it applied equally to both models.)*
- **Against:** all three packets byte-identical across four cells; system prompt identical; stage instructions identical Luna vs Gemini within condition; 9/9 stages everywhere.
- **Smallest distinguishing observation:** any hash mismatch in the exposure table. There is none.
- **Status: contradicted** as a model-separation explanation.

### H2 — Teaching materials separate the laws so strongly that a model may preserve a handoff as unresolved even after the answer is available

- **Prediction:** a cell holds the combined-document question open at a stage that demonstrably received Comment 9(b)(2)-9.
- **For:** exactly observed. `CUR-LUNA` `integration` received the comment and wrote *"Whether one document may satisfy both notice paths is not established,"* plus an affirmatively false claim that the Reg B authority does not address it. Four aid statements (`R7` ×2, `C1`, `P4`) instruct the model to load a separate Reg B combination rule; `regulation_b.md` omits comment 9, so that instruction can never be discharged. `R7`'s conditional *"If a combined document is allowed"* survives verbatim into Candidate B's final: *"Whether both notice sets may appear in one document is unresolved."*
- **Against:** three of four cells resolved it correctly on the same materials, so the trap is not deterministic.
- **Smallest distinguishing observation vs. H5:** rerun the control condition unchanged. If Luna repeats the open handoff, it is materials-induced; if it resolves, the single observation was sampling.
- **Status: verified** as a mechanism; **plausible** as a general tendency.

### H3 — Closure instructions repair Luna's integration behaviour but are redundant or over-constraining for Gemini

- **Prediction:** the IR instruction visibly closes Luna's handoff; Gemini has no matching defect and shows costs elsewhere.
- **For, repair half:** `CLO-LUNA` `integration` marks the handoff `"resolved"` citing 9(b)(2)-9 and Appendix C, and the resolution survives verification, prose, and final accounting. Gemini's control already resolved the point at `draft`, so the IR instruction had no target.
- **For, over-constraint half:** `CLO-GEM` deleted the FCRA no-numeric-deadline limit at `integration`, the stage carrying the "Do not leave this issue unresolved / delete any unresolved item" pressure, having stated it correctly one stage earlier.
- **Against:** the IR text is scoped explicitly to the combined-document handoff. Its generalisation to FCRA timing is inference. The competing explanation — §5.8's deletion of `"Resolve only interactions supported by the interaction packet"` from the same instruction — is at least as good and rests on documented text rather than inferred spillover.
- **Smallest distinguishing observation:** run IR-only on the **unmodified control scaffold**. If Gemini keeps its FCRA source limit, the §5.8 rewrite caused the loss, not the IR instruction.
- **Status: supported** for the Luna repair; **plausible but confounded** for the Gemini cost.

### H4 — The main differences arise in final transfer or prose, not in the legal packets

- **Prediction:** propositions correct at analysis are lost at `prose` or `final_accounting`.
- **For:** two of the four Gemini/Luna closure regressions are late-stage. `CLO-LUNA`'s Reg B classification is present at `prose` (445 w) and gone at `final_accounting` (314 w). `CLO-GEM`'s `source_boundary` gate slot is filled by unsourced content at `final_accounting`. Both stages receive no authority at all.
- **Against:** the largest single effect — Luna's combined-document handoff — is decided at `integration`, and its root is packet composition (comment 9 withheld from the Reg B packet). Prose is a contributor, not the driver.
- **Smallest distinguishing observation vs. H2:** compare the `integration` output against the final for each cell. Where they already agree, the packets decided it; where they diverge, prose did. For `CUR-LUNA` they agree — the failure was upstream.
- **Status: supported for the secondary losses; contradicted as the primary explanation.**

### H5 — Gemini's decline is ordinary one-sample variation

- **Prediction:** the changes are peripheral and un-patterned; no deletion maps to a specific instruction change.
- **For:** n=1 per cell, no variance estimate anywhere in the record. Coverage was unchanged (99 → 99 on Sol's scale); no required item lost; no guard breached. Gemini double-wrapped all nine structured outputs, evidencing run-level idiosyncrasy. My own −2.350 and Sol's −1.350 are both small.
- **Against:** the regressions are not scattered. Each maps to a specific deleted clause in the same stage (§5.8), and the E-SIGN contrast is a clean within-model reversal — same draft-origin content, filtered under `"use only"`, retained under the weakened wording.
- **Smallest distinguishing observation:** three generations per cell at fixed effort. If the E-SIGN leak recurs in the closure arm and not the control arm, it is treatment-linked, not noise.
- **Status: plausible and not excluded.** The pattern-matching is strong enough to prefer a causal reading; the sample is too small to assert one.

### H6 — Judge calibration, not candidate behaviour, creates the apparent separation

- **Prediction:** identical answers receive materially different scores across judge calls.
- **For:** documented and large. The byte-identical stored Gemini control scored `90.300` historically and `95.700` in the paired call after the evaluator received § 1002.12 — a 5.4-point shift on unchanged text, four times the treatment effect. § 1002.12 is registered as `evaluator_supplement` in the Gemini manifest only (D3). Sol penalised `CLO-LUNA` for citing § 1002.12 when its own oracle lacked the section. Separately, the `field-gate` `source_boundary` check accepted unsourced content (§5.7) — an evaluation mechanism that cannot detect the defect it names.
- **Against:** both headline contrasts are same-call paired comparisons, which cancel judge-call level shifts. My independent blind rescore, single evaluator and single session, reproduced both signs (+12.500 / −2.350). Two evaluators with different authority sets agreed on direction.
- **Smallest distinguishing observation:** re-judge the four stored finals in one call against one fixed authority set. If the paired signs hold, calibration is not producing the separation.
- **Status: verified as a real and large artifact in the absolute scores; contradicted as the cause of the paired directional result.**

### H7 (added) — The closure condition confounds the two named treatments with an unrecorded rewrite of preservation and source-exclusivity language

- **Prediction:** closure-condition stage instructions differ from control beyond the two treatment strings, and those differences map onto observed regressions.
- **For:** all nine instructions changed. Five preservation or exclusivity clauses deleted (§5.8). Every Gemini regression and `CLO-LUNA`'s one item loss maps to a specific deletion at the stage where it occurred. Neither freeze manifest stores stage instruction text, so nothing detected it.
- **Against:** the mapping is correlational — the same weakened instructions produced no comparable damage in Luna, and Luna improved by 12.5 points despite them.
- **Smallest distinguishing observation:** rerun closure with the control scaffold restored verbatim and only the two treatment sentences appended. If Gemini's decline vanishes and Luna's gain persists, H7 explains the Gemini half and H2/H3 the Luna half.
- **Status: verified as a fact about the record; supported as the leading explanation for the Gemini decline.**

---

## 7. Material-design findings

**Q1 — Are the Reg B and FCRA rules sufficiently separate to prevent merging of similarly named concepts?**
Yes, and past the point of usefulness. `regulation_b.md` states *"FCRA analysis is outside the scope of these questions"* and the playbook repeats *"FCRA is outside this experiment."* Separation is enforced at packet level (Reg B and FCRA official text never co-occur before `integration`), at aid level, and at instruction level (*"Foreign regimes receive typed handoffs only"*). No cell ever confused a principal reason with a score factor. **This objective is met with margin.**

**Q2 — Is there a sufficiently direct cross-law bridge telling the model when and how to combine the two complete analyses?**
**No. This is the central defect.** The bridge is `R7` + `P4`, and both point to a "separate Regulation B package" that does not contain the combination rule. The actual bridge — Comment 9(b)(2)-9 — arrives at `integration` unaccompanied by any instruction to revisit the deferral. `P4` says to load the Reg B package and *"apply its action-taken, timing, reasons, and combination rules without rewriting them here,"* naming a category of rule the package lacks. A model that follows `P4` literally must escalate.

**Q3 — Do the aids contain duplicated, conditional, or defer-to-another-packet language that competes with loaded official authority?**
Yes, four instances (§4, Proposition 3 table). The most damaging is `R7`'s *"This assembly step is a recommendation until the Regulation B authority is loaded"* — a condition that cannot be satisfied by the supplied Reg B packet. Candidate B's *"Whether both notice sets may appear in one document is unresolved"* is `R7`'s posture, transmitted intact through five stages.

**Q4 — Are any important propositions present only in official text but missing from the teaching aids?**
The reverse is the problem. Comment 9(b)(2)-9 is present in official text but reaches only two of nine stages, and no aid restates it — the aids actively deny it. In the other direction, the **25-month retention period is in the aids but in no candidate official text**, which is the more damaging asymmetry: the only route to a correct answer runs through a source the aid forbids citing.

**Q5 — Are any aid statements broader, narrower, or more uncertain than the official authority?**

| Aid statement | Official authority | Deviation |
|---|---|---|
| `R7`: *"The selected FCRA sources do not expressly decide whether Regulation B and FCRA items may appear in one document"* | Cmt 9(b)(2)-9 decides it in the same file | **More uncertain** — accurate about FCRA units, misleading about the packet as a whole |
| `R7`: *"If a combined document is allowed"* | Cmt 9(b)(2)-9 — Appendix C forms provide for both | **Narrower** — conditional where authority is affirmative |
| Reg B rules: *"25 months"* + *"Do not cite this summary"* | § 1002.12(b)(1), not supplied to candidates | **Broader** than any citable candidate source |
| Reg B rules: *"a 25-month retention rule measured from receipt"* | § 1002.12(b)(3) + Cmt 12(b)(3)-1 | Compressed; the "measured from receipt" branch is narrower than stated |
| `C1`/`R7`: *"review state law separately"* | No state-law authority supplied | **Broader** — invites out-of-scope content; two finals took the invitation |

**Q6 — Which exact material changes would most likely help Luna without adding noise or unsupported content for Gemini?**
Adding Comment 9(b)(2)-9 to `regulation_b.md` and repairing `R7`'s deferral both target the precise defect Luna showed and the precise proposition Gemini already had right — a model that already knows the answer gains nothing and loses nothing from being told it again by authority. By contrast, restoring the deleted `final_accounting` and analysis-stage clauses (§5.8) is the change most likely to *remove* Gemini's noise, since those deletions are what let unsourced draft content through. Neither change touches the propositions where all four cells already succeed.

---

## 8. Sol reconciliation

*Independent findings above were frozen to disk before these four files were opened. Nothing above was revised.*

### Agreement

| Point | Sol | Me |
|---|---|---|
| Luna control had the needed law and failed on a sticky open handoff | *"The current failed answer had the needed law. It lost quality because a legal path marked … the combined-document issue as unresolved."* | Same, with the stage located: first at `fcra/analysis`, survives `integration` despite comment 9 present |
| The IR instruction produced the repair | *"Integration did so. Verification and final prose kept the correction."* | Same; quoted the `"status":"resolved"` handoff object |
| Gemini's closure had no target to repair | *"The closure instructions therefore had no missing target to repair."* | Same |
| E-SIGN entered at the draft and was never removed | *"The E-SIGN issue appeared in the fresh source-free draft. The Regulation B path repeated it."* | Same, plus the control contrast: `CUR-GEM` **did** remove it at the same stage |
| The field gate cannot detect its own defect | *"the current gate checks field presence, not whether the field is legally source-bound"* | Same; quoted the passing `source_boundary` slot |
| Judge calibration shifted materially | *"moved from historical `90.300` to `95.700`"* | Same; 5.4 points on byte-identical text, 4× the treatment effect |
| Direction of both effects | Luna +10.6, Gemini −1.35 | Luna +12.500, Gemini −2.350 — same signs, larger magnitudes |
| n=1 limits | *"One run cannot prove that the closure wording, rather than ordinary Gemini variation, caused the peripheral additions."* | Agreed; H5 not excluded |

### Disagreement

**Disagreement 1 — the retention finding is not only evaluator misalignment.**
Sol: *"The candidate packet did contain the retention rule. This is evaluator misalignment, not a model-invented rule."* The first sentence is true only of the **teaching aid**, which opens *"Do not cite this summary."* No candidate packet contains § 1002.12 official text. So there are **two** defects, not one: an evaluator misalignment *and* a materials gap in which the only route to the correct answer requires disregarding the aid's own instruction. Sol's framing credits `CUR-GEM` for compliance and treats `CUR-LUNA`'s correct source-boundary read as unremarkable; on the record, Luna obeyed the aid and Gemini did not, and the scoring rewarded the violation.

**Disagreement 2 — the closure condition is not the two-rule bundle Sol says it is.**
Sol: *"this test evaluated the bundle and cannot identify which instruction caused the small loss,"* and *"Candidate packets were unchanged. No protocol deviation occurred."* Packets were indeed unchanged. **Stage instructions were not.** All nine were rewritten, deleting `"Use only the assigned packet"`, `"Resolve only interactions supported by the interaction packet"`, `"Compare the draft prose with the corrected record"`, and `"and source boundary"` (§5.8). Sol's recommendation to *"first separate the fixed-fact rule from the forced interaction-resolution rule"* is sound but insufficient — a clean factorial on the current closure scaffold would still carry all four deletions in every arm and could not recover the control behaviour.

**Disagreement 3 — the two Gemini timing errors are not equivalent.**
Sol: *"Both answers preserve the same timing error."* The control states the source limit and then coordinates: *"sets no separate numeric deadline (`A3`, `A4`); FCRA notice delivery is coordinated with and governed by the Regulation B July 31 deadline."* The treatment **deleted** the limit at `integration` and asserts harmonization with a standard that does not exist in the supplied text. Same conclusion, materially different source discipline — and the loss is traceable to one stage.

**Disagreement 4 — the Luna item-1/item-7 characterisation.**
Sol attributes `CLO-LUNA`'s item-7 decline to controls that *"should say more directly to store proof that report information contributed."* My trace locates a different and mechanical late-stage loss: the express Reg B adverse-action classification was present at `prose` and deleted at `final_accounting` during 445 → 314-word compression. Not a conflict in scoring — my scores are frozen and Sol's stand — but a different causal attribution, and mine names a stage.

**Disagreement 5 — asymmetric evaluator authority went unreported.**
`evaluator_supplement` is registered in the Gemini manifest and absent from the Luna manifest. Neither `results-v1.md` flags that the two closure judgments ran against different evaluator authority sets. Sol's Gemini file notes the calibration shift this caused but treats it as a within-experiment note rather than a cross-experiment comparability problem.

---

## 9. Recommended changes (5)

Smallest configuration and material edits only. No new code, no new stages, no retrieval machinery, no router. **No file was edited.**

### C1 — Repair `R7`'s unsatisfiable deferral *(highest expected value for Luna, zero new content for Gemini)*

**File:** `experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/interaction.md`, `R7` → "Required action or content".

**Replace:**
> The selected FCRA sources do not expressly decide whether Regulation B and FCRA items may appear in one document. Before release, load the separate Regulation B combination rule. If a combined document is allowed, keep each regime's content complete and clearly labeled. This assembly step is a recommendation until the Regulation B authority is loaded.

**With:**
> The selected FCRA sources do not by themselves decide whether Regulation B and FCRA items may appear in one document. The Regulation B authority in this packet does decide it: Comment 9(b)(2)-9 states that Sample forms C-1 through C-5 of appendix C provide for both the ECOA and FCRA disclosures. Once that comment is loaded, treat the combined-document question as answered and do not carry it forward as unresolved. Use one document only where every distinct Regulation B and FCRA requirement remains complete, clearly labeled, and separately identifiable.

**Why:** directly removes the trap in §4 Proposition 3. Adds no legal content beyond authority already in the same file.

### C2 — Restore the deleted preservation and source-exclusivity clauses *(highest expected value for Gemini)*

**File:** the closure stage instructions. Restore four control-condition strings verbatim:

- `regulation_b/analysis`, `fcra/analysis` — restore `"Use only the assigned packet."`
- `integration` — restore `"Resolve only interactions supported by the interaction packet."`
- `final_accounting` — restore `"Compare the draft prose with the corrected record."` and restore `"and source boundary"` to the restore list, so it reads: `"Restore every omitted material result, timing rule, content requirement, exception, control, and source boundary."`
- `integration_verification` — restore `"unresolved fact"` and `"resolved handoff"` to the preservation list.

**Why:** each maps to a documented regression (§5.8). Restoring them removes Gemini's noise without weakening the two closure treatments, which remain additive.

### C3 — Supply § 1002.12(b)(1) as candidate-side official authority

**File:** `packets/W1C-DENIAL/regulation_b.md`, official-authority section.

**Append:**
> Source: samples/regulation-b-1002-12.txt
> (b) Preservation of records —
> (1) Applications. For 25 months (12 months for business credit …) after the date that a creditor notifies an applicant of action taken on an application or of incompleteness, the creditor shall retain in original form or a copy thereof: (i) Any application that it receives … and any other written or recorded information used in evaluating the application …; (ii) A copy of the following documents if furnished to the applicant in written form …: (A) The notification of action taken; and (B) The statement of specific reasons for adverse action; and (iii) Any written statement submitted by the applicant alleging a violation of the Act or this part.

**Why:** the evaluator already holds this text (sha `79283cf5…`); the candidates do not. Supplying it closes the D6/§5.2 gap, makes the required item answerable without disobeying the aid, and aligns candidate and judge authority. It also resolves D3 for future runs.

### C4 — Make the `source_boundary` gate field provenance-bound

**File:** the `final_accounting` stage instruction.

**Append to the `field_evidence` sentence:**
> The `source_boundary` quote must state a limit of the supplied authority — a proposition the supplied packets do not establish, or a fact the fixed facts do not supply. It must not be a recommendation to consult law outside the supplied packets.

**Why:** `CLO-GEM` passed the gate using an E-SIGN sentence (§5.7). This is a one-sentence instruction change, not new machinery, and it makes the gate test what its name claims.

### C5 — Freeze stage instruction strings in the freeze manifest

**File:** both closure freeze manifests (and the template for future ones).

**Add a `stage_prompts` key** recording the exact first-line instruction and its sha256 for each of the nine stages, alongside the existing `core_prompt` entry.

**Why:** the §5.8 rewrite passed both freeze checks and both run logs because only `core_prompt` and packet hashes are frozen. Without this, no future treatment contrast is auditable, and "no protocol deviation" cannot be verified.

---

## 10. Smallest next experiment

**Interaction-resolution-only, on the restored control scaffold, both models.**

### Design

| Arm | Scaffold | Added instruction | Cells | Generations |
|---|---|---|---|---|
| Control | *(stored `CUR-LUNA`, `CUR-GEM` finals — no new calls)* | none | 2 | reuse |
| IR-only | **control stage wording verbatim** (C2 applied) | `interaction_resolution` at `integration`, `integration_verification`, `final_accounting` only | 2 | 3 each |

**Cost:** 6 new candidate flows (2 cells × 3 generations), 2 blind judge calls (one per model, all generations plus the stored control in the same call), no new packets, no new stages. The `fixed_fact_rule`-only and both-rules arms are **deliberately deferred** — the confound must be cleared before a factorial means anything.

### What supports the leading hypothesis

- **Luna:** IR-only reproduces most of the +12.500 gain, and `integration` marks the combined-document handoff `"resolved"` in all three generations. → Supports H2/H3-repair: the gain came from the named treatment acting on the `R7` trap, not from the scaffold rewrite.
- **Gemini:** IR-only is flat within noise, **and** the FCRA no-numeric-deadline statement survives `integration` in all three generations, **and** no E-SIGN or appraisal content reaches any final. → Supports H7: the −2.350 was caused by the deleted `"Use only the assigned packet"` and `"and source boundary"` clauses, not by the closure instructions.

### What falsifies it

- **Luna:** IR-only fails to reproduce the gain, or the handoff stays open in ≥2 of 3 generations. → The repair came from the scaffold rewrite or from `fixed_fact_rule`, not from `interaction_resolution`. Run the `fixed_fact_rule`-only arm next.
- **Gemini:** IR-only still loses the FCRA source limit at `integration`. → H7 is wrong for §5.6, and the IR instruction really does over-generalise. Narrow the IR wording to name the combined-document handoff exclusively and forbid deleting stated source limits.
- **Either model, high within-cell spread across the 3 generations** (aggregate range ≳ 4 points, or the E-SIGN leak appearing in only 1 of 3): → H5 dominates, the observed deltas are inside candidate sampling noise, and no configuration should be promoted from n=1 evidence.

### Preconditions

Apply **C3** and **C5** before the run so candidate and judge hold the same § 1002.12 authority and the stage prompts are frozen and auditable. Judge all generations plus the stored control in a **single blind call per model** — the 5.4-point calibration shift on identical text (§6 H6) makes cross-call absolute comparison unusable.

---

## 11. Limits and uncertainty

**Sample.** One generated answer per model per condition. No variance estimate exists anywhere in this record. Nothing here is a stable model effect, and I make no general claim about Luna or Gemini. My blind deltas (+12.500 / −2.350) and Sol's (+10.6 / −1.35) agree in sign, which strengthens direction but not magnitude — the two evaluations share the same four stored answers.

**Causal confounding.** Because all nine stage instructions changed together, no arm in this record isolates any single instruction. My attribution of specific regressions to specific deleted clauses is a stage-level mapping between a documented text deletion and a documented output change at the same stage. It is strong circumstantial evidence, not a manipulation.

**Scope.** `W1C-DENIAL` only. I did not read `W1C-ACCOUNT`, `W1C-COUNTEROFFER`, `RB-02`, `FCRA-AN-01`, the earlier unmatched Luna repair, single-law controls, application code, or the experiment runner scripts. Exposure claims rest on resolved `messages.json` and embedded-packet hashes, as the method required.

**Sol material.** I read only the four permitted files, after freezing my trace. I did not read `analysis-v1.json`, the judge normalized outputs, `source-coverage-v1.md`, `test-protocol-v1.md`, or any oracle packet.

**Law.** Confined to authority inside the candidate packets and the § 1002.12 evaluator supplement. No web research, no outside law. My statement that no supplied FCRA unit sets a numeric § 615(a) delivery period is a statement about this record.

**Scores.** My four blind scores are frozen and unchanged. Section 5.2 recharacterises the *cause* of my Findings 1 and 5 — from candidate misstatement to materials gap — because § 1002.12 was evaluator-side only. That is a causal reclassification for this audit, not a rescore.

**Two claims I hold with lower confidence.** First, that the IR instruction's "delete any unresolved item" pressure generalised from the combined-document handoff to the FCRA timing limit — the competing scaffold explanation is at least as good, which is why the proposed experiment discriminates between them. Second, that Luna's explicit refusals (*"Do not rely on the source-free draft"*) reflect a durable behavioural difference rather than a single-sample coincidence; two observations on one question cannot establish that.

**Main conclusion, restated with evidence level.** The separation is **mixed-cause**: materials and their use for Luna's gain (materials defect verified by direct quotation; treatment repair verified by stage trace), an **uncontrolled instruction confound** for Gemini's loss (deletions verified verbatim; causal link supported but not manipulated), and a **large, separate evaluation artifact** in the absolute scores (verified — 5.4 points on byte-identical text). **Evidence level: high for the mechanisms, low for the magnitudes, insufficient for any promotion decision.**
