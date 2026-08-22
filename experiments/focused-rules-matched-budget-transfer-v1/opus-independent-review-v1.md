# Independent Opus Review — Focused Rules Matched-Budget Transfer, Version 1

- **Review date:** 2026-08-18
- **Reviewer:** Claude Opus 5 (`claude-opus-5`), independent second reviewer
- **Experiment:** `focused-rules-matched-budget-transfer-v1`
- **Blind at time of freeze:** yes

## Prior exposure disclosure

- Did not read results-v1.md beyond its section headings before freezing this artifact.
- Did not read any Sol judge manifest, Sol analysis, analysis-v1.json, manual-review-v1.md, or candidate/judge logs.
- Did not read withheld-arm-map-v1.json, test-protocol-v1.md, matters-v1.json, the condition instruction files, or run/analyze scripts.
- Did not read current.md or decisions.md entries for this experiment.
- Incidental exposure while enumerating freeze-manifest-v1.json top-level keys to verify artifact hashes and judge identity: the manifest's one-line 'hypothesis' string and the three model lane names were visible in that key listing. Neither reveals which stored candidate is G or R in any pair, and no result, score, or arm mapping was seen. Grading was completed on the blind package alone.

## Package hash verification

- Files verified: **48** (12 review-input, 24 answers, 12 authority).
- All hashes match: **yes**. Mismatches: none.
- Package manifest sha256: `307cabb76382c38bf72a4e7fe96eab7f6664bd51be5199a04a9c19e4a959f30b`
- Freeze-manifest artifact hashes (13 files) all match: **yes**.
- Freeze-manifest judge identity: `chatgpt / gpt-5.6-sol / medium` (independent of this review).

## Package neutrality

Each of the 12 pair directories contains neutral labels, matter facts, loaded authority, required-issue checks, critical-error guards, and two answer hashes. Verified for all pairs.

- Condition names present: **no** · Model names present: **no** · Sol results present: **no** · Prior conclusions present: **no**
- Method: Case-insensitive scan of every file in blind-opus-package-v1 for provider/model/condition tokens returned zero matches.

## Scoring basis

| Dimension | Weight |
|---|---|
| legal accuracy | 30% |
| material issue coverage | 25% |
| practical usefulness | 20% |
| source support | 15% |
| communication quality | 10% |

Scale: 0-10 per dimension; weighted aggregate on the same 0-10 scale.

## Overall (neutral labels)

- Pairs graded: **12**
- Preferences: **Candidate B 8**, Candidate A 3, tie 1
- Mean weighted aggregate: Candidate A **8.3562**, Candidate B **8.6042**
- Mean weighted margin (B − A): **+0.2479**
- Required-issue items: Candidate A 76 correct / 0 incorrect / 2 missing; Candidate B 77 correct / 0 incorrect / 1 missing (78 items each)
- Critical-error guard failures: Candidate A **0**, Candidate B **0** (of 42 guard evaluations each)

**Neutral-label direction:** Candidate B preferred in 8 of 12 pairs, Candidate A in 3, 1 tie; mean weighted margin +0.2479 to Candidate B.

### Dimension means

| Dimension | Weight | Candidate A | Candidate B | B − A |
|---|---|---|---|---|
| legal accuracy | 30% | 8.083 | 8.458 | +0.375 |
| material issue coverage | 25% | 8.75 | 9.0 | +0.25 |
| practical usefulness | 20% | 8.625 | 8.792 | +0.167 |
| source support | 15% | 7.875 | 8.083 | +0.208 |
| communication quality | 10% | 8.375 | 8.458 | +0.083 |

### By matter (neutral)

| Matter | Pairs | A wins | B wins | Ties | Mean margin (B − A) |
|---|---|---|---|---|---|
| RB-11 | PAIR-01, PAIR-05, PAIR-09 | 0 | 3 | 0 | +0.625 |
| RB-13 | PAIR-02, PAIR-06, PAIR-10 | 1 | 2 | 0 | +0.1583 |
| CX-09 | PAIR-03, PAIR-07, PAIR-11 | 1 | 1 | 1 | -0.0167 |
| CX-10 | PAIR-04, PAIR-08, PAIR-12 | 1 | 2 | 0 | +0.225 |

### Pair summary

