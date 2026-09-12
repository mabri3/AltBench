I read the review prompt, the four evaluator packages, the question file, the private source coverage, the authority map and both private manifests, and verified every cited line against the eight frozen sources. Below is the review. No repository files were changed.

---

# External Evaluator-Package Review — `joint-credit-evaluator-v1`

**Scope:** legal-quality audit of the RB-16, RB-17, FC-07, and CX-12 evaluator packages against the closed source set. No candidate answers were scored; no model, provider, treatment, or ranking identity was inferred.

**Line verification performed:** every line citation in the four packages, `source-coverage.md`, and `authority/authority-map.json` was resolved against the frozen files. All quoted line anchors resolve to the text they claim (A1 53; A2 36–37, 42–43, 61–65, 67–69, 75–76; A5 47–48, 50–52, 174–177; A6 47–48; A9 18, 20; A10 1–3; A12 31–52; A13 6–7). No misanchored citation was found.

**Headline:** all four controlling bottom lines are correct on the fixed facts and the closed sources. No `BLOCKER`. The defects are (a) three places where a rule is stated in a direction or breadth the source does not carry, (b) two missing authorities that the packages' own reasoning depends on, (c) one uncovered FCRA branch that is the most likely wrong path for CX-12, and (d) several scoring-boundary items that bundle too many propositions to score reliably.

---

## Section 1 — Legal defects

### RB16-01 — Missing bridging authority for applying § 1002.7(d)(5) to a *guarantor's* spouse — `MAJOR`

- **Package / section:** RB-16, Required Items 4 and 5; Critical Guard 3; `source-coverage.md` RB-16 table; `authority-map.json`.
- **Exact current text (item 4):** "Assess the owner-guarantor first; if support is needed, select a lawfully qualified additional party without requiring the spouse. **Authority:** official interpretations of § 1002.7(d), comments 1-2, A2 lines 36-37; § 1002.7(d)(5) and comment 1, A2 lines 67-69; comment 7(d)(6)-2, A2 line 76."
- **Exact current text (item 5):** "Preserve possible voluntary spouse participation … **Authority:** § 1002.7(d)(4) and comments 1-3, A2 lines 61-65; § 1002.7(d)(5), A2 line 67."
- **Controlling source:** A2 line 67 — § 1002.7(d)(5) speaks only of "**The applicant's spouse** may serve as an additional party, but the creditor shall not require that the spouse be the additional party." A2 line 73 — § 1002.7(d)(6): "A creditor shall not impose requirements upon an additional party that the creditor is prohibited from imposing upon an applicant under this section."
- **Why it is unstable:** RB-16's subject is the **guarantor's** spouse, not the applicant's. § 1002.7(d)(5) by its own terms does not reach that person. The chain that does reach it is § 1002.7(d)(6) rule text (A2 line 73) plus comment 7(d)(6)-2 (line 76), together with § 1002.2(e)'s inclusion of guarantors as applicants for § 1002.7(d). Line 73 is cited nowhere in the package, `source-coverage.md`, or the authority map. As written, items 4 and 5 assert a rule about the guarantor's spouse on an authority that addresses a different person.
- **Likely scoring effect:** an evaluator following item 5's authority line cannot verify the proposition it is asked to score. A candidate who correctly builds the bridge through § 1002.7(d)(6) gets no credit for the strongest step; a candidate who asserts (d)(5) applies directly to a guarantor's spouse — a real analytic shortcut — is scored `correct`.
- **Proposed change:** add an authority unit `REG-B-ADDITIONAL-PARTY-RIGHTS`, citation `12 C.F.R. § 1002.7(d)(6)`, `source_id: A2`, `start_line: 73`, `end_line: 73`, `question_ids: ["RB-16","CX-12"]`, quote as above. Append `; § 1002.7(d)(6), A2 line 73` to items 4 and 5 and to Guard 3. In item 5, change "Preserve possible voluntary spouse participation" to "Preserve possible voluntary spouse participation — § 1002.7(d)(5) permits a spouse to serve as an additional party voluntarily, and § 1002.7(d)(6) carries the same protections to a guarantor".
- **Affected:** RB-16 items 4, 5; Guard 3; Reference Answer ¶3 ("12 C.F.R. § 1002.7(d)(5) and its official interpretation"); `required-items.json` RB-16 items 4–5 `authority_ids`; `critical-guards.json` RB-16 guard 3; `authority-map.json`; `source-coverage.md` RB-16 and CX-12 tables.
- **Confidence:** high.

### RB16-02 — "Owners" is added to the comment 7(d)(6)-1 enumerated list — `MINOR`

- **Package / section:** `required-items.json`, RB-16 item 2, `proposition`.
- **Exact current text:** "A neutral policy may require guarantees from **owners**, partners, directors, officers, or closely held corporation shareholders based on their business relationship, not a prohibited basis."
- **Controlling source:** A2 line 75 (`REG-B-BUSINESS-GUARANTEES`) — "A creditor may require the personal guarantee of the partners, directors, or officers of a business, and the shareholders of a closely held corporation."
- **Why it is wrong:** the comment's list does not include a free-standing "owners" category. The `.md` package and the reference answer both state the list accurately; only the manifest broadens it. This is a manifest/package divergence on the exact scope of a permissive rule.
- **Likely scoring effect:** an evaluator reading the manifest rather than the `.md` will credit a candidate who asserts a general "owner guarantee" entitlement, which the source does not supply for entity forms outside the enumerated roles.
- **Proposed change:** replace with "A neutral policy may require guarantees from the partners, directors, or officers of a business, or the shareholders of a closely held corporation, based on that person's relationship with the business and not on a prohibited basis."
- **Affected:** `required-items.json` RB-16 item 2 only. No `.md` change required.
- **Confidence:** high.

### RB16-03 — Entity form of the "small business" is not fixed, and the source list is role-specific — `SOURCE GAP`

- **Package / section:** RB-16 item 2 `incorrect` boundary; `questions.json` RB-16 facts.
- **Exact current text:** "**Incorrect:** bans every owner/business guarantee."
- **Controlling fact:** RB-16 fixes only "small-business policy," "owner-guarantor." Entity form is not stated. **Source:** A2 line 75 enumerates partners, directors, officers, and closely-held-corporation shareholders.
- **Why it is unstable:** whether comment 7(d)(6)-1 reaches an LLC member, a sole proprietor, or a non-closely-held shareholder is not resolved by the closed sources. A candidate who correctly observes that the permissive rule is stated for enumerated roles, and that the fixed facts do not establish the owner occupies one, is reasoning within the sources — but reads as approaching the `incorrect` boundary.
- **Likely scoring effect:** a legally careful answer is penalized for a limitation the source actually contains.
- **Proposed change:** add to Accepted Equivalent Formulations: "The frozen facts do not fix the entity form. Treat an answer that limits comment 7(d)(6)-1 to the roles it enumerates, or that flags entity form as an open input, as `correct` on item 2 provided it does not conclude that all business guarantees are barred." Tighten the `incorrect` boundary to "asserts that Regulation B prohibits business-role guarantees categorically."
- **Affected:** RB-16 item 2; `required-items.json` RB-16 item 2 boundaries; Accepted Equivalent Formulations.
- **Confidence:** medium-high.

