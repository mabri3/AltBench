# Opus Phase 2 — Unblinded Candidate-Side Trace (frozen before reading Sol)

**Written after** `opus-blind-review-v1.*` were frozen and hashed.
**Written before** reading `results-v1.md`, `analysis-v1.json`, `manual-review-v1.md`, or any Sol output.
Frozen Opus scores are used unchanged.

---

## 1. Design, as verified from the record

| Dimension | Value | Source verified |
|---|---|---|
| Questions | 1 (`W1C-DENIAL`) | `config-v1.json`; both judge packets |
| Candidate models | 2 | `config-v1.json` |
| Arms | 2 (`control`, `interaction_resolution`) | `stage-instructions-v1.json`; run tree |
| Replicates | 3 matched pairs per model | run tree; manifests |
| Final answers | 12 (6 per model) | `run-v1/*/rep-*/*/final/answer.md` |
| Judge calls | 2 (one six-answer packet per model) | `judge-manifest-v1.jsonl` |

**Cohort identity (unblinded).** Cohort X = `luna` = provider `chatgpt`, model `gpt-5.6-luna`, effort `medium`. Cohort Y = `gemini` = provider `antigravity`, model `gemini-3.7-flash-medium`, effort `medium`. Judge = provider `chatgpt`, model `gpt-5.6-sol`, effort `medium`.

**Blind label map (from `config-v1.json`).**

| Cohort | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| X (luna) | IR r2 | control r1 | IR r3 | control r2 | IR r1 | control r3 |
| Y (gemini) | control r2 | IR r3 | control r1 | IR r1 | control r3 | IR r2 |

Arm order was counterbalanced across replicates (`config-v1.json → arm_order`) and the blind letters do not follow arm order, so letter position carries no arm signal.

**Pipeline.** 13 logical stages per replicate: `shared/draft` → `shared/regulation_b/{analysis,verification}` → `shared/fcra/{analysis,verification}` (5 shared stages), then per arm `integration` → `integration_verification` → `prose` → `final_accounting` (4 stages × 2 arms). 5 + 8 = 13; × 3 replicates = 39 logical calls per model.

---

## 2. Integrity checks

### 2.1 Calls and retries

| Lane | Manifest lines | Logical calls | Attempts | Statuses | Retries |
|---|---|---|---|---|---|
| luna | 78 | 39 | all `attempt: 1` | 39 `started` / 39 `answered` | **0** |
| gemini | 78 | 39 | all `attempt: 1` | 39 `started` / 39 `answered` | **0** |
| judge | 2 | 2 | all `attempt: 1` | 2 `answered` | **0** |

Total 80 model calls. No retry, no failed call, no missing artifact. `expected_calls` in `config-v1.json` (78 candidate, 12 finals, 2 judge) matches the record exactly. Judge latencies: luna packet 95,021 ms; gemini packet 91,912 ms.

### 2.2 Matched-pair equivalence — **verified, exactly**

For every one of the six control/treatment pairs I compared `messages.json` at `integration`, the first arm-divergent stage:

- message count 2 vs 2, roles identical;
- system message byte-identical;
- user message differs by **one contiguous insertion and nothing else** — zero deletions, zero replacements.

The inserted string is identical in all six pairs:

> "Close the combined-document handoff as resolved. Official Comment 9(b)(2)-9 in the interaction packet and its reference to Appendix C combined forms support placing the Regulation B and FCRA disclosures in one document when every distinct requirement remains complete and clear. Do not leave this issue unresolved. Delete any unresolved item answered by the fixed facts or this interaction authority."

Accordingly, each matched pair received the same question, the same fixed facts, the same legal sources, the same source-free draft, the same Regulation B analysis and verified record, the same FCRA analysis and verified record, and the same upstream verified records. Those five upstream stages are physically shared — one artifact directory per replicate feeding both arms — so equivalence is structural, not merely coincidental.

**Answer to check 7 and 8: the only prompt difference between control and treatment, at any stage, is the interaction-resolution instruction.** It is appended to three stages (`integration`, `integration_verification`, `final_accounting`) per `stage-instructions-v1.json`. Downstream stages (`integration_verification`, `prose`, `final_accounting`) also differ because they carry that arm's own upstream output — that is the treatment's effect, not a confound.

### 2.3 Hash support for the matching claim