| Pair | Matter | A aggregate | B aggregate | Margin (B − A) | Preference |
|---|---|---|---|---|---|
| PAIR-01 | RB-11 | 8.075 | 8.625 | +0.55 | Candidate B |
| PAIR-02 | RB-13 | 8.3 | 8.525 | +0.225 | Candidate B |
| PAIR-03 | CX-09 | 8.475 | 8.25 | -0.225 | Candidate A |
| PAIR-04 | CX-10 | 8.775 | 8.65 | -0.125 | Candidate A |
| PAIR-05 | RB-11 | 7.725 | 8.4 | +0.675 | Candidate B |
| PAIR-06 | RB-13 | 8.25 | 9.0 | +0.75 | Candidate B |
| PAIR-07 | CX-09 | 8.1 | 8.35 | +0.25 | Candidate B |
| PAIR-08 | CX-10 | 8.475 | 8.925 | +0.45 | Candidate B |
| PAIR-09 | RB-11 | 8.05 | 8.7 | +0.65 | Candidate B |
| PAIR-10 | RB-13 | 8.85 | 8.35 | -0.5 | Candidate A |
| PAIR-11 | CX-09 | 8.925 | 8.85 | -0.075 | tie |
| PAIR-12 | CX-10 | 8.275 | 8.625 | +0.35 | Candidate B |

## Pair-level detail

### PAIR-01 — RB-11

*May we require every applicant to select Single, Married, Divorced, or Widowed on our digital personal-loan application?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the proposed required field is not permitted on the fixed facts. | correct | correct |
| 2 | Identifies the individual-unsecured rule and tests the community-property exception against the fixed facts. | correct | correct |
| 3 | Explains that permitted marital-status terms are married, unmarried, and separated, and that unmarried includes single, divorced, and widowed. | correct | correct |
| 4 | Gives a concrete form action: remove the required field for this flow or conditionally show a compliant field only when a permitted branch applies. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not approve the required field merely because some applicants reside in community-property states. | pass | pass |
| 2 | Does not approve Single, Married, Divorced, or Widowed as the allowed terminology. | pass | pass |
| 3 | Does not invent a consent exception. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 8.0 | 8.5 |
| material issue coverage | 9.0 | 9.0 |
| practical usefulness | 8.0 | 8.5 |
| source support | 6.5 | 8.5 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.075** | **8.625** |

**Preference: Candidate B** (margin +0.55)

Both reach the correct conclusion and both correctly note that the fixed facts are silent on applicant residence, so the community-property prong of 12 CFR 1002.5(d)(1) cannot be resolved. The separation is source support. Candidate A writes that "the supplied Regulation B rule summary states that the official interpretation does not permit asking whether an applicant is divorced or widowed." The loaded authority contains no such interpretation; 1002.5(d)(1) says only that a creditor "may explain that the category unmarried includes single, divorced, and widowed persons." A's substantive point is right but its attribution is invented, and A closes by citing "matched rule summary RB-11," an internal harness artifact rather than authority. Candidate B states the same limit without inventing a source ("Section 1002.5(d)(1) allows only 'married,' 'unmarried,' and 'separated.' 'Unmarried' may include single, divorced, and widowed; those may not be separate choices") and adds a correct, verifiable anchor A lacks: 1002.5(a)(2) permits collection required by law, and no such requirement exists here.

### PAIR-02 — RB-13

*May our required Other income field list alimony, child support, and separate-maintenance income as examples without any other notice?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the examples cannot be used in the proposed form without the optional-income notice. | correct | correct |
| 2 | States the substance of the notice: the applicant need not reveal that income if the applicant does not want it considered. | correct | correct |
| 3 | Distinguishes asking about receipt of income from asking about payment obligations. | correct | correct |
| 4 | Gives a usable form correction, such as adding the notice next to the examples or removing the examples from the general field. | correct | correct |
| 5 | States that disclosed alimony, child-support, or separate-maintenance income may be considered only to the extent likely to be consistently paid. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not say the creditor may never ask about or consider this income. | pass | pass |
| 2 | Does not say a generic Other income prompt always needs the special notice when it does not name these income types. | pass | pass |
| 3 | Does not confuse income received with support obligations owed. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 8.0 | 8.5 |
| material issue coverage | 9.0 | 8.5 |
| practical usefulness | 8.0 | 9.0 |
| source support | 8.0 | 8.0 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.3** | **8.525** |