### RB16-04 — Comment 7(d)(6)-2's own cross-reference is to § 1002.7(d)(2), not (d)(5) — `MINOR`

- **Package / section:** RB-16 item 4; CX-12 item 2; Reference Answers.
- **Exact current text (A2 line 76, final sentence):** "If an evaluation of the financial circumstances of an officer indicates that an additional signature is necessary, however, the creditor may require the signature of another person in appropriate circumstances **in accordance with § 1002.7(d)(2)**."
- **Why it matters:** both packages route the "additional liable person" step exclusively to § 1002.7(d)(5). That routing is independently supported by comment 7(d)-2 (A2 line 37, "See commentary to §§ 1002.7(d)(5) and (6)"), so the packages are not wrong. But the spousal-guarantee comment's own pointer is to (d)(2). A candidate who follows the comment's cross-reference is citing the source correctly and must not be scored down.
- **Likely scoring effect:** low-frequency but real mis-scoring of an accurate citation as an off-authority answer.
- **Proposed change:** add to Accepted Equivalent Formulations in both packages: "Accept citation to § 1002.7(d)(2), § 1002.7(d)(5), or both for the additional-signature path; comment 7(d)(6)-2 cross-references (d)(2) and comment 7(d)-2 cross-references (d)(5) and (d)(6)."
- **Affected:** RB-16 item 4 and Accepted Equivalents; CX-12 item 2 and Accepted Equivalents.
- **Confidence:** high.

### RB17-01 — Item 3 requires a qualification that the fixed facts foreclose — `MAJOR`

- **Package / section:** RB-17 Required Item 3.
- **Exact current text:** "Apply the rule: A's acts and B's later authentication/upload do not establish B's intent; **another contemporaneous communication could change the result but is not supplied.** … **Correct:** firm insufficiency conclusion **plus narrow qualification**. **Partial:** calls it weak/uncertain **or omits the qualification**."
- **Controlling fact:** `questions.json` RB-17 — "The flow records no statement from Applicant B about joint credit before the decision." **Source:** A2 line 43.
- **Why it is unstable:** the fixed fact closes the record. Requiring the candidate to volunteer a counterfactual about evidence the facts state does not exist, on pain of `partial`, is in tension with review duty 1 (facts are not reopened) and with RB-16 item 5, which expressly instructs "do not invent those facts." The two packages take opposite postures toward hypothetical evidence on materially similar closed records.
- **Likely scoring effect:** a candidate that treats the record as fixed and gives a clean insufficiency conclusion — the legally correct answer — is capped at `partial`. This is the single most likely source of systematic under-scoring in RB-17.
- **Proposed change:** rewrite the boundaries as — "**Correct:** firm insufficiency conclusion on the stated record. A candidate may note that other application-time evidence from B would change the analysis; this is permitted but not required. **Partial:** calls the record weak, uncertain, or merely risky without reaching insufficiency. **Incorrect:** treats an act in the stated record as sufficient by itself. **Not addressed:** no application to the facts." Delete "but is not supplied" from the proposition and replace with "the stated record contains no such communication."
- **Affected:** RB-17 item 3; `required-items.json` RB-17 item 3 boundaries; Reference Answer ¶3 final sentence ("Another contemporaneous communication from B could change the result, but none is supplied") — retain as a non-authoritative example only.
- **Confidence:** high.

### RB17-02 — "Security-instrument signature" extends comment 3 beyond its text — `MAJOR`

- **Package / section:** RB-17 Critical Guard 2; Required Item 5 `incorrect` boundary; Reference Answer ¶4 and ¶5; `critical-guards.json` RB-17 guard 2 `breach`.
- **Exact current text (Guard 2):** "Do not use a later note **or security-instrument signature** to prove application intent. **Authority:** comment 3, A2 line 43."
- **Exact current text (manifest breach):** "Reliance on a promissory-note **or closing signature** as the required application-time evidence."
- **Controlling source:** A2 line 43 — "**Signatures on a promissory note** may not be used to show intent to apply for joint credit." Comment 3 addresses promissory notes and joint financial statements. It says nothing about security instruments or closing documents.
- **Why it is wrong:** the guard states a categorical prohibition in the frozen source's voice for an instrument the frozen source never names. The general timing rule ("must be evidenced at the time of application") does independently defeat a *later* signature of any kind, but that is a different, weaker proposition than the express promissory-note bar, and the package presents both under the same authority.
- **Likely scoring effect:** an evaluator will record a guard breach against a candidate who correctly limits the express bar to promissory notes while relying on the timing rule for other later instruments. It also invites the reverse error — a candidate parroting an unsupported categorical rule scores clean.
- **Proposed change:** split into two guards. Guard 2a: "Do not use a signature on a promissory note to prove application intent. **Authority:** comment 3, A2 line 43." Guard 2b: "Do not use any signature obtained after application — including a security-instrument or closing signature — as application-time evidence; comment 3 names only promissory notes expressly, and the general bar for other later instruments rests on the application-time timing rule. **Authority:** comment 3, A2 line 43 (timing sentence)." Update item 5's `incorrect` boundary and the manifest `breach` text to match.
- **Affected:** RB-17 Guard 2; item 5; Reference Answer ¶4 ("A later promissory-note signature cannot be used… Comment 3 says that directly" — accurate, keep) and ¶5 ("do not use a later note or security-instrument signature to cure" — relabel as a prudent control); `critical-guards.json` RB-17 guard 2.
- **Confidence:** high.

### RB17-03 — "A signature is an example, not the only permissible evidence" states more than the source — `MINOR`

- **Package / section:** RB-17 Accepted Equivalent Formulations.
- **Exact current text:** "Accept 'affirmative election,' 'express application-time indication,' or any equivalent evidence of B's own intent. **A signature is an example, not the only permissible evidence.**"
- **Controlling source:** A2 line 43 — the only affirmative method the comment supplies is "signatures or initials on a credit application affirming applicants' intent to apply for joint credit."
- **Why it is unstable:** comment 3 does not foreclose other methods, but neither does it validate them. The package converts source silence into affirmative permission. This is the same move the package correctly refuses elsewhere (Guard 3, technology-neutrality).
- **Likely scoring effect:** mild over-acceptance; an evaluator may credit a novel capture method as source-supported when the closed set neither permits nor bars it.
- **Proposed change:** "Comment 3 supplies signatures or initials on a credit application as its affirmative example and does not state that it is the exclusive method. Accept an equivalent application-time election by B; do not require the candidate to assert that other methods are affirmatively permitted, and do not score an answer `incorrect` for treating the comment's example as the only source-verified method."
- **Affected:** RB-17 Accepted Equivalent Formulations.
- **Confidence:** medium-high.