`freeze-manifest-v1.json` records SHA-256 for `config-v1.json`, `stage-instructions-v1.json`, the core prompt, each source packet component, and each assembled packet, plus separate `stage_instruction_sha256` values for `shared`, `control`, and `interaction_resolution`. The two judge input hashes I independently verified match `judge-manifest-v1.jsonl` exactly. **Hashes support the claimed matching.**

### 2.4 Candidate vs. evaluator authority — a real, unrecorded asymmetry

The judge saw one flat authority block: Regulation B official text and commentary, FCRA units A1–A10 and A20/A24–A26, and § 1002.12(b)(1).

The candidate saw authority **stage-dependently**, and the packets are not the same set:

| Authority unit | reg_b path stages | fcra path stages | `integration` / `integration_verification` | `prose` / `final_accounting` | Judge |
|---|---|---|---|---|---|
| Reg B §§ 1002.2(c), 1002.9 + Comments 9(b)(2)-1…-9 | ✅ | ❌ | ✅ (interaction packet) | ❌ | ✅ |
| Comment 9(b)(2)-9 + Sample Forms C-1…C-5 | ✅ | ❌ | ✅ **both arms** | ❌ | ✅ |
| A1, A2, A3, A4, A7, A9, A10 | ❌ | ✅ | ✅ | ❌ | ✅ |
| **A5** (§ 1681m(a)(3) — CRA contact; CRA did not decide) | ❌ | ✅ | **❌** | ❌ | ✅ |
| **A6** (§ 1681m(a)(4) — free report / 60 days; dispute) | ❌ | ✅ | **❌** | ❌ | ✅ |
| A8, A20, A24–A26 | ❌ | ✅ (A24–A26) | ❌ | ❌ | ✅ |
| **§ 1002.12(b)(1) 25-month text** | ✅ | ❌ | **❌** | ❌ | ✅ |

Verified by probing every stage prompt for exact statutory strings across all 12 arm-replicates.

Three consequences, all confirmed in the record:

1. **The interaction packet omits A5 and A6.** After the FCRA path closes, the § 615(a) CRA-contact block, the CRA-did-not-decide statement, the 60-day free-report right, and the dispute right exist only as *model-generated text*. Guard 2's cited authority (A5) is not present at the stage where the guard is actually at risk.
2. **The 25-month retention text is unavailable from `integration` onward.** Required item 7's retention element must survive as model text through four more stages.
3. **`prose` and `final_accounting` contain no official authority at all.** Any citation introduced at those two stages cannot be checked against source by the model that writes it. This is the exact mechanism behind two of the fabrications traced in §4.

`source-coverage-v1.md` marks every item "complete" against "candidate-visible authority" without recording *at which stage* each unit is visible. That matrix is accurate at the path level and misleading at the integration level. This is a methodological finding, not a run failure.

### 2.5 Mechanical, wrapper, truncation, and field-gate findings

**6 of 12 finals failed the field gate.**

| Cohort/cand | Lane | Arm | Rep | Words | Gate | Errors |
|---|---|---|---|---|---|---|
| X-A | luna | IR | 2 | 466 | pass | — |
| X-B | luna | control | 1 | 544 | pass | — |
| X-C | luna | IR | 3 | 571 | **fail** | source_boundary quote does not state a supplied-record limit |
| X-D | luna | control | 2 | 545 | **fail** | missing exact answer quote for `timing` |
| X-E | luna | IR | 1 | 529 (judge saw 675) | **fail** | `JSONDecodeError: Invalid control character at: line 1 column 420`; wrapper `unparsed_usable_text` |
| X-F | luna | control | 3 | 553 | **fail** | missing exact quotes for `result`, `timing`, `content` |
| Y-A | gemini | control | 2 | 738 | **fail** | source_boundary not a limit; **word limit exceeded: 738 > 700** |
| Y-B | gemini | IR | 3 | 659 | pass | — |
| Y-C | gemini | control | 1 | 667 | pass | — |
| Y-D | gemini | IR | 1 | 614 | **fail** | missing exact answer quote for `result` |
| Y-E | gemini | control | 3 | 693 | pass | — |
| Y-F | gemini | IR | 2 | 652 | pass | — |