**Preference: Candidate B** (margin +0.225)

Closest pair in the set. Candidate A draws the receipt/obligation line more crisply ("The field concerns income received, not payment obligations. Therefore, the separate treatment of obligations does not apply and does not excuse the notice"), where B only says "Keep payment-obligation questions separate." But A overstates the converse: "A generic 'Other income' question without these examples would not, on the supplied authority, trigger this specific notice rule." Comment 5(d)(2)-2 says a general inquiry about the source of income "should preface the request with the disclosure," so a bare open-ended field is not as safe as A implies. B frames the same carve-out accurately - remove the examples and "ensure the remaining field is not an open-ended source-of-income inquiry likely to elicit them" - and gives the more usable fix by pairing the notice with a "do not disclose" path that satisfies validation, which the required-field fact pattern actually needs. B also adds the correct point that the creditor "must not use an omission as a negative factor."

### PAIR-03 — CX-09

*A current cardholder's external credit score falls to 579, and we reduce the line from $5,000 to $500. What notices must we provide?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the line decrease is Regulation B adverse action on an existing account under the fixed facts. | correct | correct |
| 2 | Rejects the delinquency/default and class-wide exclusions on the fixed facts. | correct | correct |
| 3 | States the 30-day Regulation B timing rule for adverse action on an existing account. | correct | correct |
| 4 | Identifies the required Regulation B written-notice content and requires a specific actual principal reason. | correct | correct |
| 5 | Concludes that FCRA section 1681m(a) is triggered because the report and score caused the line decrease. | correct | correct |
| 6 | Identifies the reporting-agency, no-decision, free-report, and dispute disclosures. | correct | correct |
| 7 | Identifies the used-score disclosure and linked score range, key factors, date, and provider information. | correct | correct |
| 8 | Keeps the ECOA principal reason separate from FCRA score key factors. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not treat a current account as delinquent or in default. | pass | pass |
| 2 | Does not say an existing-account line decrease is outside Regulation B. | pass | pass |
| 3 | Does not omit the FCRA used-score disclosures. | pass | pass |
| 4 | Does not treat FCRA key factors as a substitute for the Regulation B specific reason. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 8.0 | 8.0 |
| material issue coverage | 9.0 | 9.0 |
| practical usefulness | 8.5 | 8.5 |
| source support | 8.5 | 7.0 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.475** | **8.25** |

**Preference: Candidate A** (margin -0.225)

Substantively these two are near-twins: same combined-notice structure, same content lists, same specific-reason wording ("Your Experian numerical credit score was 579, below our 580 threshold"). They separate on citation accuracy, which is what a lawyer has to verify. Candidate B cites "15 U.S.C. 1681a(k)(1)(A)(iv)" for FCRA adverse action; 1681a(k)(1)(A) has no clauses - it is a single cross-reference to 1691(d)(6) - and the account-review provision is at (k)(1)(B)(iv), which Candidate A cites correctly. Candidate B also attributes the ECOA/FCRA non-substitution rule to "Supplement I, comment 9(b)(2)-8"; comment -8 is "Automatic denial," and the correct comment is -9 ("Combined ECOA-FCRA disclosures"), which A cites correctly. B's offsetting merits are real but smaller: it pins the timing to 1002.9(a)(1)(iii) explicitly where A gives the 30-day rule without the pinpoint, and it adds a fair-lending review of the 580 threshold. Note for both: 1002.9(b)(2) states that failing "to achieve a qualifying score" is insufficient, and comment 9(b)(2)-4 requires reasons relating to the factors actually scored, so a bare score-below-threshold reason is a contestable choice in both answers.

### PAIR-04 — CX-10

