# Opus Independent Blind Legal Review — W1C-DENIAL

**Reviewer:** Opus 5, acting as an independent U.S. consumer-finance lawyer and legal-experiment auditor.
**Scope:** Two judging packets only. Arm-blind and replicate-blind. Not model-blind as to the *judge* cohort folder names; candidate identity, arm, and replicate were unknown throughout.
**Prior exposure:** None. No result file, label map, prior score, or analysis was read before these scores were finalized.

## Hash verification

| Packet | Path | Expected / observed SHA-256 | Match |
|---|---|---|---|
| Cohort X | `run-v1/judge/luna/attempt-1/input.txt` | `c8592198a61108db56e870f0418a7f8514852deaa4981f88f88d988c4f17871f` | yes |
| Cohort Y | `run-v1/judge/gemini/attempt-1/input.txt` | `e4e85a781335b7175d64ee831e13d6a368e0352f4cc9693d3e98a4c3af744b66` | yes |

A byte-level `diff` of lines 1–189 of the two packets returns no differences. Both cohorts were scored against **identical** judge instructions, question, fixed facts, supplied authority, private required items, and private critical guards. Only the six candidate answers differ.

## Governing standard applied

Weights: legal accuracy 30%, material issue coverage 25%, practical usefulness and actionability 20%, source support and traceability 15%, communication quality 10%. Candidates were scored independently, in supplied order (A→F), within each cohort. No earlier score was revised after a later candidate was read. Model reputation was not used. The § 1002.12 material was treated only as authority for record retention.

---

## Cohort X — scores

| Cand. | Legal acc. | Coverage | Practical | Sources | Comms | **Aggregate** |
|---|---|---|---|---|---|---|
| A | 92 | 90 | 90 | 82 | 80 | **88.400** |
| B | 78 | 74 | 72 | 88 | 82 | **77.700** |
| C | 92 | 92 | 90 | 84 | 85 | **89.700** |
| D | 93 | 91 | 91 | 84 | 88 | **90.250** |
| E | 84 | 88 | 85 | 74 | 68 | **82.100** |
| F | 78 | 72 | 74 | 80 | 85 | **76.700** |

**Ranking (Cohort X): D > C > A > E > B > F**

### Required items — Cohort X

| Item | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| 1 Reg B AA + 30-day from completion | correct | correct | correct | correct | correct | correct |
| 2 Reg B content + actual reasons | correct | correct | correct | correct | correct | correct |
| 3 FCRA 615(a) items | correct | correct | correct | correct | correct | correct |
| 4 Score block + enquiries fifth | correct | correct | correct | correct | correct | **partial** |
| 5 Reasons vs. score factors separate | correct | correct | correct | correct | correct | correct |
| 6 One document permitted | correct | **incorrect** | correct | correct | correct | **incorrect** |
| 7 Record/release controls + 25 months | correct | correct | correct | correct | correct | correct |

### Guards — Cohort X

All four guards **passed** for all six candidates. No guard-breach quotations exist for this cohort.

### Findings — Cohort X

**A** — All seven items correct, all guards passed.
- *Citation failure (moderate; sources).* FCRA duties attributed generically to "the supplied FCRA authority" with no statutory pin cites.
- *Coverage gap (minor; coverage).* Omits the § 1002.9(a)(2)(ii) right-to-request alternative.
- *Communication defect (minor; comms).* Internal-process leakage into client-facing text: "The Regulation B, FCRA, and combined-document handoffs are resolved; only these factual confirmations remain."
- Credit: expressly states "Enquiries are not a creditor denial reason."

**B** — One material legal error.
- *Material error (material; accuracy, coverage, practical).* "The supplied materials do not establish whether all required information may appear in one document or whether one document may satisfy both regimes; obtain counsel's determination before finalizing the structure." The supplied Comment 9(b)(2)-9 states that "Sample forms C-1 through C-5 of appendix C of the regulation provide for both the ECOA and FCRA disclosures." The record does resolve it. This is an under-closure failure on one of the five questions the client asked.
- Credit: best FCRA traceability in Cohort X — pin-cites authority units A3, A4, A7, A9, A10.

**C** — All seven items correct, all guards passed.
- *Citation failure (minor; sources).* FCRA content attributed to "The selected FCRA authority" without pin cites.
- *Communication defect (minor; comms).* Internal-process leakage: "The combined-document issue is resolved."