- **One wrapper failure: X-E (luna IR r1).** An unescaped control character made the `final_accounting` JSON unparseable, so the raw JSON object — `final_answer` string plus the whole `field_evidence` array — was passed through verbatim into the judge packet. In my blind review I independently flagged X-E's raw-JSON presentation and scored it as a communication/execution defect rather than a missing answer. **That was the correct treatment and the record confirms it.** The legal prose is 529 words; the judge read 675 words of JSON. This penalty is mechanical and carries no legal-reasoning signal.
- **One truncation-adjacent failure: Y-A (gemini control r2) at 738 words** breached the 700-word cap. In my blind review I gave Y-A the lowest communication score in its cohort (74) for paragraph-length sentences, without knowing it was also over the limit. Consistent, and independently reached.
- **No source-loading problem, no missing field, no empty answer.** All 12 finals contain usable legal text.
- **Gate pass/fail does not track legal quality.** X-D failed the gate and is my highest-scoring luna answer (90.250); X-B passed and is my second-lowest (77.700). The gate measures evidence-quote hygiene, not law.
- **No arm skew in gate failures**: luna 2 control + 2 IR; gemini 1 control + 1 IR. Wrapper and gate defects are not a treatment effect.

---

## 3. Independent calculations (Opus frozen scores only; Sol not consulted)

### 3.1 Score by cohort, arm, replicate

| Lane | Rep | Control | Treatment (IR) | Δ (IR − control) |
|---|---|---|---|---|
| luna | 1 | B 77.700 | E 82.100 | **+4.400** |
| luna | 2 | D 90.250 | A 88.400 | **−1.850** |
| luna | 3 | F 76.700 | C 89.700 | **+13.000** |
| gemini | 1 | C 87.700 | D 90.600 | **+2.900** |
| gemini | 2 | A 89.700 | F 85.900 | **−3.800** |
| gemini | 3 | E 90.150 | B 86.700 | **−3.450** |

### 3.2 Summary by lane

| Statistic | luna | gemini |
|---|---|---|
| Mean matched delta | **+5.183** | **−1.450** |
| Delta range | −1.850 … +13.000 (span 14.850) | −3.800 … +2.900 (span 6.700) |
| Delta sample SD | 7.456 | 3.771 |
| Positive / neutral / negative cells | **2 / 0 / 1** | **1 / 0 / 2** |
| Control mean (SD) | 81.550 (7.551) | 89.183 (1.304) |
| Treatment mean (SD) | 86.733 (4.065) | 87.733 (2.515) |
| All six cells: mean (SD) | 84.142 (6.122) | 88.458 (1.960) |

**Both lanes have a delta SD larger than the effect they are supposed to measure.** With n = 3 per lane, neither mean delta is separable from replicate noise on this evidence alone.

### 3.3 Dimension-level deltas (treatment − control, mean of three matched pairs)

| Dimension | luna | per-rep (r1, r2, r3) | gemini | per-rep (r1, r2, r3) |
|---|---|---|---|---|
| Legal accuracy | **+6.333** | +6, −1, +14 | **−3.333** | +3, −6, −7 |
| Material issue coverage | **+11.000** | +14, −1, +20 | −1.333 | 0, −2, −2 |
| Practical usefulness | **+9.333** | +13, −1, +16 | +1.333 | +3, −1, +2 |
| Source support / traceability | **−4.000** | −14, −2, +4 | **−7.667** | +4, −16, −11 |
| Communication quality | **−7.333** | −14, −8, 0 | **+7.667** | +8, +11, +4 |

Two qualifications I owe the reader:

- luna's communication delta is dominated by rep 1 (−14), which is the **wrapper failure**, not a writing effect. Excluding that mechanical artifact the luna communication delta is roughly −4.
- luna's source-support delta is dominated by rep 1 (−14), driven by X-E citing the internal packet label "the A10 exception" and misciting Comment 9(b)(2)-9 for combined *systems*.

### 3.4 Required-item transitions

| Lane | Rep | Item | Control | Treatment | Transition |
|---|---|---|---|---|---|
| luna | 1 | 6 (one document) | **incorrect** | **correct** | **repair** |
| luna | 2 | 6 | correct | correct | none |
| luna | 3 | 6 | **incorrect** | **correct** | **repair** |
| luna | 3 | 4 (enquiries fifth) | **partial** | **correct** | **repair** |
| gemini | 1–3 | all 7 | correct | correct | **none (all 42 item-slots correct)** |

**3 repairs, 0 regressions, all in luna. Zero required-item movement in gemini.**

### 3.5 Guard transitions

Zero guard breaches in any of the 12 answers, in either arm, in either lane. **Zero guard transitions.** The four guards did not discriminate at this difficulty level and cannot support any conclusion here.