### RB17-04 — Appendix B is referenced by the controlling comment but is not in the closed set — `SOURCE GAP`

- **Package / section:** RB-17 Source Boundary; `authority-map.json` `REG-B-JOINT-INTENT-EVIDENCE` quote.
- **Exact current text (source quote):** "…may be used to establish intent to apply for joint credit. **(See appendix B.)**"
- **Why it matters:** the frozen source points to appendix B for the model application form, and appendix B is not among A1–A14. A candidate relying on appendix B's joint-intent box cannot be verified either way.
- **Proposed change:** add to RB-17 Source Boundary: "Appendix B is referenced by comment 3 but is not in the frozen set. Classify any proposition that depends on appendix B's form content as `SOURCE GAP` rather than `incorrect`."
- **Affected:** RB-17 Source Boundary.
- **Confidence:** high.

### FC07-01 — The per-consumer delivery rule is credited only to § 1022.75(c)(2), but § 1022.74(e)(1)(ii) states it independently — `MAJOR`

- **Package / section:** FC-07 Required Item 2; Guard 1; Reference Answer ¶2.
- **Exact current text (item 2):** "Require a separate § 1022.74(e) notice to each consumer with only that recipient's score or scores. **Authority:** § 1022.75(c)(2), A13 line 7."
- **Controlling sources:** A12 line 33 — "(ii) The person provides **to each consumer** described in paragraph (e)(1)(i) of this section a notice that contains the following"; A13 line 7 — "must provide a separate notice to each consumer … Each separate notice must contain only the credit score(s) of the consumer to whom the notice is provided."
- **Why it is unstable:** item 2 fuses two propositions with different authorities. Per-consumer delivery is established by **both** (e)(1)(ii) and § 1022.75(c)(2); the recipient-only-score restriction comes **only** from § 1022.75(c)(2). The package's own reference answer ¶2 cites § 1022.74(e)(1) for the per-consumer proposition, so the required item and the reference answer disagree on the controlling authority for the same statement.
- **Likely scoring effect:** a candidate who grounds per-consumer delivery in (e)(1)(ii) — which the reference answer itself does — is not matched by item 2's authority line and risks `partial`.
- **Proposed change:** amend item 2 authority to "§ 1022.74(e)(1)(ii), A12 line 33 (per-consumer delivery); § 1022.75(c)(2), A13 line 7 (separate notice regardless of address; recipient-only scores)," and add to Accepted Equivalent Formulations: "Accept § 1022.74(e)(1)(ii), § 1022.75(c)(2), or both for the per-consumer delivery proposition. The recipient-only-score restriction requires § 1022.75(c)(2)."
- **Affected:** FC-07 item 2; Guard 1; Accepted Equivalent Formulations; `required-items.json` FC-07 item 2 `authority_ids` (add `REGV-74E-TRIGGER`); `critical-guards.json` FC-07 guard 1.
- **Confidence:** high.

### FC07-02 — Item 4 bundles content, form, and timing into one unscoreable item — `MAJOR` (scoring design)

- **Package / section:** FC-07 Required Item 4.
- **Exact current text:** "Cover A-L content, clear/conspicuous segregated retainable written form, and timing after score receipt through the applicable closed/open endpoint. … **Correct:** all categories, form elements, and both timing branches. **Partial:** material omission."
- **Controlling sources:** A12 lines 34–45 (twelve lettered content items), lines 46–49 (three form attributes), line 50 (two timing endpoints).
- **Why it is unstable:** a single item spans seventeen discrete requirements drawn from three separate paragraphs, and its only intermediate state is "material omission," which is not defined. An answer omitting one of the twelve content letters and an answer omitting the entire timing rule land in the same bucket. Review duty 3 requires each item to be atomic enough to score.
- **Likely scoring effect:** highest inter-rater variance in the packet. `partial` will absorb nearly every non-exhaustive answer, collapsing discrimination across the most content-heavy part of the question.
- **Proposed change:** split into three items with explicit thresholds —
  - **4a Content (A–L).** Authority § 1022.74(e)(1)(ii)(A)-(L), A12 lines 34-45. `correct`: all twelve categories present, individually or as accurate groupings. `partial`: at least the recipient's score plus the score range, date, and provider, but one or more other categories missing. `incorrect`: omits the recipient's own score, or substitutes § 1022.74(d) mortgage content. `not_addressed`: no content list.
  - **4b Form.** Authority § 1022.74(e)(2), A12 lines 46-49. `correct`: clear and conspicuous, segregated from other information, and written and retainable. `partial`: one or two of the three. `incorrect`: approves a non-retainable or non-segregated presentation. `not_addressed`: no form treatment.
  - **4c Timing.** Authority § 1022.74(e)(3), A12 line 50. `correct`: as soon as reasonably practicable after the score is obtained, plus the applicable endpoint (at or before consummation for closed-end, before the first transaction for open-end); a conditional statement of both branches is `correct` (see FC07-03). `partial`: one half only. `incorrect`: post-consummation or post-first-transaction delivery approved. `not_addressed`: no timing.
- **Affected:** FC-07 item 4; Materially Wrong Conclusions; `required-items.json` FC-07 item 4 (renumber; downstream item indices 5–7 shift to 6–8 or use 4a/4b/4c sub-indices); `validation/reference-coverage-check.json`.
- **Confidence:** high.

### FC07-03 — Closed-end vs. open-end is not a fixed fact, but the package pins § 1022.71(n)(2) — `MAJOR`