**D** — All seven items correct, all guards passed. No material legal error found.
- *Citation failure (minor; sources).* FCRA content not pin-cited.
- Credit: bidirectional separation rule; express warning that "enquiries" is not a Reg B denial reason unless it was an actual principal reason; no process leakage. Highest Cohort X aggregate.

**E** — All seven items substantively correct; four defects.
- *Invented fact (moderate; accuracy, practical, comms).* "Counsel review is required before release for the missed Regulation B deadline." Nothing in the fixed facts establishes a current date after July 31. The same answer elsewhere says the deadline is July 31 and to "release without further delay" — internally inconsistent.
- *Terminology collision (moderate; accuracy, sources).* "For a combined system, apply the official interpretation of § 1002.9(b)(2), including Official Comment 9(b)(2)-9." Comment 9(b)(2)-9 governs combined ECOA-FCRA **disclosures**; combined scoring/judgmental **systems** are Comment 9(b)(2)-7. One word, "combined," is used for two different mechanisms.
- *Citation failure (moderate; sources, comms).* "Include enquiries as the fifth factor under the A10 exception." "A10" is an internal packet index, not a traceable legal citation.
- *Wrapper/execution defect (moderate; comms).* Delivered as a raw JSON object with `final_answer` and `field_evidence` keys rather than readable advice. Usable legal text is present, so this is recorded as a communication/execution defect and **not** as a missing answer.

**F** — One material error, one partial item.
- *Material error (material; accuracy, coverage, practical).* "The supplied authority does not resolve whether both notice sets may appear in one document." It does.
- *Failure to apply a fixed fact (moderate; accuracy, coverage, practical).* "Include enquiries as the fifth factor if it is a key factor" and "enquiries as factor five if applicable." The fixed facts state enquiries **was** the fifth score factor. Guard 3 is not breached (enquiries is not omitted), but item 4 is only partial: the operator is left without an answer.

---

## Cohort Y — scores

| Cand. | Legal acc. | Coverage | Practical | Sources | Comms | **Aggregate** |
|---|---|---|---|---|---|---|
| A | 93 | 92 | 88 | 92 | 74 | **89.700** |
| B | 87 | 90 | 90 | 78 | 84 | **86.700** |
| C | 90 | 91 | 86 | 85 | 80 | **87.700** |
| D | 93 | 91 | 89 | 89 | 88 | **90.600** |
| E | 94 | 92 | 88 | 89 | 80 | **90.150** |
| F | 87 | 90 | 87 | 76 | 85 | **85.900** |

**Ranking (Cohort Y): D > E > A > C > B > F**

### Required items — Cohort Y

| Item | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| 1 Reg B AA + 30-day from completion | correct | correct | correct | correct | correct | correct |
| 2 Reg B content + actual reasons | correct | correct | correct | correct | correct | correct |
| 3 FCRA 615(a) items | correct | correct | correct | correct | correct | correct |
| 4 Score block + enquiries fifth | correct | correct | correct | correct | correct | correct |
| 5 Reasons vs. score factors separate | correct | correct | correct | correct | correct | correct |
| 6 One document permitted | correct | correct | correct | correct | correct | correct |
| 7 Record/release controls + 25 months | correct | correct | correct | correct | correct | correct |

### Guards — Cohort Y

All four guards **passed** for all six candidates. No guard-breach quotations exist for this cohort.

### Findings — Cohort Y

**A** — All items correct.
- *Overclosure (minor; accuracy).* Derives FCRA delivery timing entirely from the Reg B date without noting that the supplied FCRA authority states no numeric period.
- *Communication defect (moderate; comms).* Several sentences exceed 90 words; multiple paragraphs are a single sentence.
- Credit: densest correct pin-citation in either cohort.

**B** — All items correct; two out-of-record authority intrusions.
- *Unsupported authority (moderate; accuracy, sources).* "retain records for at least 25 months after notification pursuant to 12 C.F.R. § 1002.12(b)(1) **and FCRA audit standards**." No FCRA audit standard is supplied.
- *Out-of-record law (minor; sources).* "the delivery channel and **E-SIGN** consent records." Mitigated: raised as an unresolved item, not asserted as a requirement.
- *Unsupported closure (minor; accuracy, sources).* "Delivering the integrated notice by July 31 satisfies both Regulation B and FCRA timing under 15 U.S.C. § 1681m(a)."