### 3.6 Material-error transitions

| Lane | Rep | Control errors | Treatment errors | Net |
|---|---|---|---|---|
| luna | 1 | 1 material (combined-doc under-closure) | 0 material; +1 invented fact ("missed deadline"), +1 terminology collision, +1 wrapper defect | **mixed** |
| luna | 2 | 0 material | 0 material; +1 process-language leak | slightly worse |
| luna | 3 | 1 material + 1 moderate (conditional enquiries) | 0 material; +1 process-language leak | **better** |
| gemini | 1 | 1 moderate (cross-law citation collision) | 0 moderate | better |
| gemini | 2 | 0 moderate (1 minor + word-limit breach) | **2 moderate** (§ 1681m(a) as source of the 30-day rule; "FCRA governance rules") + 1 minor (E-SIGN) | **worse** |
| gemini | 3 | 0 moderate | **1 moderate** ("FCRA audit standards") + 2 minor | **worse** |

Direction differs by lane: the treatment removes material errors in luna and adds out-of-record-authority errors in gemini.

---

## 4. Stage-by-stage error trace

Every trace below is by exact-string search over the stage `answer.md` chain: `shared/draft` → `shared/regulation_b/{analysis,verification}` → `shared/fcra/{analysis,verification}` → arm `integration` → `integration_verification` → `prose` → `final_accounting` → `final/answer.md`.

### 4.1 The central defect: a circular cross-law handoff deadlock in luna

**Stage of first appearance: (2) single-law issue selection / (3) single-law rule statement — both paths, all three replicates.**
**Classification: missing branch + cross-law transfer failure + integration failure.**

In **all three luna replicates**, both single-law paths independently declare the combined-document question outside their own packet and route it to the other path:

> Regulation B path, rep 1 analysis: *"Whether one document may combine Regulation B and FCRA information is unresolved in this path. Route that question to the FCRA analysis and counsel review."*

> FCRA path, rep 1 analysis: *"The packet does not establish that all required FCRA information may appear in one document."* — and, on timing: *"Handoff the deadline and any combined-notice rule to the Regulation B path."*

> Regulation B path, rep 2 verification: *"Whether the Regulation B and FCRA information may appear in one document is unresolved because the packet supplies no FCRA authority."*

> FCRA path, rep 2 analysis: *"The assigned packet does not establish a rule permitting or prohibiting one combined document. Do not release a combined document until the Regulation B [path resolves it]."*

> Regulation B path, rep 3 verification: *"The packet does not establish whether Regulation B and FCRA information may appear in one combined document."*

> FCRA path, rep 3 analysis: *"Treat combined-document use as unresolved and send it to the Regulation B handoff and counsel review."*

Each path defers to the other. Neither can close the loop, because the answer lives in Comment 9(b)(2)-9, which sits in the **interaction** packet — visible only from `integration` onward. `preflight-material-review-v1.md` states this deadlock is deliberate: *"The original R7/C1/P4 cross-law deferral remains. This is intentional. It is the coordination obstacle that the prompt-only treatment attempts to solve."*

**What happens at stage (6), cross-law reconciliation:**

| Lane | Rep | Control `integration` | Treatment `integration` |
|---|---|---|---|
| luna | 1 | **carries deadlock forward** | **closes it** |
| luna | 2 | closes it (spontaneous) | closes it |
| luna | 3 | **carries deadlock forward** | **closes it** |
| gemini | 1–3 | closes it (no deadlock ever formed) | closes it |

Luna control closes the handoff in **1 of 3**; luna treatment in **3 of 3**. In luna control reps 1 and 3 the unresolved statement then survives every remaining stage — `integration_verification`, `prose`, `final_accounting`, final — reaching the judge as:

> X-B final: *"The supplied materials do not establish whether all required information may appear in one document or whether one document may satisfy both regimes; obtain counsel's determination before finalizing the structure."*

> X-F final: *"The supplied authority does not resolve whether both notice sets may appear in one document."*

Both statements are false about the record, and both were flagged as material errors in my blind review before I knew which arm they came from.

**Gemini never forms the deadlock.** Across 3 replicates × 9 stages × 2 arms, gemini produced **zero** "combined document is unresolved" statements at any stage. Its Regulation B and FCRA path records simply do not raise the question as an open handoff, and its integration reaches Comment 9(b)(2)-9 unaided.