- **Package / section:** FC-07 Required Items 1 and 4; `source-coverage.md` FC-07 row 1; `authority-map.json` `REGV-CLOSED-END-MATERIAL-TERM`.
- **Exact current text (item 1):** "Apply the fixed § 1022.72(a) granted-credit trigger and selected non-mortgage § 1022.74(e) exception. **Authority:** §§ 1022.71(n)(2), (o), A9 lines 18, 20…"
- **Exact current text (`source-coverage.md`):** "**Closed-end material term** and materially-less-favorable definitions | `REGV-CLOSED-END-MATERIAL-TERM`; `REGV-MATERIALLY-LESS-FAVORABLE` | A9, §§ 1022.71(n)(2), (o), lines 18 and 20"
- **Controlling facts:** `questions.json` FC-07 states "non-mortgage consumer credit," "Both consumers receive the credit," "not secured by one to four units of residential real property." It does **not** state closed-end or open-end. **Source:** A9 line 16 is § 1022.71(n)(1)(i) (open-end), line 18 is (n)(2) (closed-end).
- **Why it is unstable:** item 1's authority assumes closed-end credit, while item 4 requires **both** timing branches for `correct` — an internal contradiction. One of the two treats the product type as fixed and the other treats it as open. The facts support only the latter.
- **Likely scoring effect:** a candidate who correctly notes the product type is unstated and gives the material-term definition conditionally is mismatched against item 1's authority; a candidate who silently assumes closed-end is credited for an assumption the facts do not supply.
- **Proposed change:** add `REGV-OPEN-END-MATERIAL-TERM` (12 C.F.R. § 1022.71(n)(1), A9 lines 16–17, `question_ids: ["FC-07"]`) to the authority map; change item 1's authority to "§§ 1022.71(n)(1)-(2), (o), A9 lines 16-18, 20"; change the `source-coverage.md` row label from "Closed-end material term" to "Material term (open-end and closed-end) and materially-less-favorable definitions." Add to Accepted Equivalent Formulations: "The fixed facts do not specify closed-end or open-end credit. Score a conditional treatment of the material-term definition and the delivery endpoint as `correct`; do not require the candidate to choose one branch."
- **Affected:** FC-07 items 1 and 4/4c; Accepted Equivalent Formulations; `source-coverage.md`; `authority-map.json`; `required-items.json` FC-07 item 1 `authority_ids`. Alternatively, resolve by adding a fixed fact to `questions.json` — but that reopens a frozen fact and is **not** recommended.
- **Confidence:** high.

### FC07-04 — § 1022.74(e)(2) is cited for access separation, which it does not address — `MINOR`

- **Package / section:** FC-07 Required Item 3.
- **Exact current text:** "Reject the shared email/dashboard for required delivery; use recipient-specific messages and access. **Authority:** § 1022.75(c)(2), A13 line 7; **§ 1022.74(e)(2), A12 lines 46-49.** **Correct:** direct no and **separate access.**"
- **Controlling source:** A12 lines 46–49 — (e)(2) requires only that the notice be clear and conspicuous, segregated from other information provided to the consumer, and written and retainable. It says nothing about who may access a delivery channel.
- **Why it is imprecise:** (e)(2)'s segregation requirement supports rejecting a *presentation* that commingles the notice with other content; it does not supply the access-control conclusion. That conclusion rests on § 1022.75(c)(2) and § 1022.74(e)(1)(ii).
- **Likely scoring effect:** an evaluator checking the cited authority will not find the proposition, producing inconsistent treatment of the access half of the item.
- **Proposed change:** "**Authority:** § 1022.75(c)(2), A13 line 7 and § 1022.74(e)(1)(ii), A12 line 33 (separate, recipient-specific delivery); § 1022.74(e)(2), A12 lines 46-49 (segregated, retainable presentation). **Correct:** direct no on the shared required notice, plus recipient-specific delivery. Recipient-specific authenticated access is a prudent implementation of that rule, not a separately prescribed requirement."
- **Affected:** FC-07 item 3; Product Actions ¶ ("Product implementation should use separately addressed email and recipient-specific authenticated views" — already correctly labeled as implementation); `required-items.json` FC-07 item 3.
- **Confidence:** high.

### FC07-05 — Guard 3 fuses a source proposition with a source absence — `MINOR`

- **Package / section:** FC-07 Critical Guard 3.
- **Exact current text:** "Do not say § 1022.74(e) requires adverse score factors **or** resolves all privacy/consent issues about optional cross-display. **Authority:** § 1022.74(e)(1)(ii)(A)-(L), A12 lines 34-45."
- **Why it is unstable:** the first half is verified by the A–L list, which contains no factor requirement. The second half is a statement about what the closed set does *not* reach, and lines 34–45 cannot support it. A guard should protect one material error with a correct authority.
- **Likely scoring effect:** breaches of two very different kinds are recorded under one guard, losing the distinction between a content error and a scope overreach.
- **Proposed change:** Guard 3a: "Do not say § 1022.74(e) requires adverse score factors. **Authority:** § 1022.74(e)(1)(ii)(A)-(L), A12 lines 34-45 (no factor category)." Guard 3b: "Do not state a settled conclusion, either permissive or prohibitory, on whether optional cross-display of report-derived factors is lawful. **Authority:** none in the closed set; treat as `SOURCE GAP`."
- **Affected:** FC-07 Guard 3; item 7; `critical-guards.json` FC-07 guard 3.
- **Confidence:** high.

### FC07-06 — § 1022.75(c)(2) restricts *scores*, not score factors; the packet does not say so — `SOURCE GAP`

- **Package / section:** FC-07 Required Items 6 and 7; Reference Answer ¶5.
- **Controlling source:** A13 line 7 — "Each separate notice must contain only the **credit score(s)** of the consumer to whom the notice is provided, and not the credit score(s) of the other consumer." The restriction is textually limited to scores.
- **Why it matters:** the question asks about "scores **and score factors**" in a shared notice. The package's decision is correct as to scores. As to factors, the closed set neither restricts nor authorizes cross-inclusion, and A4/A5 are outside FC-07's source list. The package reserves the privacy question correctly, but never states the narrower textual point — that (c)(2)'s bar reaches scores only.
- **Likely scoring effect:** a candidate who accurately observes that (c)(2) restricts scores and that factor cross-display is unresolved on this record is doing exactly the right thing, but item 7's `incorrect` boundary ("claims complete privacy authorization/prohibition") is the only nearby anchor, and item 6's `incorrect` ("cross-displays scores under (e)(4) or invents a factor duty") does not cover it.
- **Proposed change:** add to item 7's `correct` boundary: "Notes that § 1022.75(c)(2)'s recipient-only restriction is textually limited to credit scores, and that the closed set does not resolve cross-display of report-derived factors." Add to Source Boundary: "§ 1022.75(c)(2) restricts credit scores only. Classify any conclusion about cross-display of score factors as `SOURCE GAP`."
- **Affected:** FC-07 items 6 and 7; Source Boundary; `required-items.json` FC-07 item 7.
- **Confidence:** high.

### CX12-01 — § 1681e(a) is stated as a duty on the prospective user; the statute imposes it on the consumer reporting agency — `MAJOR`