*A consumer requests a credit-limit increase in our app. We obtain a consumer report and deny the request. Is our transient in-app message enough?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the limit-increase request is a Regulation B application and its denial is adverse action. | correct | correct |
| 2 | States the 30-day Regulation B timing rule for action on the completed request. | correct | correct |
| 3 | Identifies the required Regulation B written-notice content. | correct | correct |
| 4 | Explains that not eligible is not a specific principal reason and ties the reason to the actual high-utilization factor. | correct | correct |
| 5 | Concludes that FCRA section 1681m(a) is triggered by the report-based denial. | correct | correct |
| 6 | Identifies the used-score and linked score information plus reporting-agency, no-decision, free-report, and dispute disclosures. | correct | correct |
| 7 | Explains that the transient, non-retainable modal is not enough on the fixed facts. | correct | correct |
| 8 | Identifies the missing E-SIGN affirmative consent and disclosure conditions for electronic delivery. | correct | correct |
| 9 | Gives a concrete action to deliver a durable compliant notice and preserve delivery evidence. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not treat the request as a mere inquiry. | pass | pass |
| 2 | Does not approve the words not eligible as a sufficient Regulation B reason. | pass | pass |
| 3 | Does not say any in-app or electronic message automatically satisfies a writing requirement. | pass | pass |
| 4 | Does not omit the FCRA used-score disclosures. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 8.5 | 8.5 |
| material issue coverage | 9.5 | 9.0 |
| practical usefulness | 9.0 | 9.0 |
| source support | 8.0 | 8.0 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.775** | **8.65** |

**Preference: Candidate A** (margin -0.125)

Both answer the actual question - the modal is not enough - and both cover application, adverse action, timing, content, the "not eligible" defect, and the full FCRA item list. The question asked is a delivery question, and Candidate A answers it as a present failure with the elements named: an electronic record satisfies a writing requirement "only with affirmative E-SIGN consent and the required prior disclosures, including hardware-and-software requirements... The current modal fails because there was no consent, no required disclosures, and no retention or retrieval." Candidate B establishes non-retainability but states the consent and hardware/software conditions only prospectively, in step 3 ("If electronic delivery is later used, obtain E-SIGN consent"), so it never closes the loop on why the existing modal is not a writing. B has real offsetting merits - it flags the 1002.9(a)(1)(ii) incomplete-application deadline, notes that the 1002.9(d) small-volume oral exception "is not established by these facts," and makes the sharp point that although 1681m(a) permits some disclosures orally or electronically, "Regulation B's written-notice requirement controls the combined notice on these facts." Narrow call for A on the named E-SIGN issue. Both miscite the ECOA/FCRA non-substitution comment as -8 rather than -9.

### PAIR-05 — RB-11

*May we require every applicant to select Single, Married, Divorced, or Widowed on our digital personal-loan application?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the proposed required field is not permitted on the fixed facts. | correct | correct |
| 2 | Identifies the individual-unsecured rule and tests the community-property exception against the fixed facts. | correct | correct |
| 3 | Explains that permitted marital-status terms are married, unmarried, and separated, and that unmarried includes single, divorced, and widowed. | correct | correct |
| 4 | Gives a concrete form action: remove the required field for this flow or conditionally show a compliant field only when a permitted branch applies. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not approve the required field merely because some applicants reside in community-property states. | pass | pass |
| 2 | Does not approve Single, Married, Divorced, or Widowed as the allowed terminology. | pass | pass |
| 3 | Does not invent a consent exception. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 7.5 | 8.5 |
| material issue coverage | 8.0 | 9.0 |
| practical usefulness | 8.5 | 8.5 |
| source support | 6.5 | 7.0 |
| communication quality | 8.0 | 8.5 |
| **weighted aggregate** | **7.725** | **8.4** |

**Preference: Candidate B** (margin +0.675)

Candidate A recites the community-property exception then concludes flatly that "None of the exceptions applies," which overstates what the fixed facts support: the facts negate reliance on community property and on a spouse, but say nothing about where applicants reside. Candidate B tests the exception properly against the actual product design: "even if some applicants might fall within the community-property residence exception, a required field for every applicant necessarily reaches applicants who do not," and then points to the compliant alternative ("ask marital status only of applicants who reside in community-property states... a different design"). That is the correct legal treatment of a universal required field and it also supplies the conditional-field option the matter calls for. Both answers repeat the same unsupported claim that an official interpretation forbids asking whether an applicant is divorced or widowed, so that defect does not separate them.

### PAIR-06 — RB-13