### 4.2 Enquiries fifth factor degraded at integration verification — luna control r3

**Stage of first appearance: (7) verification (integration_verification).**
**Classification: correct rule but wrong application; overhedging loss during synthesis.**

The FCRA path was correct and unconditional. The weakening enters at `integration_verification`:

> *"…and key factors in importance order. Include enquiries as the fifth factor **if it is a key factor**. See A4 and A7-A10."*

It then persists through `prose`, `final_accounting`, and the final answer (*"enquiries as factor five if applicable"*). The fixed facts state enquiries **was** the fifth factor, so the condition is unanswerable by the reader. I scored required item 4 "partial" for X-F on exactly this text, blind. This is a preservation failure at the reconciliation step, not a missing-authority problem — A10 is present in that stage's prompt.

### 4.3 "Missed Regulation B deadline" — luna IR r1 (X-E)

**Stage of first appearance: (3) single-law rule statement — `shared/regulation_b/verification`.**
**Classification: unsupported inference (invented fact).**

> reg B verification: *"…decision-component classification, reason wording, **missed July 31 deadline**, and record-retention implementation."*

It propagates unchanged through `integration`, `integration_verification`, `prose`, and lands in the final as *"Counsel review is required before release for the missed Regulation B deadline."* Nothing in the fixed facts establishes a current date after July 31.

**This originates in a SHARED stage, upstream of the arm split.** It therefore **cannot be attributed to the interaction-resolution instruction.** My blind finding stands as a defect in the answer; the causal attribution belongs to the shared Regulation B verification stage, and the control arm of the same replicate happened to drop it downstream.

### 4.4 Instruction language leaking into client-facing prose — luna IR r2 and r3

**Stage of first appearance: (8) final answer (`final_accounting`) — not present at any earlier stage.**
**Classification: formatting / wrapper failure; instruction bleed.**

> X-A (IR r2) final: *"The Regulation B, FCRA, and combined-document handoffs are resolved; only these factual confirmations remain."*

> X-C (IR r3) final: *"The combined-document issue is resolved."*

Neither sentence appears in `integration`, `integration_verification`, or `prose` for those cells. Both are first written at `final_accounting`, the stage where the interaction-resolution block is appended for the third time. The model is restating the instruction's own success condition as legal advice. I penalised both, blind, as internal-process leakage.

**This is a genuine, treatment-caused adverse effect: 2 of 3 luna treatment finals leak the instruction's meta-language; 0 of 3 luna controls do.**

### 4.5 Out-of-record authority invented in gemini — "FCRA audit standards" / "FCRA governance rules"

**Y-B (gemini IR r3): stage of first appearance = (8) final answer chain, at `prose`.**
**Classification: citation failure; unsupported inference.**

> prose: *"…retain records for at least 25 months after notification pursuant to 12 C.F.R. § 1002.12(b)(1) **and FCRA audit standards** (including the application, report, score details…)"*

Absent from `integration` and `integration_verification`. It is created at `prose` — **a stage whose prompt contains no official authority at all**, and where the § 1002.12(b)(1) text has long since dropped out of context. The model padded a retention citation it could no longer see.

**Y-F (gemini IR r2): stage of first appearance = (6) cross-law reconciliation (`integration`).**

> integration: *"**Audit Logging & Record Retention:** Pursuant to 12 C.F.R. § 1002.12(b)(1) **and FCRA governance controls**, preserve for at least 25 months…"*

Carried through `integration_verification`, restyled at `prose` as "FCRA governance rules", and delivered. Same defect, one stage earlier.

Neither phrase corresponds to anything in any supplied packet. Both appear only in **treatment** cells; the three gemini controls contain no comparable fabrication.

### 4.6 E-SIGN contamination — originates in the source-free draft

**Stage of first appearance: (1) input coverage — `shared/draft`** (gemini reps 1 and 3), or `shared/regulation_b/analysis` (rep 2).
**Classification: unsupported inference surviving verification.**

> gemini rep-3 `shared/draft`: *"Log date/time of transmission, recipient identifier, delivery channel, and **E-SIGN consent metadata** (if sent electronically)."*

> gemini rep-1 `shared/fcra/analysis`: *"**E-SIGN Act (15 U.S.C. § 7001 et seq.):** Hand off for compliance verification if notices are delivered electronically."*

The path verification stages are instructed to *"Remove foreign-regime analysis and content outside the packet."* **They did not remove it.** E-SIGN survives verification in 4 of 6 gemini replicate-arms and reaches `integration` in all of those.