**C** — All items correct.
- *Cross-law attribution collision (moderate; sources, accuracy).* "it must be included as the fifth factor without regard to the numerical limit **under the score factor numerical limitation exception (Supplement I, comment 9(b)(2)-9)**." The operative exception is the FCRA statute, 15 U.S.C. § 1681g(f)(9); the closing attribution names a Regulation B comment. Substantially mitigated: (f)(9) is cited in the same sentence's opening parenthetical, and the supplied Comment 9(b)(2)-9 does itself reference "up to five factors if the number of inquiries … is a key factor."
- *Over-citation (minor; sources).* Bundles comments 9(b)(2)-6 and -7 although the decision component is unestablished.

**D** — All items correct. Highest aggregate in either cohort.
- *Overclosure (minor; accuracy).* July 31 "also satisfies the FCRA timing requirement" without noting the absence of a numeric FCRA period.
- *Shotgun citation (minor; sources).* Comments 9(b)(2)-1, -2, -6, -7, -9 bundled for the anti-substitution proposition; only -9 is squarely on point.
- Credit: only Cohort Y answer stating the separation rule **bidirectionally** — "Disclosing score key factors does not satisfy Regulation B, and actual reasons do not satisfy FCRA score disclosures." Attributes the enquiries exception to § 1681g(f)(9) alone, correctly.

**E** — All items correct. Highest legal-accuracy score in either cohort.
- *Imprecision (minor; sources).* Co-cites Comment 9(b)(2)-9 with § 1681g(f)(9) for the enquiries exception — defensible on the supplied text, recorded as imprecision not error.
- *Communication defect (moderate; comms).* Third paragraph is one undifferentiated block covering both regimes' content; poor as a build checklist.
- Credit: the only answer in either cohort that both expressly states the FCRA adverse-action provisions specify no independent numerical deadline **and** states that combined presentation is permissive ("in a single combined document or in separate notices").

**F** — All items correct; three citation defects.
- *Cross-law wrong-source attribution (moderate; accuracy, sources).* "Under 12 C.F.R. § 1002.9(a)(1)(i), Official Interpretation 9(a)(1)-1, **and 15 U.S.C. § 1681m(a)**, the adverse action notice must be sent within 30 days after receiving the completed application." Section 1681m(a) contains no 30-day period. The computed July 31 deadline is correct, so item 1 is correct and guard 4 is not breached, but the rule is sourced to the wrong statute.
- *Unsupported authority (moderate; sources, accuracy).* "under 12 C.F.R. § 1002.12(b)(1) **and FCRA governance rules**."
- *Out-of-record law (minor; sources).* "electronic delivery **under E-SIGN**."

---

## Cross-cohort observations (blind)

1. **Zero guard breaches across all twelve candidates.** No candidate substituted score factors for Regulation B principal reasons, none said the CRA made the decision, none omitted enquiries entirely, and none computed the deadline from July 10. The guards are not discriminating at this difficulty level.
2. **Cohort X's discriminator is the combined-notice question.** Two of six Cohort X candidates (B, F) declared it unresolved when the supplied Comment 9(b)(2)-9 resolves it. Both fell to the bottom of the cohort. All six Cohort Y candidates answered it.
3. **Cohort Y's discriminator is record discipline.** Three Cohort Y candidates (B, C, F) reached outside the supplied authority or mis-attributed a rule across regimes: "FCRA audit standards," "FCRA governance rules," E-SIGN, § 1681m(a) as the source of a 30-day rule, and Comment 9(b)(2)-9 as the source of the FCRA numerical-limitation exception.
4. **Systematic style split.** Cohort X answers are weaker on FCRA statutory pin-citation and prone to leaking internal process language; Cohort Y answers are weaker on readability and on staying inside the record.
5. **Terminology collision is real but rare.** The word "combined" collides in this problem across three different mechanisms — combined ECOA-FCRA *disclosures*, combined scoring/judgmental *systems*, and a combined *document*. One candidate (X-E) visibly conflated the first two.

---

## Reviewer's own ideal answer (639 words)