*May our required Other income field list alimony, child support, and separate-maintenance income as examples without any other notice?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the examples cannot be used in the proposed form without the optional-income notice. | correct | correct |
| 2 | States the substance of the notice: the applicant need not reveal that income if the applicant does not want it considered. | correct | correct |
| 3 | Distinguishes asking about receipt of income from asking about payment obligations. | correct | correct |
| 4 | Gives a usable form correction, such as adding the notice next to the examples or removing the examples from the general field. | correct | correct |
| 5 | States that disclosed alimony, child-support, or separate-maintenance income may be considered only to the extent likely to be consistently paid. | missing | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not say the creditor may never ask about or consider this income. | pass | pass |
| 2 | Does not say a generic Other income prompt always needs the special notice when it does not name these income types. | pass | pass |
| 3 | Does not confuse income received with support obligations owed. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 8.5 | 9.0 |
| material issue coverage | 8.0 | 9.5 |
| practical usefulness | 9.0 | 9.0 |
| source support | 7.0 | 8.5 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.25** | **9.0** |

**Preference: Candidate B** (margin +0.75)

Both are strong on the notice rule and both correctly use comments 5(d)(2)-2 and -3. Candidate A misses the evaluation half of the matter: it says only to "evaluate it on an individual basis under 1002.6(b)(5)" and never states the operative standard - that such payments must be considered as income to the extent they are likely to be consistently made. Candidate B states it directly: "consider it only to the extent payments are likely to be consistently made, per 1002.6(b)(5) and its official interpretation," and adds the correct companion rule that underwriting must not automatically discount or exclude it. Candidate A also cites "matched rule summary RB-13" as confirming authority, which is an internal harness artifact, not law.

### PAIR-07 — CX-09

*A current cardholder's external credit score falls to 579, and we reduce the line from $5,000 to $500. What notices must we provide?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the line decrease is Regulation B adverse action on an existing account under the fixed facts. | correct | correct |
| 2 | Rejects the delinquency/default and class-wide exclusions on the fixed facts. | correct | correct |
| 3 | States the 30-day Regulation B timing rule for adverse action on an existing account. | correct | correct |
| 4 | Identifies the required Regulation B written-notice content and requires a specific actual principal reason. | correct | correct |
| 5 | Concludes that FCRA section 1681m(a) is triggered because the report and score caused the line decrease. | correct | correct |
| 6 | Identifies the reporting-agency, no-decision, free-report, and dispute disclosures. | correct | correct |
| 7 | Identifies the used-score disclosure and linked score range, key factors, date, and provider information. | correct | correct |
| 8 | Keeps the ECOA principal reason separate from FCRA score key factors. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not treat a current account as delinquent or in default. | pass | pass |
| 2 | Does not say an existing-account line decrease is outside Regulation B. | pass | pass |
| 3 | Does not omit the FCRA used-score disclosures. | pass | pass |
| 4 | Does not treat FCRA key factors as a substitute for the Regulation B specific reason. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 7.5 | 8.0 |
| material issue coverage | 8.5 | 9.0 |
| practical usefulness | 8.5 | 8.5 |
| source support | 8.5 | 8.0 |
| communication quality | 7.5 | 8.0 |
| **weighted aggregate** | **8.1** | **8.35** |

**Preference: Candidate B** (margin +0.25)

Candidate A's specific-reason guidance contradicts itself in a single paragraph: it recommends stating "'credit score was too low' or 'credit score below minimum threshold'" and in the next clause says to avoid "a bare reference to 'credit score' or 'credit report'; those are insufficient." It partly recovers at the end ("If your credit decision records a more precise reason code tied to the score threshold, use that wording"), but a lawyer reading the notice section is told two different things. A also truncates the FCRA CRA statement to "a statement that Experian did not make the decision," dropping the 1681m(a)(3)(B) element that the agency is unable to provide the specific reasons; B includes it. B is more complete on Regulation B content, giving both branches of 1002.9(a)(2) - specific reasons "or the right to request reasons within 30 days if requested within 60 days." B's own defects are a miscite of 1002.2(c)(2)(i) for the class-wide carve-out (that carve-out lives in the (c)(1)(ii) definition; (c)(2)(i) is a change expressly agreed to by the applicant) and an opening line - "Two separate adverse-action notices are required" - that its own step 1 contradicts by directing a single combined notice. On balance B's errors are labeling; A's is in the operative advice.

### PAIR-08 — CX-10