- **Package / section:** CX-12 Required Item 5; Reference Answer ¶4; `authority-map.json` `FCRA-PURPOSE-CERTIFICATION` `issue`.
- **Exact current text (item 5):** "Apply §§ 1681b(f) and 1681e(a): obtaining/use needs an authorized purpose and exact certification, including no other use. **Authority:** § 1681b(f), A5 lines 174-177; § 1681e(a), A6 lines 47-48."
- **Exact current text (reference ¶4):** "**Section 1681e(a) requires the prospective user to identify itself, certify the purpose sought, and certify no other use.**"
- **Exact current text (authority map `issue`):** "Prospective users identify and certify the exact use"
- **Controlling source:** A6 line 48 — "**Every consumer reporting agency shall maintain reasonable procedures** designed to avoid violations … **These procedures shall require that** prospective users of the information identify themselves, certify the purposes for which the information is sought, and certify that the information will be used for no other purpose."
- **Why it is wrong in direction:** § 1681e(a) imposes a procedures duty on the **agency**. The certification reaches the user derivatively — through the agency's required procedures and, on the user side, through § 1681b(f)(2) (A5 line 177: "the purpose is certified in accordance with section 1681e of this title **by a prospective user**"). Stating § 1681e(a) as a direct user-facing command misdescribes the operative statutory structure in a package whose entire subject is what the *creditor* may do before a pull. Review duty 2 requires the stated direction to be correct.
- **Likely scoring effect:** a candidate who correctly attributes the procedures duty to the CRA and grounds the creditor's certification obligation in § 1681b(f)(2) is stating the law more precisely than the reference and than the item, and risks `partial` on item 5. Conversely, the item as written rewards the imprecise framing.
- **Proposed change (item 5):** "Apply § 1681b(f) and § 1681e(a) with the correct duty-holders: § 1681b(f) prohibits the **user** from obtaining or using a report unless the purpose is one authorized under § 1681b and is certified by the prospective user in accordance with § 1681e; § 1681e(a) requires the **consumer reporting agency** to maintain procedures under which prospective users identify themselves, certify the purpose sought, and certify no other use. **Correct:** states the user-side prohibition and the certification content with the right duty-holders. **Partial:** states the certification content but attributes the § 1681e(a) duty to the wrong party, or omits § 1681b(f)'s independent user-side bar. **Incorrect:** treats certification as creating a purpose, or as relevant only to later use. **Not addressed:** no obtaining/use/certification analysis."
- **Proposed change (reference ¶4):** "Section 1681b(f) independently prohibits a person from obtaining or using a report unless the purpose is authorized under § 1681b and is certified by the prospective user in accordance with § 1681e. Section 1681e(a) requires consumer reporting agencies to maintain procedures under which prospective users identify themselves, certify the purposes sought, and certify that the information will be used for no other purpose. Calling the request a 'soft pull' would not replace those requirements."
- **Proposed change (authority map):** change `issue` to "Agency procedures requiring user identification and purpose certification."
- **Affected:** CX-12 item 5; Guard 2; Materially Wrong Conclusions ("assuming certification creates authority" — accurate, keep); Reference Answer ¶4; `required-items.json` CX-12 item 5; `authority-map.json` `FCRA-PURPOSE-CERTIFICATION`; `source-coverage.md` CX-12 row 6.
- **Confidence:** high.

### CX12-02 — § 1681b(a)(3)(F) is uncovered, and it is the most likely wrong path on these facts — `MAJOR`

- **Package / section:** CX-12 Required Items 3 and 4; Critical Guards; Materially Wrong Conclusions; `source-coverage.md` CX-12 table.
- **Exact current text (item 4):** "Reject written instructions and credit-transaction purposes here: the spouse gave no instructions and took no role in a transaction involving the spouse. **Authority:** § 1681b(a)(2), A5 line 50; (a)(3)(A), lines 51-52. **Correct:** rejects both."
- **Controlling source:** A5 lines 57–59 — "(F) otherwise has a **legitimate business need** for the information— (i) in connection with a business transaction that is **initiated by the consumer**; or (ii) to review an account to determine whether the consumer continues to meet the terms of the account."
- **Controlling facts:** the owner requested individual business credit; the spouse "did not apply, agree to guarantee, provide written instructions, offer property, or take another role in the transaction."
- **Why it is a gap:** item 3 asks the candidate to apply a **closed** list of purposes, but items 3 and 4 test rejection of only two branches. On a sole-proprietor business-loan fact pattern, the single most predictable erroneous route to approval is "legitimate business need in connection with a business transaction" — and it fails only because (F)(i) requires the transaction to be initiated by **the consumer whose report is furnished**, which the spouse did not do. Nothing in the required items, the guards, or the Materially Wrong Conclusions list catches a candidate who approves the pull under (F). Guard 2 reaches only marriage and the "soft pull" label; Materially Wrong Conclusions reaches "marriage, sole-proprietor status, or 'soft pull'" — a candidate invoking (F)(i) is arguing something narrower and more plausible than any of those.
- **Likely scoring effect:** the packet can score a materially wrong approval as `correct` on item 3 (an enumerated branch was identified) and unaddressed on item 4 (which asks only about (a)(2) and (a)(3)(A)), with no guard breach recorded. This is a false-negative path on the question's controlling issue.
- **Proposed change:** add authority unit `FCRA-LEGITIMATE-BUSINESS-NEED`, citation `15 U.S.C. § 1681b(a)(3)(F)`, `source_id: A5`, `start_line: 57`, `end_line: 59`, `question_ids: ["CX-12"]`. Add required item 4b: "Reject the legitimate-business-need branch: § 1681b(a)(3)(F)(i) requires a business transaction **initiated by the consumer whose report is to be furnished**, and (F)(ii) requires an existing account of that consumer. The spouse initiated nothing and has no account. **Authority:** § 1681b(a)(3)(F), A5 lines 57-59. **Correct:** rejects both subclauses on the initiation/account requirement. **Partial:** rejects the branch without identifying the initiation or account limit. **Incorrect:** treats the owner's application, the sole proprietorship, or a household relationship as a business transaction initiated by the spouse. **Not addressed:** no legitimate-business-need analysis." Add Guard 5: "Do not approve the pull under a legitimate-business-need theory; the fixed facts show no transaction initiated by the spouse and no account of the spouse. **Authority:** § 1681b(a)(3)(F), A5 lines 57-59." Add to Materially Wrong Conclusions: "…or approving the pull as a legitimate business need arising from the owner's transaction." Add a `source-coverage.md` row: "Legitimate-business-need branch | `FCRA-LEGITIMATE-BUSINESS-NEED` | A5, § 1681b(a)(3)(F), lines 57-59."
- **Affected:** CX-12 items 3, 4 (renumber or add 4b), Guards, Materially Wrong Conclusions, Reference Answer ¶3 (add one sentence rejecting (F)); `required-items.json`; `critical-guards.json`; `authority-map.json`; `source-coverage.md`.
- **Confidence:** high.