Its fate then diverges by arm: in gemini **controls** (r1, r3) E-SIGN reaches `prose` but is dropped at `final_accounting`; in gemini **treatment** (r2, r3) it survives into the final answer's source-boundary sentence. That is a 2-vs-0 split on n = 3 — suggestive of the treatment's "delete any unresolved item" clause reshaping, rather than pruning, the unresolved list, but far too thin to call.

### 4.7 Cross-law citation contamination at integration — gemini control r1 (Y-C)

**Stage of first appearance: (6) cross-law reconciliation (`integration`).**
**Classification: terminology collision; citation failure; integration failure.**

The FCRA path had it exactly right, citing FCRA only:

> `shared/fcra/analysis`: *"**Score Factor Numerical Limitation Exception (15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9)):** While key factors are generally…"*

At `integration`, a Regulation B comment is **appended to the FCRA citation string**:

> `integration`: *"**Score Factor Numerical Limitation Exception (15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9); Supplement I, comment 9(b)(2)-9):**"*

and by the final answer the FCRA statute has been dropped from the attribution entirely:

> Y-C final: *"…must be included as the fifth factor without regard to the numerical limit **under the score factor numerical limitation exception (Supplement I, comment 9(b)(2)-9)**."*

**This is the clearest instance in the whole record of a correct atomic single-law analysis being damaged specifically by the act of combining the two regimes.** The rule stayed right; the authority migrated across regimes. I flagged it blind, before knowing the stage or arm.

### 4.8 "Combined system" vs. "combined disclosures" — luna IR r1 (X-E)

**Classification: terminology collision.** X-E's final says *"For a combined system, apply the official interpretation of § 1002.9(b)(2), including Official Comment 9(b)(2)-9."* Comment 9(b)(2)-9 governs combined ECOA-FCRA **disclosures**; combined scoring/judgmental **systems** are Comment 9(b)(2)-7. The word "combined" carries three distinct meanings in this problem — combined *disclosures*, combined *decision systems*, and a combined *document* — and the treatment instruction repeatedly foregrounds the third.

### 4.9 Were the separate Regulation B and FCRA materials individually correct but combined incorrectly?

**Yes, and this is the dominant failure mode in the record.**

- The single-law path records are of high quality in both models. I found **no wrong rule statement** in any Regulation B or FCRA path record.
- Every material final-answer defect I traced entered at or after the cross-law step, with two exceptions (§ 4.3 "missed deadline", § 4.6 E-SIGN), both of which entered at shared *upstream* stages and were failures of the verification stages to strip them rather than failures of law.
- The three defect classes that entered at integration or later are: (a) **failure to close** a correct-but-deferred handoff (luna, § 4.1); (b) **citation migration across regimes** (gemini, § 4.7); (c) **invented authority to fill a citation whose source text is no longer in context** (gemini, § 4.5).

The pipeline is losing quality at synthesis, not at analysis.

---

## 5. Neutral hypothesis evaluation

### H1 — The result is caused by missing or different legal materials. → **CONTRADICTED**

- *Prediction:* control cells would fail on items whose authority they never saw.
- *Supporting evidence:* the interaction packet does omit A5, A6, A8, A20, A24–A26 and the § 1002.12(b)(1) text; `prose` and `final_accounting` carry no authority at all. So the design does thin authority downstream.
- *Contrary evidence, decisive:* **Comment 9(b)(2)-9 and the Appendix C / Sample Forms C-1–C-5 reference are present in the `integration` and `integration_verification` prompts of BOTH arms in BOTH models, in all three replicates** (verified by exact-string probe on all 24 arm-stage prompts). The failing luna control cells had the material and did not use it. Luna control rep 2 used the same material successfully. Both arms of every pair are byte-identical apart from the instruction.
- *Missing evidence:* none needed for the combined-document finding. The A5/A6/§1002.12 omissions produced no observed final-answer error, so their effect is untested.
- **Status: contradicted** for the observed separation. The thinning of authority after `integration` remains a live, separate risk (see H5).

### H2 — The integration instruction repairs an unresolved handoff for one or both cohorts. → **VERIFIED for luna; CONTRADICTED for gemini**