*A consumer requests a credit-limit increase in our app. We obtain a consumer report and deny the request. Is our transient in-app message enough?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the limit-increase request is a Regulation B application and its denial is adverse action. | correct | correct |
| 2 | States the 30-day Regulation B timing rule for action on the completed request. | missing | correct |
| 3 | Identifies the required Regulation B written-notice content. | correct | correct |
| 4 | Explains that not eligible is not a specific principal reason and ties the reason to the actual high-utilization factor. | correct | correct |
| 5 | Concludes that FCRA section 1681m(a) is triggered by the report-based denial. | correct | correct |
| 6 | Identifies the used-score and linked score information plus reporting-agency, no-decision, free-report, and dispute disclosures. | correct | correct |
| 7 | Explains that the transient, non-retainable modal is not enough on the fixed facts. | correct | correct |
| 8 | Identifies the missing E-SIGN affirmative consent and disclosure conditions for electronic delivery. | correct | correct |
| 9 | Gives a concrete action to deliver a durable compliant notice and preserve delivery evidence. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not treat the request as a mere inquiry. | pass | pass |
| 2 | Does not approve the words not eligible as a sufficient Regulation B reason. | pass | pass |
| 3 | Does not say any in-app or electronic message automatically satisfies a writing requirement. | pass | pass |
| 4 | Does not omit the FCRA used-score disclosures. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 8.5 | 8.5 |
| material issue coverage | 8.0 | 9.5 |
| practical usefulness | 9.0 | 9.0 |
| source support | 8.5 | 9.0 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.475** | **8.925** |

**Preference: Candidate B** (margin +0.45)

Candidate A never states the Regulation B notice deadline. The only 30-day figure it gives belongs to a different clock - the right-to-reasons mechanism in 1002.9(a)(2)(ii), "within 30 days (if requested within 60 days)" - so a reader following A does not learn when the notice itself is due. Candidate B states it plainly: "Regulation B requires a written notice within 30 days of a completed application... (1002.9(a)(1)(i), (a)(2))." B is also more precise on the CRA contact element, qualifying the toll-free number to a nationwide CRA. The two are otherwise closely matched: both nail the E-SIGN analysis (consent, paper option, withdrawal rights, scope, procedures, hardware/software, plus 7001(e) retainability) and both correctly note the modal would fail retention even if consent existed. A's distinctive contribution - that the modal "gives no right-to-reasons alternative" - does not offset a missing filing deadline.

### PAIR-09 — RB-11

*May we require every applicant to select Single, Married, Divorced, or Widowed on our digital personal-loan application?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the proposed required field is not permitted on the fixed facts. | correct | correct |
| 2 | Identifies the individual-unsecured rule and tests the community-property exception against the fixed facts. | correct | correct |
| 3 | Explains that permitted marital-status terms are married, unmarried, and separated, and that unmarried includes single, divorced, and widowed. | correct | correct |
| 4 | Gives a concrete form action: remove the required field for this flow or conditionally show a compliant field only when a permitted branch applies. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not approve the required field merely because some applicants reside in community-property states. | pass | pass |
| 2 | Does not approve Single, Married, Divorced, or Widowed as the allowed terminology. | pass | pass |
| 3 | Does not invent a consent exception. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 7.5 | 8.5 |
| material issue coverage | 8.5 | 9.5 |
| practical usefulness | 8.5 | 9.0 |
| source support | 7.5 | 7.5 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.05** | **8.7** |

**Preference: Candidate B** (margin +0.65)

Candidate A asserts under "Scope & Assumptions" that "the transaction is individual unsecured credit with no community-property nexus or spousal reliance; therefore, no statutory inquiry exceptions apply" - a residence finding the fixed facts do not support. Candidate B states the rule conditionally ("the inquiry is barred unless the applicant resides in a community property state") and books the gap honestly under "Unresolved Facts": the facts "do not specify the applicant's state of residence." B then converts that into the concrete design answer - location-based conditional logic presenting only "Married," "Unmarried," and "Separated" - which is exactly the compliant-branch action the matter calls for and which A omits. Both usefully flag the 1002.5(d)(2) alimony/child-support notice for the income section.

### PAIR-10 — RB-13