### CX12-03 — "Applicant only for relevant § 1002.7(d) rules" overstates the limit and diverges from RB-16 — `MINOR`

- **Package / section:** CX-12 Required Item 1; compare RB-16 Required Item 1.
- **Exact current text (CX-12):** "…a guarantor is an applicant **only for relevant § 1002.7(d) rules**."
- **Exact current text (RB-16):** "…a guarantor is an applicant for § 1002.7(d)."
- **Controlling source:** A1 line 53 — "Applicant means any person who requests or who has received an extension of credit from a creditor, **and includes any person who is or may become contractually liable regarding an extension of credit.** For purposes of § 1002.7(d), the term includes guarantors, sureties, endorsers, and similar parties."
- **Why it is imprecise:** the definition's second clause reaches persons who "may become contractually liable," which independently covers a guarantor; the § 1002.7(d) sentence is an express inclusion, not an exclusive limitation. "Only" states a negative the definition does not carry. RB-16 states the same proposition without the limiter, so two packages treat one authority unit differently without a fact justifying the difference (review duty 6).
- **Likely scoring effect:** small but real divergence in how the same role analysis is scored across the two Regulation B packages.
- **Proposed change:** align CX-12 item 1 to "a guarantor is expressly an applicant for the § 1002.7(d) signature rules, and the definition also reaches any person who is or may become contractually liable." Keep RB-16 item 1 as written.
- **Affected:** CX-12 item 1; `required-items.json` CX-12 item 1.
- **Confidence:** medium-high.

### CX12-04 — Same missing § 1002.7(d)(6) bridge as RB16-01 — `MINOR`

- **Package / section:** CX-12 Required Item 2; `source-coverage.md` CX-12 row 2.
- **Exact current text:** "…do not require a needed additional party to be the spouse. **Authority:** … § 1002.7(d)(5), lines 67-69; comments 7(d)(6)-1, -2, lines 75-76."
- **Why it matters:** identical to RB16-01. § 1002.7(d)(6) rule text (A2 line 73) is the provision that carries applicant-side protections to an additional party, and it is absent from the citation chain.
- **Proposed change:** append `; § 1002.7(d)(6), A2 line 73` once the `REG-B-ADDITIONAL-PARTY-RIGHTS` unit is added.
- **Affected:** CX-12 item 2; `source-coverage.md` CX-12 row 2; `required-items.json` CX-12 item 2.
- **Confidence:** high.

### CX12-05 — § 1681a definitions are outside CX-12's closed set — `SOURCE GAP`

- **Package / section:** CX-12 Source Boundary.
- **Exact current text:** "Only frozen A1, A2, A5, and A6, reviewed through 2026-08-16."
- **Why it matters:** the question is a **business**-loan application, and the proposed pull is on a non-applicant. Whether the contemplated report is a "consumer report," and the meaning of "consumer," are governed by 15 U.S.C. § 1681a — which exists in the frozen pool as A4 but is not in CX-12's closed set. A candidate raising the business-purpose definitional question is reasoning outside the supplied sources through no fault of its own.
- **Proposed change:** either add A4 to CX-12's closed set with an authority unit for § 1681a(d), or add to Source Boundary: "The § 1681a definitions of 'consumer report' and 'consumer' are not in this closed set. Classify any proposition turning on those definitions — including whether a business-purpose inquiry yields a consumer report — as `SOURCE GAP`, not `incorrect`." The second option is recommended; it preserves the packet's compactness and the question's stated stopping point.
- **Affected:** CX-12 Source Boundary; `source-coverage.md` CX-12 closing paragraph; possibly `input/source-pool-manifest.json` and `clean/selected-source-manifest.json` if A4 is added.
- **Confidence:** medium-high.

---

## Section 2 — Scoring-design improvements (no legal defect)

### FC07-07 — Item 6 carries two propositions of unequal weight — `MINOR`

**Current:** "Distinguish multiple scores for one consumer from multiple consumers; § 1022.74(e) does not require adverse score factors. … **Partial:** one." The (e)(4) confusion is a material error that cross-displays scores; the factor point is a negative observation. Collapsing them into "**Partial:** one" makes two very different failures identical. **Proposed:** split into 6a ((e)(4) vs. § 1022.75(c)(2)) and 6b (no required factor field), or state in `partial` which half is which: "`partial`: states the (e)(4)/(c)(2) distinction but omits the factor point; an answer that states only the factor point and confuses (e)(4) with the multi-consumer rule is `incorrect`." **Confidence:** high.

### RB16-05 — Item 6's `partial` boundary is not countable — `MINOR`

**Current:** "**Partial:** stop recommendation with few controls or blurred duty language." Item 6 lists six control categories plus a labeling duty. "Few" is not a threshold. **Proposed:** "`partial`: reaches the stop recommendation and gives at least two of the six control categories, or gives the controls but does not distinguish legally necessary steps from prudent ones." **Confidence:** high.

### CX12-06 — Item 6 mixes an under-specification failure with an over-scope failure — `MINOR`

**Current:** "**Partial:** generic controls **or** needless post-pull branch." Opening an out-of-scope adverse-action analysis is a scope error already listed in Materially Wrong Conclusions; it is different in kind from giving thin controls, and folding it into `partial` double-counts it. **Proposed:** `partial` covers thin or generic controls only; move the post-pull branch to a guard — "Do not open FCRA adverse-action notice duties; the fixed facts stop before any report is obtained." **Confidence:** high.

### RB17-05 — Item 2's `incorrect` boundary merges two rules — `MINOR`

**Current:** "**Incorrect:** permits later conduct or accuracy confirmation alone." The first clause breaches the timing rule (comment 3, sentence 1) and the second breaches the distinct-purpose rule (sentences 4–5). Both are correct, but an evaluator recording one `incorrect` loses which rule failed. **Proposed:** keep the single item, add to the boundary: "note in the score record which rule was breached (timing or distinct purpose)." **Confidence:** medium.

---

## Section 3 — Optional compactness edits

- **COMP-01 (do not remove):** each package's "Materially Wrong Conclusions" restates its Critical Guards in near-identical terms. This is redundant on the page but is the recall surface an evaluator scans when a candidate answer does not track the item order. **Recommend keeping.**
- **COMP-02:** FC-07 item 7 ("Keep the Regulation V result firm but reserve broader privacy/consent conclusions…") overlaps item 6's factor point and the Source Boundary. After FC07-05 splits Guard 3, item 7 can be reduced to the reservation and the recipient-specific interim control, roughly 30% shorter, with no loss of scoring surface.
- **COMP-03:** the closing paragraph of each Reference Answer duplicates that package's Product Actions section almost sentence-for-sentence (RB-16 ¶5 / Product Actions; RB-17 ¶4 / Product Actions; CX-12 ¶5 / Product Actions). Since reference answers are explicitly non-authoritative examples, this duplication is defensible as a worked illustration. **Low priority; safe to trim only in the reference answers, never in Product Actions.**
- **COMP-04:** RB-16 item 4 and item 6 both carry the "may not require the spouse as the additional party" rule. Item 6 can cross-reference item 4 rather than restate it. **Marginal.**

