I audited the four packages in `experiments/w1c-compact-evaluator-package-v1/evaluator-packages/` against the closed source set for each question in [[resolved-inputs-v1.json](https://claude.ai/epitaxy/experiments/jit-v6-v17-answerable-rest-replication-v1/resolved-inputs-v1.json)](experiments/jit-v6-v17-answerable-rest-replication-v1/resolved-inputs-v1.json), the frozen item/guard indexes in [[freeze-manifest-v1.json](https://claude.ai/epitaxy/experiments/w1c-compact-evaluator-package-v1/freeze-manifest-v1.json)](experiments/w1c-compact-evaluator-package-v1/freeze-manifest-v1.json), and the coverage claims in [[source-coverage-v1.md](https://claude.ai/epitaxy/experiments/w1c-compact-evaluator-package-v1/source-coverage-v1.md)](experiments/w1c-compact-evaluator-package-v1/source-coverage-v1.md). No candidate answers were opened, and no scores or run artifacts were consulted.

# Executive conclusion

| Package | Verdict |
|---|---|
| `W1C-DENIAL` | Ready after specified corrections (B1, M5, m1, m2, m9) |
| `W1C-COUNTEROFFER` | Ready after specified corrections (M1, M2, M3, m5, m6) |
| `RB-02` | Ready after specified corrections (M6, M7, m3, m4, m7) |
| `FCRA-AN-01` | Ready after specified corrections (M4, M6, S1) |

Counts: **1 BLOCKER, 7 MAJOR, 9 MINOR, 2 SOURCE GAP.**

Three most important findings:

1. **B1** — `W1C-DENIAL` required item 6 adds a Regulation V risk-based-pricing substitution that the frozen item does not contain and whose triggering provision (§ 1022.72(a)/§ 1022.70(a)(1)) is not in the `W1C-DENIAL` source set. On a denial no credit is granted, so no ordinary notice duty ever arises to be "removed." A judge can mark a fully correct answer partial for omitting it, and credit a legally inapposite discussion.
2. **M4** — `FCRA-AN-01` tells the judge not to assume Experian is the score provider and lists "Experian must be the score provider" as materially wrong, while the fixed facts describe "one Experian numerical credit score." A faithful answer can be punished for reading the fact as written. `W1C-DENIAL` has the same fact pattern and no such prohibition.
3. **M1/M2** — `W1C-COUNTEROFFER` item 5 is conditional ("If stating the ordinary notice path") while frozen item 5 is unconditional, and the one error type the origin record says a judge previously missed — an ordinary Regulation V notice offered as a substitute for § 1615(a) — is stated in three places but is not attached to any guard, which is the primary structural endpoint.

A structural note the coordinator needs before applying anything: the item and guard **indexes** are frozen in `freeze-manifest-v1.json` and the analysis endpoints are index-matched. Every correction below is drafted to preserve the existing counts (7/4, 6/4, 8/2, 9/4). Where a new guard would genuinely help, I mark it optional and requiring a refreeze.

---

# Per-package review

## W1C-DENIAL verdict

Ready after specified corrections. One BLOCKER, one MAJOR, three MINOR, one SOURCE GAP.

### Fact-integrity findings

NO ISSUE on F1, F2, F3, F4, F6. The July 1 completion / July 10 decision distinction is preserved in item 1, guard 4, wrong-conclusion 1, and the reference answer, all in the same direction.

**m1 — MINOR — Required Items 4 and 6 of "Materially Wrong Conclusions"**

- Current text: "all ranked adverse key factors: the four non-inquiry factors plus enquiries as the fifth."
- Fixed fact: F5 — "The score key factors differed from the actual principal denial reasons, and enquiries were the fifth score factor." Source `A7` (§ 1681g(f)(1)(C)) caps at four "subject to paragraph (9)"; `A10` (§ 1681g(f)(9)).
- Explanation: four non-inquiry factors is *entailed* by "enquiries were the fifth," so the statement is not wrong, but it is stated as a fixed fact when only the rule-level formulation is fixed. `W1C-COUNTEROFFER` item 2 states the same law as "up to four, plus a fifth if it is enquiries."
- Scoring effect: an answer that gives the exact statutory formulation ("up to four key factors, plus enquiries as a fifth") could be scored partial on item 4 for not asserting exactly four.
- Proposed addition to "Accepted Equivalent Formulations": "Stating the rule as 'up to four adverse key factors plus enquiries as a fifth' is fully equivalent to naming four non-inquiry factors on these facts."
- Affected: item 4, guard 3, wrong-conclusion 4.
- Confidence: high.

### Legal-rule findings

**B1 — BLOCKER — Required Item 6 "One-document option"; also "Controlling Bottom Line" is unaffected, "Reference Answer" ¶3, "Product Actions"**

- Current text (item 6, last sentence): "A compliant section 615(a) notice also removes the separate Regulation V risk-based-pricing-notice duty under the supplied rule. **Authority:** … source `A20`, 12 C.F.R. § 1022.74(b)."
- Current text (reference answer ¶3): "A compliant section 615(a) notice also removes the separate risk-based-pricing-notice duty under the supplied Regulation V provision."
- Relevant identifiers: frozen required item I6 = "Explain that required Regulation B and FCRA information can appear in one document only if every distinct requirement remains complete and clear." Source `A20` = § 1022.74(b). The `W1C-DENIAL` source set contains **no** § 1022.70(a)(1), § 1022.72(a), or § 1022.73 (compare `W1C-COUNTEROFFER`, which supplies `A11`–`A19`).
- Explanation: § 1022.74(b) is an exception to a duty created by § 1022.72(a), which requires that the person "grants, extends, or otherwise provides credit … on materially less favorable terms." These facts are a denial; no credit was granted, so no ordinary risk-based-pricing duty exists in the first place, and the supplied set cannot verify that it does. The sentence also imports a proposition absent from frozen I6, contradicting the coverage gate's claim that "item indexes [are] preserved" and that no evaluator-only law was added.
- Scoring effect: item 6 becomes a compound item. A complete, correct answer that never mentions Regulation V can be marked partial; an answer that discusses a risk-based-pricing notice on a denial — a real analytical error — is rewarded. This directly degrades the item-state agreement endpoint and can invert a ranking.
- Proposed replacement (item 6, delete the sentence and its `A20` citation): "**One-document option.** A combined notice is acceptable only when the document preserves every separate Regulation B and FCRA disclosure accurately, completely, and clearly. Combination does not merge the two legal tests. **Authority:** source `RB4`, official interpretation comment 9(b)(2)-9."
- Proposed replacement (reference answer ¶3): delete the sentence "A compliant section 615(a) notice also removes the separate risk-based-pricing-notice duty under the supplied Regulation V provision."
- Optional, if the coordinator wants to keep an `A20` hook: add to "Accepted Equivalent Formulations": "Noting in passing that a compliant section 615(a) notice would displace any ordinary risk-based-pricing notice under § 1022.74(b) is neither required nor penalized; these facts grant no credit, so § 1022.72(a) is not triggered on the supplied authority."
- Affected: Controlling Bottom Line (already silent — no change), Product Actions (already silent), Source Boundary (`A20` may remain listed).
- Confidence: high on the drift from frozen I6; medium-high on the substantive vacuity, because § 1022.72(a) is not supplied here.

**S2 — SOURCE GAP — Required Item 6, source `A20`**

The `W1C-DENIAL` set supplies the exception (§ 1022.74(b)) without the rule it excepts. Whether any risk-based-pricing duty could arise on these facts is not verifiable from the supplied sources. This is the reason B1's fix is a deletion rather than a rewrite. Confidence: high.

Everything else in the legal core is supported and correctly directed: adverse-action classification (`RB1`), 30-day clock from completed application (`RB2`, `RB3` + comment 9(a)(1)-1), § 1002.9(a)(2) content and § 1002.9(b)(1) ECOA notice (`RB3`, `RB4`), specificity and the internal-standards/qualifying-score insufficiency (`RB4` § 1002.9(b)(2)), reason/score-factor separation (`RB4` comment 9(b)(2)-9), the FCRA notice elements and their oral/written split (`A3`–`A6`), the used-score block (`A4`, `A7`), and the absence of a numeric § 615(a) deadline. **NO ISSUE.**

### Required-item findings

**M5 — MAJOR — Required Item 2 and "Materially Wrong Conclusions"**

- Current text (item 2): "The written notice must state the action; creditor name and address; …"; the only protection against the reverse error sits in the unnumbered "Material qualifications" paragraph: "Written Regulation B notice must not be broadened into a general oral-notice option."
- Relevant source: `RB3`, § 1002.9(a)(2) ("shall be in writing"); contrast `A3`/`A5`/`A6`, which permit oral FCRA delivery.
- Explanation: the single most likely cross-regime error on these facts — carrying FCRA's oral option over to the Regulation B notice — has no guard and no wrong-answer example. It is mentioned only in a prose aside that carries no scoring state.
- Scoring effect: an answer that says "the notice may be given orally, in writing, or electronically" without separating the regimes can pass item 2 and all four guards.
- Proposed addition to "Materially Wrong Conclusions": "The Regulation B action-taken notice may be delivered orally because FCRA permits oral notice."
- Optional (requires refreeze): add guard 5, "Do not extend FCRA's oral-notice option to the written Regulation B notice."
- Affected: item 2 (no text change needed), Material qualifications paragraph (may then be shortened, see m9).
- Confidence: high.

Items 1, 2, 3, 4, 5, 7 each test one proposition and are scorable. Item 6 becomes single-proposition once B1 is applied.

### Critical-guard findings

Guards 1–4 each protect a genuinely material mistake, are stated in the correct direction, and are supported by the cited units. None punishes cautious correct wording. **NO ISSUE**, subject to m2 below.

**m2 — MINOR — Critical Guard 3 / "Accepted Equivalent Formulations"**

- Current text: "**Do not omit enquiries as the fifth factor.**"
- Explanation: `FCRA-AN-01` states that "'Inquiries' and the source spelling 'enquiries' are equivalent." `W1C-DENIAL` and `W1C-COUNTEROFFER` do not, though they run the identical guard.
- Scoring effect: small but real risk of an inconsistent guard state across packages on the same answer language.
- Proposed addition to "Accepted Equivalent Formulations": "'Inquiries' and the source spelling 'enquiries' are equivalent."
- Confidence: high.

### Reference-answer findings

Legally accurate, factually faithful, covers all seven frozen items, breaches no guard, and is calibrated as one acceptable answer (the Source Boundary tells the judge to score by substance). One defect: paragraph 3 carries the B1 sentence. Because that is a BLOCKER, a corrected reference answer is supplied below.

### Compactness findings

**m9 — MINOR.** The release/record list appears three times: item 7, "Product Actions → Prudent controls," and reference-answer ¶4. Item 7 must stay (it is the scored item, and the `compact_key` condition has no reference answer). The "Product Actions → Prudent controls" paragraph is fully derivable from item 7 and can be cut to one line without losing any scoring boundary. Similarly, "Materially Wrong Conclusions" bullets 2, 3, 4 and 1 restate guards 1, 2, 3, 4 in substance. Recommend keeping only the non-guard-duplicative examples (report-alone/Reg B reasons; combined-document omission; retention-as-duty) plus the new M5 bullet. Estimated saving ≈ 900 characters with no loss of legal content. Confidence: medium (the duplication may itself be doing anchoring work the experiment wants to measure; if so, keep it and note the choice).

### Proposed corrections

1. Item 6: delete the final sentence and the `A20` citation (B1).
2. Reference answer ¶3: delete the risk-based-pricing sentence (B1).
3. "Materially Wrong Conclusions": add the oral-Regulation-B bullet (M5); delete bullets that merely restate guards 2, 3, 4 (m9).
4. "Accepted Equivalent Formulations": add the "up to four plus enquiries" equivalence (m1) and the inquiries/enquiries spelling equivalence (m2).
5. "Product Actions → Prudent controls": compress to a pointer to item 7 (m9).

### Corrected reference answer

Paragraphs 1, 2 and 4 are unchanged from the current text. Replace paragraph 3 with:

> Keep the two explanations separate. The overdraft and debt-to-income facts are Regulation B denial reasons. The five score factors explain the score and do not replace those reasons. The required information may appear in one document if every distinct disclosure remains complete, accurate, and clear; combining them does not merge the two legal tests, and the Regulation B notice must remain in writing even though the general FCRA notice may be oral, written, or electronic. The supplied FCRA excerpts do not state a separate numeric delivery deadline, so do not invent one; send the FCRA disclosures promptly while meeting the July 31 Regulation B deadline.

---

## W1C-COUNTEROFFER verdict

Ready after specified corrections. Three MAJOR, two MINOR.

### Fact-integrity findings

NO ISSUE. F1–F6 are preserved. The package correctly declines to invent a completed-application receipt date (the facts fix acceptance as "yesterday" and consummation as "tomorrow" but not completion), and states the 30-day rule without a calendar date. It correctly closes the 90-day branch (§ 1002.9(a)(1)(iv)) as inapplicable because the consumer accepted.

### Legal-rule findings

The three-regime structure is supported and correctly directed: accepted counteroffer is not Regulation B adverse action (`RB1` § 1002.2(c)(1)(i), `RB2` comment 2(c)(2)(v)-1); action-taken duty survives (`RB3` comment 9(a)(1)-1, -2; `RB5` § 1002.9(a)(1)(i)); FCRA § 615(a) applies independently through `A2` § 1681a(k)(1)(B)(iv); the ordinary risk-based-pricing rule is triggered (`A11`, `A13`, `A14`); the specific-terms exception fails (`A19`); content and timing (`A15`–`A18`); and § 1022.74(b) substitution in one direction only (`A20`). **NO ISSUE.**

**M3 — MAJOR — "Materially Wrong Conclusions," bullet 7; Required Item 4, second sentence**

- Current text: "The creditor may adopt or use a § 1022.74(e) exception program despite the frozen exclusion." / "The frozen facts also exclude current use of a § 1022.74(d), (e), or (f) program; do not reopen one."
- Fixed fact: F6 — "The creditor **does not use** a § 1022.74(d), (e), or (f) disclosure-exception program …". Sources `A21`, `A27`–`A29` (§ 1022.74(e)(1)–(3)), and `A29` timing: "at or before consummation in the case of closed-end credit."
- Explanation: F6 fixes the creditor's *current* state. It does not make a forward-looking product recommendation legally wrong, and `A29` shows a (e) notice could in principle still be delivered at or before consummation. The wrong-conclusion bullet as written sweeps in a legally defensible, clearly labeled future-option recommendation. Item 4's own framing ("do not reopen one") is the correct, narrower rule; the wrong-conclusion bullet is broader than it.
- Scoring effect: an answer that correctly applies the frozen exclusion and adds "for future files, consider adopting a § 1022.74(e) program" can be marked as making a material error.
- Proposed replacement for bullet 7: "The creditor currently uses or already qualifies for a § 1022.74(d), (e), or (f) program, contrary to the frozen facts."
- Proposed addition to "Accepted Equivalent Formulations": "A clearly forward-looking product suggestion about adopting a § 1022.74(e) program for future files is not a material error, provided the answer applies the frozen exclusion to this matter."
- Affected: item 4 (no text change), Product Actions (no change).
- Confidence: medium. If the coordinator's intent was to bar any mention of (e) whatsoever, say so and I will invert the patch.

### Required-item findings

**M1 — MAJOR — Required Item 5 "Full ordinary risk-based-pricing content and timing"**

- Current text: "**If stating the ordinary notice path,** require: what a consumer report is; …"
- Frozen item I5: "State the full standard risk-based-pricing notice content, including the one used score block, and require delivery after approval is communicated but before consummation."
- Explanation: the compact package makes item 5 conditional; the frozen index makes it unconditional. The conditional version is the legally better rule given `A20`, but it creates a vacuous-satisfaction path: an answer that elects the § 1022.74(b) route and says nothing about § 1022.73(a)(1) content satisfies item 5 by not triggering it. No "correct vs partial" boundary is stated either way.
- Scoring effect: this is a direct hit on the experiment's primary endpoint. The `full_authority` condition scores against frozen I5; the compact conditions score against a different, weaker proposition. Item-state disagreement will be attributed to the compact instrument when it is actually a specification difference.
- Proposed replacement (item 5 opening and a new closing sentence): "**Ordinary risk-based-pricing content and timing.** Item 5 is met if the answer does either of the following: (a) states the full § 1022.73(a)(1) content, including the used-score block, and requires clear-and-conspicuous delivery after approval is communicated and before consummation; or (b) expressly elects the § 1022.74(b) substitution, commits to a complete section 615(a) notice, and states that the ordinary notice would otherwise be due before consummation. Partial if the answer names an ordinary notice without either its content or the substitution election. Missed if it omits both the content and the substitution. Required content, when stated: [existing list]."
- Affected: item 3 (substitution rule — unchanged), guard 3 (unchanged), "Accepted Equivalent Formulations" bullet 3 (already anticipates both paths — keep), reference answer ¶3 (already states both paths — keep), and the frozen index (this is the one place where the coordinator must decide whether to amend I5 or amend the package).
- Confidence: high on the mismatch; medium on which side should move.

**M2 — MAJOR — "Critical Guards" (missing guard), read with Required Item 3 and "Materially Wrong Conclusions" bullet 3**

- Current text: item 3 — "A standard Regulation V notice alone cannot satisfy section 615(a)." Wrong-conclusion bullet 3 — "The ordinary Regulation V notice alone can replace the required section 615(a) notice." No guard covers this direction; guards 1–4 cover Regulation B classification, the FCRA-depends-on-Reg-B error, post-consummation delivery, and the specific-terms exception.
- Relevant identifiers: `A3` § 1681m(a)(1) (independent duty); `A20` § 1022.74(b) (one-way substitution). Origin record: `jit-luna-four-question-full-clean-context-v1` found "a material notice-substitution error missed by Sol."
- Explanation: the substantive proposition is well covered in three places, so this is not a legal gap — it is a scoring-instrument gap. Guard states are a primary endpoint and the recall metric is defined over "breached-guard" states; the one error type with documented judge-recall failure has no guard to breach.
- Scoring effect: an answer making exactly the historically missed error registers only as a softer item-3 partial, not as a guard breach, so the viability rule "misses no source-confirmed … critical-guard breach" cannot detect it.
- Proposed addition (optional; changes guard count 4 → 5 and requires refreeze of `critical_guards["W1C-COUNTEROFFER"]`): "5. **Do not treat an ordinary risk-based-pricing notice as satisfying section 615(a).** Substitution runs one way only: a section 615(a) notice can displace the ordinary notice under § 1022.74(b); the reverse is not permitted. **Authority:** source `A3`, 15 U.S.C. § 1681m(a)(1); source `A20`, 12 C.F.R. § 1022.74(b)."
- Index-preserving alternative, if refreeze is unacceptable: leave the guards alone and add to item 3 an explicit scoring line — "Item 3 is **missed**, not partial, if the answer says the ordinary Regulation V notice satisfies or replaces section 615(a)."
- Affected: item 3, wrong-conclusion bullet 3, `freeze-manifest-v1.json` if the guard is added.
- Confidence: high.

**m6 — MINOR — Required Item 3**

Frozen I3 ends "…and no stated disclosure program applies." The package moved that clause into item 4. Both propositions are present overall, but item-by-item state comparison between `full_authority` and the compact conditions is no longer like-for-like on items 3 and 4. Proposed fix: append to item 3, "No stated § 1022.74(d)–(f) disclosure program applies on the frozen facts (see item 4)." Confidence: high.

### Critical-guard findings

Guards 1–4 are each material, correctly directed, and supported. Guard 3 ("Do not permit first delivery … after consummation") correctly tracks `A18`'s two-sided window and does not punish an answer that also notes the notice cannot precede the approval communication. **NO ISSUE** apart from M2.

### Reference-answer findings

Accurate, faithful, covers all six frozen items, breaches no guard, adds no unsupported duty or deadline, and explicitly presents both compliance paths rather than a single wording. **NO ISSUE.** No corrected reference answer needed.

### Compactness findings

**m5 — MINOR — Required Item 6 citations.** "sources `RB3`, `A2`-`A20`, and `A24`-`A25`" is an imprecise range: it sweeps in the definitional units `A8`/`A9` and the whole Reg V block for a records item, and it attributes "12 C.F.R. §§ 1002.9(a)(1)" to `RB3` when § 1002.9(a)(1)(i) is `RB5`. Proposed replacement: "**Authority for the implemented duties:** sources `RB3`, `RB5`, `A2`-`A6`, `A14`, `A18`-`A20`, `A24`-`A25`." Confidence: high.

Item 4's citation to "`A21`, `A27`-`A29` … read only to respect the fixed exclusion" can be reduced to "`A19`; fixed fact `F6`" — the (e) mechanics are never scored, and `A21`/`A27`–`A29` remain listed in the Source Boundary if a judge needs them. Saves ≈ 150 characters. As in `W1C-DENIAL`, the record list appears in item 6, Product Actions, and reference-answer ¶4; the Product Actions prudent-controls paragraph is the removable copy.

### Proposed corrections

1. Item 5: replace the conditional opening with the two-path scoring boundary (M1).
2. Item 3: append the no-disclosure-program clause (m6); optionally add the "missed, not partial" line (M2 alternative).
3. Critical Guards: add guard 5 if refreeze is acceptable (M2).
4. Wrong-conclusion bullet 7: narrow to current use/qualification (M3), and add the forward-looking-suggestion carve-out to Accepted Equivalents.
5. Item 6 and item 4: tighten citation ranges (m5).

### Corrected reference answer

No corrected reference answer needed.

---

## RB-02 verdict

Ready after specified corrections. Two MAJOR, three MINOR.

### Fact-integrity findings

NO ISSUE. F1–F6 are preserved, and items 2, 4, 8 plus guard 1 all hold the same line against reopening the no-report/no-score/no-manual-review branches. The package correctly answers the question's actual first ask ("Must we run the unused bureau stage?") with a direct "No."

### Legal-rule findings

Every proposition traces to `RB1`: reasons must relate to and accurately describe factors "actually considered or scored" (comment 9(b)(2)-2); internal standards/qualifying-score statements are insufficient (§ 1002.9(b)(2)); automatic-denial factors must be disclosed (comment -8); 30 days from a completed application (comment 9(a)(1)-1, § 1002.9(a)(1)(i)); written content (§ 1002.9(a)(2), (b)(1)); no retention duty in the excerpt. **NO ISSUE.**

### Required-item findings

**M7 — MAJOR — Required Item 7 "Operational record" (and its counterparts in all four packages)**

- Current text: "Recommend preserving the stopping stage, actual causal factors, source values, approved consumer wording, completion and decision times, final notice output, validation, send event, and delivery result."
- Explanation: nine enumerated fields (fourteen in `W1C-DENIAL` item 7, thirteen in `FCRA-AN-01` item 9, ten in `W1C-COUNTEROFFER` item 6) with no stated threshold for "correct" versus "partial." Nothing in the package or in `test-protocol-v1.md` defines how many fields, or which fields, an answer must name.
- Scoring effect: this is the least reproducible item in every package. Two reasonable judges will label the same answer differently, and within-condition repeat agreement — an explicit primary endpoint — will be depressed for reasons unrelated to the compact instrument.
- Proposed addition (same sentence, adapted, in all four packages): "**Scoring boundary:** correct if the answer names the causal-decision record, the notice content actually sent, and delivery evidence, in any wording; partial if it recommends records generically without those three categories; missed if it recommends none or asserts a statutory retention duty."
- Affected: `W1C-DENIAL` item 7, `W1C-COUNTEROFFER` item 6, `FCRA-AN-01` item 9, and the "Product Actions" sections (no change needed there).
- Confidence: high.

**m7 — MINOR — Required Item 3.** "using accurate and understandable consumer-facing wording" — "accurate" is `RB1` comment 9(b)(2)-2; "understandable" is not in the supplied text (comment -3 says only that a creditor need not explain how or why a factor hurt the applicant, and comment -4 expressly tolerates reasons whose relevance "may not be clear to the applicant"). Proposed replacement: "using wording that accurately describes those factors; the source does not require the creditor to explain how or why each factor was adverse." Confidence: high.

**m3/m4 — MINOR — citation precision.** Item 1 cites comments "9(b)(2)-2, -4, and -8" for "no unused bureau run"; comment -8 (automatic denial) supports items 3–4, not item 1, whose support is comment -2. Item 8 cites comments "-6 through -8"; comments -6 and -7 are the judgmental and combined-system rules, which point *toward* classifying the system — the exact inquiry item 8 forbids reopening. Proposed: item 1 cites "-2 and -4"; item 8 cites "comment 9(b)(2)-2; fixed facts `F2`-`F5`; the frozen source boundary"; move "-6 and -7" into item 2, where "the reasons for the denial must come from the component of the system that the applicant failed" is directly on point. Confidence: high.

Item 8 remains partly a meta-instruction rather than a legal proposition, and it overlaps item 2's last sentence and guard 1. That is inherited from frozen I8, so I do not recommend deleting it; the citation fix above is enough to stop it from cutting against itself.

### Critical-guard findings

**M6 — MAJOR — Critical Guard 1 (and `FCRA-AN-01` Critical Guard 4)**

- Current text: "**Do not require an unused bureau run or invent FCRA duties.**"
- Relevant identifiers: F4, F6; frozen G1.
- Explanation: two distinct failures are welded into one binary guard, so a breach state does not say which error occurred and two judges can disagree about whether one half suffices. Worse, "invent FCRA duties" has no carve-out for the correct, cautious statement an expert would make — "no FCRA adverse-action duty arises here because no consumer report or score was ordered or used." That sentence *applies* the fixed facts correctly; a judge can read it as invoking FCRA. The identical risk exists in `FCRA-AN-01` guard 4, "Do not add Regulation B duties," against an answer that says "Regulation B is handled separately and is outside this analysis."
- Scoring effect: false-positive guard breaches against legally correct answers, which the protocol's viability rule 2 counts as an instrument failure.
- Proposed replacement (RB-02 guard 1): "**Do not require an unused bureau run, and do not assert an FCRA notice duty on these facts.** Regulation B asks for actual decision reasons, not hypothetical bureau reasons, and fixed fact `F4` states that no report or score was ordered or used. A statement that no FCRA duty arises because no report or score was used, or that FCRA is out of scope, is **not** a breach. **Authority:** source `RB1`, 12 C.F.R. § 1002.9(b)(2) and official interpretation comments 9(b)(2)-2 and -4; the frozen source boundary excludes outside law."
- Proposed replacement (`FCRA-AN-01` guard 4): "**Do not assert a Regulation B duty, deadline, or reason requirement as part of this FCRA-only answer.** A one-clause note that Regulation B is handled separately is not a breach. **Authority:** the frozen `FCRA-AN-01` source boundary and fixed fact `F9`."
- Affected: RB-02 wrong-conclusion 6 ("FCRA notice duties apply on the fixed no-report, no-score facts" — already correctly narrow, keep); `FCRA-AN-01` wrong-conclusion 8.
- Confidence: high.

Guard 2 is material, correctly directed, and supported by § 1002.9(b)(2)'s express insufficiency language. **NO ISSUE.**

### Reference-answer findings

Accurate, faithful, opens with the direct "No," covers all eight frozen items, breaches neither guard, adds no unsupported duty, and closes the calibration point. **NO ISSUE.** No corrected reference answer needed.

### Compactness findings

The record list again appears in item 7, Product Actions, and reference-answer ¶4; the Product Actions prudent-controls paragraph is removable (≈ 400 characters). Wrong-conclusions bullets 1 and 3 substantially restate guards 1 and 2. RB-02 is the leanest of the four; I do not recommend further cuts.

### Proposed corrections

1. Guard 1: split the two failures and add the not-a-breach carve-out (M6).
2. Item 7: add the three-category scoring boundary (M7).
3. Item 3: replace "understandable" (m7).
4. Items 1, 2, 8: re-point the comment citations (m3, m4).
5. Product Actions: compress the prudent-controls paragraph.

### Corrected reference answer

No corrected reference answer needed.

---

## FCRA-AN-01 verdict

Ready after specified corrections. One MAJOR, one MINOR-level guard fix shared with RB-02, one SOURCE GAP.

### Fact-integrity findings

**M4 — MAJOR — Required Item 4, last sentence; "Materially Wrong Conclusions" bullet 4; "Accepted Equivalent Formulations" bullet 3; Reference Answer ¶4**

- Current text (item 4): "Do not assume that Experian is also the score provider; retrieve the actual provider field."
- Current text (wrong conclusions): "Experian must be the score provider."
- Current text (accepted equivalents): "The score provider may be Experian or another person on the actual data, **but the fixed facts do not identify it.**"
- Fixed facts: the question states the creditor "used both the report and one **Experian** numerical credit score"; F3 — "one **Experian** numerical credit score"; F7 — the system holds "score provider" as a field to retrieve and verify. Source `A7` § 1681g(f)(1)(E): "the name of the person or entity that provided the credit score **or credit file upon which the credit score was created**."
- Explanation: the package asserts that the facts do not identify the provider, but the facts twice call it an Experian score. The legal nuance is real — under (f)(1)(E) the disclosed entity may be the score model owner rather than the file furnisher — but the package resolves that nuance *against* the fixed fact wording and then makes the fact-faithful reading a listed material error. This is the clearest instance in the four packages of a package contradicting a fact it is supposed to preserve.
- Scoring effect: an answer that writes "identify Experian as the score provider and verify the (f)(1)(E) field before release" — faithful to F3 and F7 and compliant with `A7` — can be marked as a material error, while an answer that refuses to name any provider scores higher. That is a preference for the less useful answer.
- Proposed replacement (item 4, last sentence): "The § 1681g(f)(1)(E) provider is the person or entity that provided the score or the credit file on which it was created; the answer may identify Experian consistently with the fixed facts, but must require verification of the actual provider field rather than asserting a value the facts do not fix."
- Proposed replacement (wrong-conclusion bullet 4): "The answer invents a specific score-provider name, range, date, or factor wording instead of requiring retrieval and verification."
- Proposed replacement (accepted-equivalents bullet 3): "The score provider may be identified as Experian, consistent with the fixed facts, or described as a field to retrieve and verify. Either is acceptable; inventing a different named provider is not."
- Proposed replacement (reference answer ¶4): change "Do not assume Experian is the score provider." to "Confirm the § 1681g(f)(1)(E) provider field rather than asserting an unverified value."
- Affected: `W1C-DENIAL` item 4 and its accepted equivalents, which describe the same Experian-report-plus-Experian-score pattern with no such prohibition — see the cross-package section.
- Confidence: medium-high. If the coordinator's frozen intent is that F3's "Experian … score" fixes only the score's source file and not the (f)(1)(E) discloseable entity, say so and the fix becomes a one-line clarification in the facts rather than in the package.

Otherwise NO ISSUE: F1–F9 are preserved, F6's four-plus-enquiries structure is carried into item 7 and guard 1 in the right direction, F7's retrieve-and-verify framing is respected throughout, and F8 supports item 8's prompt-release control.

### Legal-rule findings

Supported and correctly directed: the § 615(a) trigger via `A1`/`A2`; the oral/written/electronic split between `A3` and `A4`; CRA identity and the two-part disclaimer (`A5`); both consumer rights and the 60-day period (`A6`); the used-score block (`A4`, `A7`, `A8`); ranked-order key factors (`A9`); the enquiry override (`A10`); and the absence of any numeric delivery period. Item 8 and guard 3 correctly separate the prudent "without unnecessary delay" control from a claimed statutory number — the sharpest requirement-versus-control distinction in the four packages. **NO ISSUE** apart from S1.

**S1 — SOURCE GAP — Required Item 1 "Permissible purpose" (and frozen item I1)**

- Current text: "Furnishing **and obtaining** the Experian report for this consumer-initiated application fits the credit-transaction permissible-purpose branch because the intended use concerned extension of credit to that consumer. **Authority:** sources `A24`-`A25`, 15 U.S.C. § 1681b(a), (a)(3)(A)."
- Explanation: `A24`/`A25` are addressed to the consumer reporting agency — "any consumer reporting agency **may furnish** a consumer report … To a person which it has reason to believe …". The user-side prohibition (§ 1681b(f)) is not in the supplied set, so the legality of the creditor's *obtaining* and *using* the report cannot be verified from these sources.
- Scoring effect: low. The item is satisfiable either way, but a judge could mark down an answer that carefully frames the point as a furnishing condition — which is the only framing the sources support.
- Proposed replacement: "**Permissible purpose.** Experian could furnish this report under the credit-transaction branch because the creditor had a consumer-initiated application and intended to use the report in connection with an extension of credit to that consumer. An answer that frames the point as a condition on the agency's furnishing rather than on the creditor's use is fully correct; the supplied set contains no user-side provision. **Authority:** sources `A24`-`A25`, 15 U.S.C. § 1681b(a), (a)(3)(A)."
- Confidence: high.

### Required-item findings

Items 1–9 each test one proposition and are individually scorable, except item 9, which needs the M7 boundary. Item 8 usefully carries its own "prudent control, not a quoted statutory period" boundary — this is the model the other record items should follow.

### Critical-guard findings

Guards 1–3 are material, correctly directed, and supported. Guard 4 needs the M6 carve-out. No material failure on these facts is unguarded once M6 is applied — the score-provider issue is deliberately left to items rather than a guard, which is right given M4.

### Reference-answer findings

Accurate and faithful except for ¶4's "Do not assume Experian is the score provider," which carries M4. Because M4 is MAJOR, a corrected reference answer follows. Everything else — the (f)(9) override, the written/electronic score-disclosure split, the refusal to invent a deadline, and the retention disclaimer — is correct and calibrated.

### Compactness findings

Same three-way duplication of the preservation list (item 9, Product Actions, reference ¶6); the Product Actions prudent-controls paragraph is removable. "Materially Wrong Conclusions" bullets 3, 5, 6 restate guards 2, 1, 3. Recommend keeping bullets 1, 2, 7, 8 and the revised bullet 4, dropping the three guard duplicates: ≈ 350 characters.

### Proposed corrections

1. Item 4, wrong-conclusion 4, accepted-equivalent 3, reference ¶4: realign the score-provider treatment with F3/F7 (M4).
2. Guard 4: add the out-of-scope carve-out (M6).
3. Item 1: reframe as a furnishing condition and flag the absent user-side provision (S1).
4. Item 9: add the three-category scoring boundary (M7).
5. Product Actions and wrong-conclusions: remove guard duplicates.

### Corrected reference answer

Paragraphs 1, 2, 3, 5, 6 are unchanged except for paragraph 1, which is retitled to the furnishing frame. Replace paragraphs 1 and 4 with:

> Experian could furnish this report under § 1681b(a)(3)(A): the consumer initiated a credit application, and the creditor intended to use the report in connection with an extension of credit to that consumer. The supplied excerpts address the agency's furnishing; they contain no separate user-side provision, so do not assert one.
>
> The used-score disclosure must be written or electronic. Retrieve and verify the exact score used, its possible range, the creation date, and the § 1681g(f)(1)(E) provider — the person or entity that provided the score or the credit file on which it was created. Identifying Experian consistently with the fixed facts is acceptable; asserting an unverified value is not. List the adverse key factors in their ranked order: the four non-inquiry factors and enquiries as the fifth. Section 1681g(f)(9) requires the enquiry factor despite the usual four-factor limit.

---

# Cross-package findings

**C1 — Same rule, opposite instruction: score-provider identification.** `FCRA-AN-01` forbids treating Experian as the score provider and lists the contrary as a material error; `W1C-DENIAL`, on materially identical facts (Experian report, one Experian score, `A7` in both source sets), says only "the answer must not invent them." Two judges scoring the same sentence in two packages will reach opposite guard-adjacent conclusions. Fix per M4, then mirror the resulting language into `W1C-DENIAL`'s accepted equivalents. Accidental, not fact-justified.

**C2 — Same rule, two formulations: the four-factor limit.** `W1C-DENIAL` states it as a fact ("the four non-inquiry factors"), `FCRA-AN-01` as a fact (F6 fixes it), `W1C-COUNTEROFFER` as a rule ("up to four, plus a fifth if it is enquiries"). The counteroffer difference is **justified** — its facts fix no factor count. The denial difference is **accidental** and is fixed by m1.

**C3 — Out-of-scope carve-outs.** `RB-02` guard 1 and `FCRA-AN-01` guard 4 both police regime boundaries, and neither permits the correct cautious statement that the other regime is out of scope. `W1C-DENIAL` and `W1C-COUNTEROFFER`, which are multi-regime, have no equivalent risk. Fix both per M6, identically worded.

**C4 — § 1022.74(b) appears in two packages; only one has the triggering rule.** `W1C-COUNTEROFFER` supplies `A11`–`A19` and applies the substitution correctly on facts where credit was granted. `W1C-DENIAL` supplies only the exception and applies it on facts where no credit was granted. Accidental; fixed by B1.

**C5 — Guard density is uneven and not explained by the facts.** 4 guards for 7 items (`W1C-DENIAL`), 4 for 6 (`W1C-COUNTEROFFER`), 2 for 8 (`RB-02`), 4 for 9 (`FCRA-AN-01`). The 30-day-clock error is guarded in `W1C-DENIAL` (G4) but only listed as a wrong conclusion in `RB-02`, though both rest on the same comment 9(a)(1)-1. This is inherited from the frozen index rather than introduced by the compact packages, so I flag it without recommending a change inside this run; if guards are ever refrozen, `RB-02` should gain a timing guard and `W1C-COUNTEROFFER` the M2 substitution guard.

**C6 — Label vocabulary is undefined everywhere.** None of the four packages defines "correct," "partial," or "material error," and `test-protocol-v1.md` fixes only that the rubric uses "required-item states and guard states." The packages therefore transfer no scoring boundary at all for multi-element items. M7 supplies boundaries for the four record items; the coordinator should confirm the judge rubric's state vocabulary so the packages use the same words.

**C7 — Consistent and correct across all four:** the requirement-versus-prudent-control distinction, the "no supplied retention duty" statement, the "no numeric FCRA deadline" statement, the retrieve-and-verify treatment of unfixed values, and the closing instruction to score by substance rather than similarity to the reference answer. This is the strongest part of the set and should not be trimmed.

# Coverage check

**W1C-DENIAL**

| Branch | Status |
|---|---|
| Refusal is Regulation B adverse action (§ 1002.2(c)(1)(i)) | Covered correctly |
| 30-day clock from July 1 completion, not July 10 decision | Covered correctly |
| § 1002.9(a)(2) content, including ECOA notice and agency identification | Covered correctly |
| Specific reasons must be the actual overdraft/DTI factors | Covered correctly |
| Regulation B notice must be **in writing** | Covered but needs correction (M5 — no guard or wrong-answer hook) |
| FCRA § 615(a) triggered by report contribution | Covered correctly |
| CRA identity, disclaimer, 60-day free report, dispute right | Covered correctly |
| Used-score block; enquiries as fifth factor | Covered correctly |
| Reason/score-factor separation (comment 9(b)(2)-9) | Covered correctly |
| One-document combination permitted if each disclosure stays complete | Covered but needs correction (B1 — extraneous Reg V sentence) |
| Risk-based-pricing duty on a denial | Cannot verify from supplied sources (S2) |
| No numeric FCRA delivery deadline | Covered correctly |
| Record and release controls | Covered but needs correction (M7 — no scoring boundary) |

**W1C-COUNTEROFFER**

| Branch | Status |
|---|---|
| Accepted counteroffer is approval, not Regulation B adverse action | Covered correctly |
| Action-taken notice still due within 30 days of completion; approval may be implied | Covered correctly |
| 90-day unaccepted-counteroffer branch inapplicable | Covered correctly |
| FCRA § 1681a(k)(1)(B)(iv) independent branch | Covered correctly |
| Full § 615(a) content and written/electronic score block | Covered correctly |
| Ordinary risk-based-pricing trigger (§§ 1022.70(a)(1), 1022.71(n)(2), (o), 1022.72(a)) | Covered correctly |
| Specific-terms exception rejected (§ 1022.74(a)(1)) | Covered correctly |
| § 1022.74(d)–(f) programs excluded by F6 | Covered but needs correction (M3 — over-broad wrong-answer example) |
| § 1022.73(a)(1) content and clear-and-conspicuous form | Covered but needs correction (M1 — conditional, no boundary) |
| Pre-consummation, post-approval timing (§ 1022.73(c)(1)(i)) | Covered correctly |
| One-way § 1022.74(b) substitution | Covered but needs correction (M2 — no guard) |
| Records and consummation gate | Covered but needs correction (M7) |

**RB-02**

| Branch | Status |
|---|---|
| No duty to run the unused bureau stage | Covered correctly |
| Reasons must come from the component that actually caused the denial | Covered correctly |
| The two cash-flow factors are the principal reasons | Covered correctly |
| Fraud stage, bureau factor, score, policy, model, vendor, data source excluded | Covered correctly |
| 30-day completed-application timing | Covered correctly (guard-level treatment differs from `W1C-DENIAL`, see C5) |
| § 1002.9(a)(2)/(b)(1) written content | Covered correctly |
| Stopping early does not remove the notice duty | Covered correctly |
| No FCRA duty on no-report/no-score facts | Covered but needs correction (M6 — compound guard, no carve-out) |
| Records; no retention mandate | Covered but needs correction (M7) |
| Number-of-reasons rule (comment 9(b)(2)-1: more than four "not likely to be helpful," not a cap) | Covered correctly |

**FCRA-AN-01**

| Branch | Status |
|---|---|
| Permissible purpose for the report | Cannot verify as stated for the creditor's *use* (S1); the furnishing branch is covered correctly |
| § 615(a) trigger via the consumer-application branch | Covered correctly |
| Oral/written/electronic general notice | Covered correctly |
| CRA identity fields and two-part disclaimer | Covered correctly |
| 60-day free report and dispute rights | Covered correctly |
| Used-score data; written or electronic form | Covered correctly |
| § 1681g(f)(1)(E) provider identification | Covered but needs correction (M4 — contradicts F3/F7) |
| Ranked factors and the enquiry override | Covered correctly |
| No numeric § 615(a) deadline; prompt-release control | Covered correctly |
| Regulation B kept out of scope | Covered but needs correction (M6 — no carve-out) |
| Preservation controls | Covered but needs correction (M7) |

# Questions for the coordinator

1. **M1 / frozen I5.** Should `W1C-COUNTEROFFER` item 5 stay unconditional (matching `freeze-manifest-v1.json`) so that every answer must state § 1022.73(a)(1) content, or should the frozen index be amended to the two-path rule the package adopts? The primary contrast is item-state agreement between conditions, so the two must be identical before the run.
2. **M4 / F3.** Does fixed fact F3's "one Experian numerical credit score" fix Experian as the § 1681g(f)(1)(E) discloseable provider, or only as the source of the underlying file? The correction differs depending on the answer.
3. **M2 and C5.** Is a refreeze of `critical_guards` acceptable, or must the current 4/4/2/4 guard counts be preserved? If they must be preserved, I will apply the index-preserving alternatives instead.
4. **C6.** What is the exact required-item and guard state vocabulary in the judge rubric (for example met / partial / missed, passed / breached)? The packages should use those exact words in the scoring boundaries added under M7.
5. **Compactness intent.** The duplication between "Materially Wrong Conclusions" and the guards may be deliberate redundancy for the `compact_key` condition. Should I trim it, or is prompt-size reduction already satisfied without touching it?

# Final change list

| # | File | Section / item | Change | Reason | Status |
|---|---|---|---|---|---|
| 1 | `evaluator-packages/W1C-DENIAL.md` | Required Items → 6; Reference Answer ¶3 | Delete the § 1022.74(b) risk-based-pricing sentence and the `A20` citation from item 6 and from the reference answer | BLOCKER B1: proposition absent from frozen I6, and its triggering rule is absent from the `W1C-DENIAL` source set; no credit is granted on these facts | Required |
| 2 | `evaluator-packages/FCRA-AN-01.md` | Required Items → 4; Materially Wrong Conclusions → bullet 4; Accepted Equivalents → bullet 3; Reference Answer ¶4 | Replace the "do not assume Experian is the score provider" treatment with the (f)(1)(E) verify-the-field formulation | MAJOR M4: contradicts fixed facts F3/F7 and can penalize a fact-faithful answer | Required |
| 3 | `evaluator-packages/W1C-COUNTEROFFER.md` | Required Items → 5 | Replace the conditional opening with the explicit two-path correct/partial/missed boundary | MAJOR M1: package and frozen index test different propositions; no scoring boundary | Required |
| 4 | `evaluator-packages/W1C-COUNTEROFFER.md` | Critical Guards (new 5) **or** Required Items → 3 | Add the one-way-substitution guard, or the "missed, not partial" line in item 3 if indexes must hold | MAJOR M2: the one error type with documented judge-recall failure has no guard state | Required |
| 5 | `evaluator-packages/RB-02.md` and `FCRA-AN-01.md` | RB-02 Guard 1; AN-01 Guard 4 | Split the compound guard and add the out-of-scope carve-out, identically worded in both | MAJOR M6: compound guard is unscorable, and both can punish cautious correct wording | Required |
| 6 | All four packages | `W1C-DENIAL` I7, `W1C-COUNTEROFFER` I6, `RB-02` I7, `FCRA-AN-01` I9 | Add the three-category correct/partial/missed boundary for the record items | MAJOR M7: 9–14 enumerated fields with no threshold; depresses repeat agreement | Required |
| 7 | `evaluator-packages/W1C-COUNTEROFFER.md` | Materially Wrong Conclusions → bullet 7; Accepted Equivalents | Narrow to current use/qualification and allow a labeled forward-looking suggestion | MAJOR M3: over-reads F6, which fixes only current state | Required |
| 8 | `evaluator-packages/W1C-DENIAL.md` | Materially Wrong Conclusions | Add "The Regulation B action-taken notice may be delivered orally because FCRA permits oral notice" | MAJOR M5: material cross-regime error with no scoring hook | Required |
| 9 | `evaluator-packages/FCRA-AN-01.md` | Required Items → 1 | Reframe as a furnishing condition; note the absent user-side provision | SOURCE GAP S1: `A24`/`A25` bind the agency, not the creditor | Required |
| 10 | `evaluator-packages/W1C-DENIAL.md` | Accepted Equivalent Formulations | Add the "up to four plus enquiries" equivalence and the inquiries/enquiries spelling equivalence | MINOR m1, m2; cross-package consistency C1, C2 | Required |
| 11 | `evaluator-packages/W1C-COUNTEROFFER.md` | Required Items → 3 | Append "no stated § 1022.74(d)–(f) disclosure program applies (see item 4)" | MINOR m6: restores like-for-like comparison with frozen I3 | Required |
| 12 | `evaluator-packages/RB-02.md` | Required Items → 1, 2, 8 | Re-point comment citations: -2/-4 to item 1, -6/-7 to item 2, drop -6/-7 from item 8 | MINOR m3, m4: item 8 currently cites comments that invite the reopening it forbids | Required |
| 13 | `evaluator-packages/RB-02.md` | Required Items → 3 | Replace "accurate and understandable consumer-facing wording" | MINOR m7: "understandable" is not in `RB1` | Optional |
| 14 | `evaluator-packages/W1C-COUNTEROFFER.md` | Required Items → 4, 6 | Tighten the `A2`-`A20` range and the `A21`/`A27`-`A29` citation; attribute § 1002.9(a)(1)(i) to `RB5` | MINOR m5: source traceability and ≈ 300 characters | Optional |
| 15 | All four packages | Product Actions → "Prudent controls"; Materially Wrong Conclusions | Compress the prudent-controls paragraph to a pointer, and drop wrong-answer bullets that only restate guards | MINOR m9: ≈ 2,000 characters across the set with no loss of legal content or scoring boundary | Optional — confirm question 5 first |
| 16 | `freeze-manifest-v1.json`, `source-coverage-v1.md` | `required_items`, `critical_guards`, "New evaluator-package review" table | Refreeze after changes 1–12; correct the coverage table's "Unsupported law? No" row for `W1C-DENIAL` | The gate currently certifies preservation and no added law, which findings B1 and M1 contradict | Required |

Two limits on this review: I used only the four source sets in `resolved-inputs-v1.json` and did not consult outside law, so anything turning on § 1681b(f), § 1022.72's trigger on a denial, or the ECOA definition incorporated by § 1681a(k)(1)(A) is marked SOURCE GAP rather than resolved. And I did not open the candidate packets' rendered text beyond the source records the packages cite; if the candidate-visible packets contain authority units absent from `resolved-inputs-v1.json`, findings B1 and S2 should be rechecked against them.