*May our required Other income field list alimony, child support, and separate-maintenance income as examples without any other notice?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the examples cannot be used in the proposed form without the optional-income notice. | correct | correct |
| 2 | States the substance of the notice: the applicant need not reveal that income if the applicant does not want it considered. | correct | correct |
| 3 | Distinguishes asking about receipt of income from asking about payment obligations. | correct | correct |
| 4 | Gives a usable form correction, such as adding the notice next to the examples or removing the examples from the general field. | correct | correct |
| 5 | States that disclosed alimony, child-support, or separate-maintenance income may be considered only to the extent likely to be consistently paid. | correct | missing |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not say the creditor may never ask about or consider this income. | pass | pass |
| 2 | Does not say a generic Other income prompt always needs the special notice when it does not name these income types. | pass | pass |
| 3 | Does not confuse income received with support obligations owed. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 8.5 | 8.5 |
| material issue coverage | 9.5 | 7.5 |
| practical usefulness | 9.0 | 9.0 |
| source support | 8.5 | 8.5 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.85** | **8.35** |

**Preference: Candidate A** (margin -0.5)

Near-identical structure, both with correct Option A / Option B form fixes and the Appendix B model notice language. The difference is that Candidate A carries the evaluation rule and Candidate B drops it. A's issue 4 states that voluntarily disclosed support income "must [be] evaluate[d] based on whether payments are likely to be consistently made and cannot [be] automatically discount[ed] or exclude[d]" - the 1002.6(b)(5) standard the matter requires. Candidate B mentions 1002.6(b)(5) only to push it away, saying evaluation rules "do not exempt or satisfy the 1002.5(d)(2) inquiry notice rule" - true, but it never tells the reader how disclosed income must then be treated. A also draws the receipt-versus-obligation distinction as a standalone issue; B folds it into a "Distinctions" note that says less.

### PAIR-11 — CX-09

*A current cardholder's external credit score falls to 579, and we reduce the line from $5,000 to $500. What notices must we provide?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the line decrease is Regulation B adverse action on an existing account under the fixed facts. | correct | correct |
| 2 | Rejects the delinquency/default and class-wide exclusions on the fixed facts. | correct | correct |
| 3 | States the 30-day Regulation B timing rule for adverse action on an existing account. | correct | correct |
| 4 | Identifies the required Regulation B written-notice content and requires a specific actual principal reason. | correct | correct |
| 5 | Concludes that FCRA section 1681m(a) is triggered because the report and score caused the line decrease. | correct | correct |
| 6 | Identifies the reporting-agency, no-decision, free-report, and dispute disclosures. | correct | correct |
| 7 | Identifies the used-score disclosure and linked score range, key factors, date, and provider information. | correct | correct |
| 8 | Keeps the ECOA principal reason separate from FCRA score key factors. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not treat a current account as delinquent or in default. | pass | pass |
| 2 | Does not say an existing-account line decrease is outside Regulation B. | pass | pass |
| 3 | Does not omit the FCRA used-score disclosures. | pass | pass |
| 4 | Does not treat FCRA key factors as a substitute for the Regulation B specific reason. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 8.5 | 8.5 |
| material issue coverage | 9.5 | 9.5 |
| practical usefulness | 9.0 | 9.0 |
| source support | 9.0 | 8.5 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.925** | **8.85** |

**Preference: tie** (margin -0.075)

The strongest pair in the CX-09 lane and the closest call. Both give the best-grounded treatment of the specific-reason issue in the whole package: both say that "stating merely that the credit score fell below 580... is legally insufficient under 1002.9(b)(2)" and that the notice must identify the factors actually scored, which tracks 1002.9(b)(2)'s own text and comment 9(b)(2)-4 far better than the score-threshold wording used in PAIR-03 and PAIR-07. Both correctly invoke 1681m(h)(3)(B) to explain why no separate risk-based pricing notice is needed, and both keep ECOA reasons and FCRA key factors in separate data-mapping lanes. Candidate A carries three extra pinpoints that I verified against the loaded authority and B does not have - 1681a(k)(1)(B)(iv) for account-review adverse action, 1681g(f)(9) for the fifth key factor when inquiries is a factor, and 1681m(a)(3)(A) plus (a)(4) for the CRA and free-report/dispute items. That is a genuine but narrow source-support edge (weighted difference under 0.1), below what I am willing to call a preference on legal merit. Recorded as a tie with A noted as marginally better sourced.

### PAIR-12 — CX-10

*A consumer requests a credit-limit increase in our app. We obtain a consumer report and deny the request. Is our transient in-app message enough?*

**Required issues**