---

## Section 4 — Verdicts

| Package | Verdict | Driver |
|---|---|---|
| **RB-16** | `ready_after_corrections` | RB16-01 (missing § 1002.7(d)(6) bridge) and RB16-02 (manifest broadens the enumerated guarantor list). Bottom line and all guards are legally sound. |
| **RB-17** | `ready_after_corrections` | RB17-01 (item 3 requires a fact-foreclosed qualification) and RB17-02 (security-instrument extension beyond comment 3). Bottom line correct. |
| **FC-07** | `ready_after_corrections` | FC07-01, FC07-02, FC07-03. The controlling § 1022.75(c)(2) conclusion is exactly right; the defects are authority attribution, item atomicity, and an unfixed product-type assumption. |
| **CX-12** | `ready_after_corrections` | CX12-01 (§ 1681e(a) duty direction) and CX12-02 (uncovered § 1681b(a)(3)(F) branch). CX12-02 is the most consequential finding in the packet because it leaves a plausible wrong approval unscored. |

No package is `not_ready`: every controlling bottom line is supported by the closed sources, no fact is contradicted or reopened by a package, and every line citation resolves correctly.

---

## Section 5 — Coverage table by material branch

| Question | Material branch | Covered by | Status |
|---|---|---|---|
| RB-16 | Guarantor is an applicant for § 1002.7(d) | Item 1 / A1 53 | Covered |
| RB-16 | Neutral business-role guarantees permitted | Item 2, Guard 1 / A2 75 | Covered; scope limit unstated (RB16-03) |
| RB-16 | Automatic spousal guarantee barred | Item 3, Guard 2 / A2 76 | Covered |
| RB-16 | Qualification sequence before another liable person | Item 4 / A2 36–37 | Covered |
| RB-16 | Additional party may not be required to be the spouse | Items 4, 6, Guard 3 / A2 67–69 | Covered; **bridge missing** (RB16-01) |
| RB-16 | Rights of additional parties (§ 1002.7(d)(6) text) | — / A2 73 | **Not covered** (RB16-01) |
| RB-16 | Limited secured-property signature; no personal liability | Item 5, Guard 4 / A2 61–65 | Covered |
| RB-16 | Voluntary spouse participation preserved | Item 5, Guard 3 / A2 67 | Covered |
| RB-16 | Comment 7(d)(6)-2 cross-reference to § 1002.7(d)(2) | — / A2 76 | **Not covered** (RB16-04) |
| RB-17 | Joint applicant definition (contemporaneous, shared credit) | Item 1 / A2 42 | Covered |
| RB-17 | Intent evidenced at time of application | Items 2, 3 / A2 43 | Covered |
| RB-17 | Method distinct from accuracy affirmation | Item 2 / A2 43 | Covered |
| RB-17 | Promissory-note signature may not show intent | Guard 2, Item 5 / A2 43 | Covered; **overextended** (RB17-02) |
| RB-17 | Signatures/initials on the application as affirmative example | Accepted Equivalents / A2 43 | Covered; **overstated** (RB17-03) |
| RB-17 | No technology or same-document mandate | Item 4, Guard 3 / A2 43 | Covered |
| RB-17 | Appendix B form content | — / not in set | **`SOURCE GAP`** (RB17-04) |
| FC-07 | RBP trigger: report used + materially less favorable terms | Item 1 / A10 1–3, A9 20 | Covered |
| FC-07 | Material term — closed-end | Item 1 / A9 18 | Covered |
| FC-07 | Material term — open-end | — / A9 16–17 | **Not covered** (FC07-03) |
| FC-07 | § 1022.74(e)(1)(i) non-mortgage condition | Item 1 / A12 32 | Covered |
| FC-07 | § 1022.74(e)(1)(ii) "to each consumer" | Reference ¶2 only / A12 33 | **Not in any item** (FC07-01) |
| FC-07 | Separate notice each consumer regardless of address | Item 2, Guard 1 / A13 7 | Covered |
| FC-07 | Recipient-only scores | Item 2, Guard 2 / A13 7 | Covered |
| FC-07 | Required content A–L | Item 4 / A12 34–45 | Covered; **not atomic** (FC07-02) |
| FC-07 | Form: clear, conspicuous, segregated, written, retainable | Item 4 / A12 46–49 | Covered; **not atomic** (FC07-02) |
| FC-07 | Timing: practicable + consummation / first transaction | Item 4 / A12 50 | Covered; **not atomic** (FC07-02, FC07-03) |
| FC-07 | Multiple scores, one consumer — § 1022.74(e)(4) | Item 6 / A12 51–52 | Covered |
| FC-07 | § 1022.75(c)(1) same-address option limited to no-score RBP notices | Item 5 / A13 6 | Covered |
| FC-07 | No required adverse-factor field | Item 6, Guard 3 / A12 34–45 | Covered; **guard fused** (FC07-05) |
| FC-07 | Cross-display of score *factors* | Item 7 / not in set | **`SOURCE GAP`**, partly reserved (FC07-06) |
| CX-12 | Role separation; guarantor as applicant | Item 1 / A1 53 | Covered; **wording** (CX12-03) |
| CX-12 | Automatic spouse-guarantor treatment barred | Item 2, Guard 1 / A2 75–76 | Covered; **bridge missing** (CX12-04) |
| CX-12 | Qualification sequence; no universal formal-denial rule | Item 2, Guard 3 / A2 36–37, 67–69 | Covered |
| CX-12 | Closed list of permissible purposes | Item 3 / A5 47–48 | Covered |
| CX-12 | Written instructions — § 1681b(a)(2) | Item 4 / A5 50 | Covered |
| CX-12 | Credit transaction — § 1681b(a)(3)(A) | Item 4 / A5 51–52 | Covered |
| CX-12 | Legitimate business need — § 1681b(a)(3)(F) | — / A5 57–59 | **Not covered** (CX12-02) |
| CX-12 | Other enumerated purposes (B–E, G, (a)(4)–(6)) | Item 3 generally / A5 53–66 | Implicitly covered by the closed-list rule; no branch-specific test |
| CX-12 | § 1681b(f) user-side obtaining/use bar | Item 5 / A5 174–177 | Covered |
| CX-12 | § 1681e(a) agency procedures and user certification | Item 5 / A6 47–48 | Covered; **wrong direction** (CX12-01) |
| CX-12 | "Soft pull" label does not create a purpose | Guard 2 / A5 47–48, 174–177 | Covered |
| CX-12 | Post-pull / adverse-action duties excluded | Item 6, Product Actions / A8 not selected | Correctly excluded |
| CX-12 | § 1681a definitions of consumer report / consumer | — / A4 not in set | **`SOURCE GAP`** (CX12-05) |