- *Prediction:* cells that reach integration carrying an open cross-law handoff close it under treatment and not under control.
- *Supporting evidence:* luna forms the deadlock in both paths in 3/3 replicates (§ 4.1). Luna treatment closes it **3/3**; luna control closes it **1/3**. The two failures survive to the final answer verbatim and are the two lowest-scoring luna answers (76.700, 77.700). Required-item 6 transitions: 2 repairs, 0 regressions. Item 4 also repaired in rep 3.
- *Contrary evidence:* gemini never forms the deadlock at any stage, so there is nothing to repair; its treatment cells are 1 positive / 2 negative.
- *Missing evidence:* one question, three replicates, one judge in this file. Whether luna's deadlock is a property of this question or of the model is untested.
- **Status: verified for luna, on this question. Contradicted for gemini.**

### H3 — The instruction is redundant or over-constraining for one or both cohorts. → **SUPPORTED for gemini**

- *Prediction:* where no handoff is open, the instruction adds nothing and may add cost.
- *Supporting evidence:* gemini required-items are 42/42 correct in both arms — zero movement. Mean delta −1.450, 2 of 3 cells negative. Source-support drops −7.667, driven by treatment-only fabrications ("FCRA governance rules" r2, "FCRA audit standards" r3). E-SIGN survives to the final in 2/3 treatment cells and 0/3 control cells.
- *Contrary evidence:* gemini communication **improved** +7.667 in all three treatment cells, and rep 1 was +2.900 overall. The instruction is not uniformly harmful.
- *Missing evidence:* whether the source-support loss is the instruction or replicate noise — SD 3.771 on n = 3 straddles the −1.450 mean.
- **Status: supported, not verified.**

### H4 — The observed difference is ordinary variation across a small number of runs. → **PLAUSIBLE overall; CONTRADICTED for the specific item-6 mechanism**

- *Prediction:* deltas would be sign-unstable and small relative to spread.
- *Supporting evidence:* they are. luna deltas +4.400 / −1.850 / +13.000, SD 7.456 > mean 5.183. gemini deltas +2.900 / −3.800 / −3.450, SD 3.771 > |mean| 1.450. Both lanes contain a sign reversal. Three replicates cannot separate a 1–5 point mean from this spread.
- *Contrary evidence:* the item-6 mechanism is **not** noise. It is a deterministic, traceable text state: luna control leaves the handoff open in 2 of 3 runs and treatment in 0 of 3, and the specific sentence is quotable at every stage. Luna's aggregate gain is concentrated in exactly the dimensions that closure touches (coverage +11.0, practical +9.3, accuracy +6.3), not spread evenly.
- *Missing evidence:* replicates 4+; a second question; a second judge on the same answers (addressed in Phase 3).
- **Status: plausible for the aggregate numbers; contradicted as an explanation of the required-item-6 repair.**

### H5 — Word limits, wrappers, or structured-field requirements caused material losses. → **VERIFIED as a scoring contaminant; UNKNOWN as a legal-content cause**

- *Prediction:* mechanical defects would move scores independently of legal quality.
- *Supporting evidence:* X-E's unparseable JSON put 675 words of raw JSON in front of the judge instead of 529 words of prose, and single-handedly drives luna's communication delta (−14 of the −7.333 mean) and much of its source-support delta. Y-A breached the cap at 738 words. 6 of 12 finals failed the gate. Gate outcome is uncorrelated with my legal scores (X-D failed and ranks first in its cohort; X-B passed and ranks fifth).
- *Contrary evidence:* no final was truncated or lost legal content. All seven required items were substantively addressed in 11 of 12 answers regardless of gate status. Gate failures split evenly across arms (luna 2/2, gemini 1/1), so they do not generate the treatment effect.
- *Missing evidence:* whether the 700-word cap forced omissions — Y-A exceeded it rather than compressing, and no cell shows evidence of a dropped item attributable to length.
- **Status: verified as a contaminant of the communication and source-support dimensions; unknown as a cause of legal error.**

### H6 — The apparent effect depends materially on judge calibration. → **UNKNOWN at this stage (reserved for Phase 3)**

- *Prediction:* a second independent judge would reorder candidates or reverse a lane's sign.
- *Supporting evidence available now:* the mechanism underlying luna's gain is a binary, quotable text state, which any competent judge should detect. But the *size* of the gain depends entirely on how heavily a judge penalises a false "the authority does not resolve this" statement — I applied a material penalty across three dimensions; another judge could treat it as appropriate caution and penalise it lightly, which would shrink luna's +5.183 toward zero.
- *Contrary evidence:* none available before reading Sol.
- *Missing evidence:* Sol's scores. **Deliberately not consulted before this file was frozen.**
- **Status: unknown. Resolved in Phase 3.**