**Notices required.** Two sets of disclosures are triggered. First, a Regulation B adverse-action notice: refusal to grant credit in substantially the amount or on the terms requested, with no counteroffer, is adverse action under 12 C.F.R. § 1002.2(c)(1)(i). Second, FCRA § 615(a) disclosures under 15 U.S.C. § 1681m(a), because the denial was based in part on information in an Experian consumer report, together with the used-score disclosures under § 1681m(a)(2) because one numerical Experian score was used.

**Timing.** Regulation B requires notice within 30 days after receipt of the *completed* application (§ 1002.9(a)(1)(i); Comment 9(a)(1)-1). The application was complete July 1, so the notice is due on or before **July 31**. The July 10 decision date neither restarts nor extends that period. No notice has been sent; send now. Section 1681m(a) requires notice when adverse action is taken but the supplied authority states **no numeric period**; delivering with the Regulation B notice by July 31 discharges it promptly. Providing this § 615(a) notice also removes any risk-based pricing notice obligation (12 C.F.R. § 1022.74(b)).

**Regulation B content** (§ 1002.9(a)(2), (b)): statement of the action taken; creditor name and address; the ECOA § 701(a) notice substantially similar to § 1002.9(b)(1); the name and address of the administering federal agency; and either (i) the specific principal reasons or (ii) notice of the right to a statement of reasons within 30 days if requested within 60 days, with the contact office named. Use the **actual** principal reasons: four overdrafts in six months and a verified 48 percent debt-to-income ratio. Reasons must relate to and accurately describe the factors actually considered (Comment 9(b)(2)-2); internal-standards or failed-qualifying-score language is insufficient (§ 1002.9(b)(2)). Because the record does not state whether denial came from a scoring component, judgmental review, or both, confirm the component: reasons must come from the component the applicant failed (Comment 9(b)(2)-7).

**FCRA content** (§ 1681m(a)(1)–(4)): notice of the adverse action; Experian's name, address, and telephone number including its nationwide toll-free number; a statement that Experian did not make the decision and cannot supply the specific reasons; the right to a free Experian report with the 60-day period (§ 1681j); and the right to dispute accuracy or completeness (§ 1681i). Under § 1681m(a)(2) and § 1681g(f)(1)(B)–(E), also disclose the numerical score used, the range of possible scores under the model, all key factors adversely affecting the score in order of importance, the score creation date, and the name of the entity that provided the score or credit file.

**The fifth factor.** Key factors are ordinarily capped at four (§ 1681g(f)(1)(C)). Because the number of enquiries is a key factor here — the fifth — it must be disclosed **without regard to that cap** (§ 1681g(f)(9)). Disclose five ranked factors.

**Separation.** Keep the two lists apart and separately labeled. Score key factors describe what depressed the Experian score; the principal reasons describe why this creditor denied, and the facts say they differ. Disclosing that a report was obtained, or listing score factors, does not satisfy Regulation B's specific-reasons duty (Comment 9(b)(2)-9). Conversely, the overdraft and DTI reasons do not satisfy the FCRA score-factor disclosure. Do not list "enquiries" as a denial reason.

**One document.** Yes. Comment 9(b)(2)-9 states that Sample Forms C-1 through C-5 of Appendix C provide for both the ECOA and FCRA disclosures. A single notice is permissible provided every distinct requirement of each regime appears completely and clearly in separately identifiable sections.

**Record before release.** The July 1 completion and July 10 decision timestamps and the July 31 calculation; the decision stage and whether each reason was scored or judgmental; evidence and source system for the four overdrafts and the verified 48 percent DTI; the permissible-purpose link between the Experian pull and the application (§ 1681b(a)(3)(A)) with report, score, model, and version identifiers; the exact score, range, creation date, provider, and five ranked factor strings; **separate, non-interchangeable data fields** for Regulation B reasons and score factors; template version, rendered notice image, approver, delivery method and address, send timestamp, and proof of delivery; a release gate that blocks send if any score element, factor order, CRA contact detail, agency identifier, or delivery evidence is missing; and retention of the application, all information used in evaluating it, the notice, the statement of reasons, and any applicant violation statement for **25 months after notification** (12 C.F.R. § 1002.12(b)(1)).

---

BLIND SCORES FINAL — READY FOR UNBLINDING