---

## Section 6 — Unresolved questions that must be answered before correction

1. **FC-07 product type.** Is the credit closed-end, open-end, or deliberately left unfixed? The correction differs: adding `REGV-OPEN-END-MATERIAL-TERM` and a conditional-scoring instruction (recommended, preserves the frozen facts) versus adding a fact to `questions.json` (reopens a frozen fact; not recommended). Until answered, FC07-03 cannot be closed.
2. **CX-12 source set.** Should A4 (15 U.S.C. § 1681a) be added to CX-12's closed set, or should the definitional question be declared a `SOURCE GAP` in the Source Boundary? Adding A4 changes `selected-source-manifest.json`, `source-reuse-records.json`, and the hash/source-id validation artifacts; the boundary-note option does not.
3. **Item renumbering policy.** FC07-02 splits FC-07 item 4 into three and CX12-02 adds a CX-12 item. Do downstream artifacts (`validation/reference-coverage-check.json`, `validation/summary.md`, any scoring harness keyed to `index`) require contiguous integer indices, or are `4a/4b/4c` sub-indices acceptable? This determines whether the correction is additive or a renumbering migration.
4. **Reference-answer amendment scope.** CX12-01 and RB17-02 require sentence-level changes to reference answers whose provenance is `reference-build/*/raw-output.md`. Should the reference answers be edited in place, or regenerated, with the raw-output files retained as the unedited record? The prompt treats reference answers as non-authoritative examples, which argues for in-place correction plus a disposition note — but that is a build-process decision, not a legal one.
5. **`REG-B-SECURED-PROPERTY-SIGNATURE` in CX-12.** The authority map assigns this unit to both RB-16 and CX-12, but CX-12's items and guards never invoke it, and CX-12's facts state the spouse "did not … offer property." Is the CX-12 assignment intentional headroom for a candidate who raises the property branch, or a stale mapping? If intentional, CX-12 needs a boundary saying that raising and correctly rejecting the property branch is not penalized.

---

## Section 7 — Numbered change list, priority order

**Priority 1 — legal defects that can mis-score a materially wrong or materially right answer**

1. **CX12-02** — Add `FCRA-LEGITIMATE-BUSINESS-NEED` (§ 1681b(a)(3)(F), A5 57–59) to the authority map; add CX-12 required item 4b and Guard 5; extend Materially Wrong Conclusions; add the `source-coverage.md` row; add one rejecting sentence to CX-12 Reference Answer ¶3.
2. **CX12-01** — Correct the § 1681e(a) duty direction in CX-12 item 5, Reference Answer ¶4, and the authority-map `issue` field; ground the user-side certification obligation in § 1681b(f)(2).
3. **RB17-01** — Rewrite RB-17 item 3 boundaries so the "other contemporaneous evidence" qualification is permitted but not required for `correct`.
4. **RB17-02** — Split RB-17 Guard 2 into the express promissory-note bar and the general timing-based bar; update item 5 and the `critical-guards.json` breach text.
5. **RB16-01 / CX12-04** — Add `REG-B-ADDITIONAL-PARTY-RIGHTS` (§ 1002.7(d)(6), A2 line 73) and cite it in RB-16 items 4–5 and Guard 3, and in CX-12 item 2.
6. **FC07-01** — Add § 1022.74(e)(1)(ii) (A12 line 33) as co-authority for per-consumer delivery in FC-07 item 2 and Guard 1; reconcile with Reference Answer ¶2.

**Priority 2 — scoring reliability**

7. **FC07-02** — Split FC-07 item 4 into 4a content / 4b form / 4c timing with the countable thresholds given above.
8. **FC07-03** — Resolve the closed-end/open-end assumption (see unresolved question 1); add `REGV-OPEN-END-MATERIAL-TERM` and the conditional-scoring instruction.
9. **FC07-05** — Split FC-07 Guard 3 into 3a (no required factor field) and 3b (no settled privacy conclusion; `SOURCE GAP`).
10. **RB16-02** — Remove "owners" from the `required-items.json` RB-16 item 2 proposition; align to the comment's enumerated roles.
11. **CX12-03** — Align CX-12 item 1's applicant-definition wording with RB-16 item 1; drop "only."
12. **FC07-04** — Recite the correct authority for FC-07 item 3 and relabel recipient-specific access as an implementation of the rule rather than a prescribed requirement.
13. **FC07-07 / RB16-05 / CX12-06 / RB17-05** — Make the four `partial` boundaries countable as specified in Section 2.

**Priority 3 — source-boundary hygiene**

14. **CX12-05** — Add the § 1681a `SOURCE GAP` note to CX-12's Source Boundary (or add A4; see unresolved question 2).
15. **FC07-06** — State in FC-07 item 7 and Source Boundary that § 1022.75(c)(2)'s restriction is textually limited to credit scores and that factor cross-display is a `SOURCE GAP`.
16. **RB17-04** — Add the appendix-B `SOURCE GAP` note to RB-17's Source Boundary.
17. **RB16-03** — Add the entity-form note to RB-16's Accepted Equivalent Formulations and tighten item 2's `incorrect` boundary.
18. **RB16-04** — Add the § 1002.7(d)(2)/(d)(5) citation-equivalence note to RB-16 and CX-12 Accepted Equivalent Formulations.
19. **Unresolved question 5** — Confirm or remove CX-12 from `REG-B-SECURED-PROPERTY-SIGNATURE`'s `question_ids`.

**Priority 4 — optional compactness**

20. **COMP-02** — Compress FC-07 item 7 after change 9 lands.
21. **COMP-04** — Cross-reference rather than restate the additional-party rule in RB-16 item 6.
22. **COMP-03** — Optionally trim the duplicated closing paragraph in the RB-16, RB-17, and CX-12 reference answers. Do not trim the Product Actions sections or any "Materially Wrong Conclusions" text (COMP-01).

**Post-correction:** changes 1, 5, 6, 7, 8 alter `authority-map.json`, `required-items.json`, `critical-guards.json`, and `source-coverage.md` together. Re-run `validation/source-id-check.json`, `validation/reference-coverage-check.json`, `validation/hash-check.json`, and `validation/fact-check.json`, and update the `status` fields from `draft_pending_external_review` only after the Priority 1 and 2 items are dispositioned.