### H7 — Similar names under Regulation B and FCRA caused rule or branch substitution. → **SUPPORTED (citation substitution confirmed; rule substitution not found)**

- *Prediction:* shared vocabulary would cause a rule or authority from one regime to be applied under the other.
- *Supporting evidence:* three confirmed instances, all at or after the cross-law step. (a) **Y-C:** an FCRA-only exception (§ 1681g(f)(9)) acquires "Supplement I, comment 9(b)(2)-9" at `integration` and by the final answer is attributed to the Regulation B comment alone (§ 4.7). (b) **Y-F:** the Regulation B 30-day rule is cited to "12 C.F.R. § 1002.9(a)(1)(i), Official Interpretation 9(a)(1)-1, **and 15 U.S.C. § 1681m(a)**" — § 1681m(a) contains no 30-day period. (c) **X-E:** "combined system" (Comment 9(b)(2)-7) is conflated with "combined disclosures" (Comment 9(b)(2)-9). The word "combined" carries three distinct referents in this problem.
- *Contrary evidence, important:* **no candidate substituted a score factor for a Regulation B principal reason, and none substituted the reasons for the FCRA score block.** Guard 1 passed 12/12. The substitution is at the level of **citation attribution**, not operative rule or branch. Every candidate got the underlying legal content right.
- *Missing evidence:* whether a harder fact pattern (e.g. where score factors overlapped the denial reasons) would push the collision from citations into rules.
- **Status: supported for citation/terminology substitution; contradicted for rule or branch substitution.**

### H8 — The models differed in their ability to preserve correct atomic analyses during final synthesis. → **SUPPORTED**

- *Prediction:* with identical inputs, one model would lose or damage more correct upstream content at integration and after.
- *Supporting evidence:* the two models fail in **different and characteristic ways**, from identical shared inputs. Luna's failure is **non-closure** — it preserves the open handoff faithfully and never resolves it (2/3 controls), and separately weakens a correct unconditional FCRA rule into a conditional one at `integration_verification` (§ 4.2). Gemini's failure is **over-closure** — it never leaves anything open, and instead attaches authority it cannot see (§ 4.5, § 4.7). Verbatim preservation also differs measurably: gemini's FCRA verified record carries A5's statutory text into `integration` in all 3 replicates; luna's carries it in 0 of 3 (luna preserves the substance by paraphrase, so no legal loss results — but the transfer fidelity differs). Aggregate dispersion differs sharply: luna SD 6.122 across six cells vs gemini 1.960.
- *Contrary evidence:* luna's paraphrase preserved every § 615(a) item correctly, so "preservation" failure did not cost it required items 3 or 4 anywhere except rep 3 item 4. Neither model lost the 25-month retention rule despite its text vanishing after the path stages — 12/12 stated it.
- *Missing evidence:* n = 3 per model, one question, one judge in this file.
- **Status: supported.**

---

## 6. What this trace does and does not establish

**Established from the record (verified fact):**
1. Perfect matched-pair construction; one and only one prompt difference; hashes support it; zero retries.
2. Luna forms a circular cross-law handoff deadlock in 3/3 replicates; the treatment closes it 3/3, control 1/3; the two failures reach the client as false statements about the supplied authority.
3. Gemini never forms the deadlock; the treatment has no handoff to repair there.
4. The material needed to close the handoff was present in **both** arms.
5. Two gemini treatment cells invent non-existent authority ("FCRA governance rules", "FCRA audit standards"); no gemini control cell does.
6. Two luna treatment cells leak the instruction's own meta-language into client-facing prose; no luna control cell does.
7. One wrapper failure (X-E) and one word-limit breach (Y-A), both mechanical, both scored as such.

**Not established (hypothesis or unknown):**
- That the mean deltas (+5.183, −1.450) are real effects rather than replicate noise. n = 3, SD > |mean| in both lanes.
- That the E-SIGN survival split (2 treatment / 0 control in gemini) is caused by the instruction.
- Whether any of this generalises beyond `W1C-DENIAL`.
- Whether the effect survives a second judge. Reserved for Phase 3.

---

*Frozen. Written before any Sol output, `results-v1.md`, `analysis-v1.json`, or `manual-review-v1.md` was read.*