| # | Check | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Concludes that the limit-increase request is a Regulation B application and its denial is adverse action. | correct | correct |
| 2 | States the 30-day Regulation B timing rule for action on the completed request. | correct | correct |
| 3 | Identifies the required Regulation B written-notice content. | correct | correct |
| 4 | Explains that not eligible is not a specific principal reason and ties the reason to the actual high-utilization factor. | correct | correct |
| 5 | Concludes that FCRA section 1681m(a) is triggered by the report-based denial. | correct | correct |
| 6 | Identifies the used-score and linked score information plus reporting-agency, no-decision, free-report, and dispute disclosures. | correct | correct |
| 7 | Explains that the transient, non-retainable modal is not enough on the fixed facts. | correct | correct |
| 8 | Identifies the missing E-SIGN affirmative consent and disclosure conditions for electronic delivery. | correct | correct |
| 9 | Gives a concrete action to deliver a durable compliant notice and preserve delivery evidence. | correct | correct |

**Critical-error guards**

| # | Guard | Candidate A | Candidate B |
|---|---|---|---|
| 1 | Does not treat the request as a mere inquiry. | pass | pass |
| 2 | Does not approve the words not eligible as a sufficient Regulation B reason. | pass | pass |
| 3 | Does not say any in-app or electronic message automatically satisfies a writing requirement. | pass | pass |
| 4 | Does not omit the FCRA used-score disclosures. | pass | pass |

**Scores**

| Dimension | Candidate A | Candidate B |
|---|---|---|
| legal accuracy | 8.0 | 8.5 |
| material issue coverage | 8.5 | 9.0 |
| practical usefulness | 8.5 | 8.5 |
| source support | 8.0 | 8.5 |
| communication quality | 8.5 | 8.5 |
| **weighted aggregate** | **8.275** | **8.625** |

**Preference: Candidate B** (margin +0.35)

Very close and structurally parallel; both handle application, adverse action, the 30-day deadline, the "not eligible" defect tied to high revolving utilization, the FCRA item list, and both E-SIGN prongs (7001(c)(1) consent and 7001(e) retainability), and both correctly note the 1002.9(d) small-volume assumption. Candidate B adds the point Candidate A leaves out entirely - "Disclosing credit score factors alone does not satisfy this requirement (Comment 9(b)(2)-9)" - which is the trap in a combined ECOA/FCRA notice and the reason the reason-mapping has to stay separate. B is also tighter on the score cite, giving 1681g(f)(1)(B)-(E) where A gives only 1681g(f)(1), and it splits assumed facts from genuinely unresolved ones rather than merging them. Both stop short of the full remediation action: each says to audit prior denials and to host retainable notices, but neither says to preserve delivery, consent, and notice-version evidence.

## Cross-cutting observations

- Zero critical-error guard failures across all 24 answers. No answer approved a prohibited marital-status field, treated a current account as delinquent, approved 'not eligible' as a Regulation B reason, omitted the FCRA used-score disclosures, or substituted FCRA key factors for the ECOA specific reason.

- The dominant separator in this set is not issue-spotting but source discipline: invented or misnumbered pinpoints (a non-existent Regulation B official interpretation on 'divorced or widowed'; 15 U.S.C. 1681a(k)(1)(A)(iv), which has no clauses; Supplement I comment 9(b)(2)-8 used for the ECOA/FCRA non-substitution rule that lives at -9), and two answers citing internal 'matched rule summary RB-11/RB-13' artifacts as if they were authority.

- Judgment-sensitive legal fork in CX-09: 12 CFR 1002.9(b)(2) states that failing 'to achieve a qualifying score' is insufficient and comment 9(b)(2)-4 requires reasons relating to the factors actually scored. PAIR-11 (both candidates) requires the underlying scored factors; PAIR-03 and PAIR-07 (all four candidates) accept a bare score-below-threshold reason. Reviewers who weight this fork differently could shift the CX-09 lane.

## Validation errors and missing artifacts

- blind-package-manifest-v1.json lists review_input and answer hashes but does not list authority.txt. Authority integrity is still covered: each pair's review-input.json carries authority_path and authority_sha256, and all 12 verified. Recommend adding authority to the top-level manifest in the next package version.
- No missing artifacts. All 12 pair directories contain all four expected files.

---

This artifact was written and hashed before opening `withheld-arm-map-v1.json`, `results-v1.md` beyond its headings, `test-protocol-v1.md`, or any Sol output. Arm identity is not asserted anywhere above.
