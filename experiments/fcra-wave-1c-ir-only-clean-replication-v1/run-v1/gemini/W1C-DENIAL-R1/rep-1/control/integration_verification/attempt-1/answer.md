### trigger
- Completed application for a U.S. consumer-purpose, unsecured, closed-end personal loan received on July 1, followed by a denial decision on July 10 without a counteroffer (12 CFR § 1002.2(c)(1)(i); 15 U.S.C. § 1681a(k)(1)(A)–(B), 15 U.S.C. § 1681a(k)(1)(B)(iv)).
- The creditor obtained an Experian consumer report under a permissible credit extension purpose (15 U.S.C. § 1681b(a), 15 U.S.C. § 1681b(a)(3)(A)) and used information from the report and one numerical Experian credit score in making the denial decision (15 U.S.C. § 1681m(a)(1)–(2)).

### result
- The creditor must provide a written adverse action notice containing the required disclosures under Regulation B (12 CFR § 1002.9(a)(1)(i), (a)(2)) and FCRA Section 615(a) (15 U.S.C. § 1681m(a)(1)–(4)).
- Regulation B and FCRA disclosures may appear together in a single combined document (12 CFR Part 1002, Supplement I, comment 9(b)(2)-9; 12 CFR Part 1002, Appendix C, Sample Forms C-1 through C-5).
- The statement of principal denial reasons under Regulation B must specifically relate to and accurately describe the factors actually considered in the decision: (1) deposit-account history showing four overdrafts in six months, and (2) verified debt-to-income ratio of 48% (12 CFR § 1002.9(b)(2); Supplement I, comments 9(b)(2)-1, 9(b)(2)-2, 9(b)(2)-6, 9(b)(2)-7).
- The FCRA credit score disclosure block must separately provide the numerical Experian credit score and its distinct key factors. Disclosing or substituting credit score key factors in place of the factors actually considered in the denial decision is expressly prohibited under Regulation B (12 CFR § 1002.9(b)(2); Supplement I, comment 9(b)(2)-9).

### timing
- Under Regulation B (12 CFR § 1002.9(a)(1)(i); Supplement I, comment 9(a)(1)-1), notification of adverse action must be given within 30 days after receiving a completed application. Because the completed application was received on July 1, the notice deadline is July 31.
- FCRA Section 615(a) requires notice upon taking adverse action based in whole or in part on a consumer report (15 U.S.C. § 1681m(a)); providing the combined notice by the July 31 Regulation B deadline satisfies both timing frameworks.

### content
1. **Combined Document Permission (12 CFR Part 1002, Supplement I, comment 9(b)(2)-9; Appendix C):**
   - Regulation B and FCRA adverse action disclosures may be combined into a single written or electronic document.
2. **Regulation B Disclosures (12 CFR § 1002.9(a)(2), (b)):**
   - Statement of the action taken (credit denial).
   - Name and address of the creditor.
   - ECOA nondiscrimination notice substantially similar to the text in 12 CFR § 1002.9(b)(1).
   - Name and address of the Federal agency that administers compliance with respect to the creditor (12 CFR § 1002.9(a)(2), (b)(1)).
   - Either:
     - (a) A statement of specific reasons for the action taken (specifically: four overdrafts in six months and 48% debt-to-income ratio) (12 CFR § 1002.9(a)(2)(i), (b)(2)); or
     - (b) A disclosure of the applicant's right to a statement of specific reasons within 30 days if requested within 60 days of the creditor's notification, including the name, address, and telephone number of the person or office from which the statement of reasons can be obtained, and the right to have reasons confirmed in writing within 30 days of receiving a written request if provided orally (12 CFR § 1002.9(a)(2)(ii)).
3. **FCRA Section 615(a) Disclosures (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice that adverse action was taken based in whole or in part on information contained in a consumer report.
   - Name, address, and telephone number (including a toll-free telephone number if maintaining files nationwide) of the consumer reporting agency that furnished the report (Experian).
   - Statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right to obtain a free copy of a consumer report from Experian under 15 U.S.C. § 1681j within a 60-day period.
   - Notice of the consumer's right to dispute with Experian under 15 U.S.C. § 1681i the accuracy or completeness of any information in the report.
4. **FCRA Numerical Credit Score Disclosure Block (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), (2)):**
   - Provided in written or electronic form.
   - Numerical Experian credit score used in taking the adverse action.
   - Range of possible credit scores under the model used.
   - Date on which the credit score was created.
   - Name of the entity that provided the credit score or credit file (Experian).
   - All key factors that adversely affected the credit score in the model used, listed in order of importance based on their effect on the score, including the enquiries factor as the 5th factor.
5. **Strict Reason Separation (12 CFR § 1002.9(b)(2); Supplement I, comment 9(b)(2)-9; 15 U.S.C. § 1681g(f)(2)(B)):**
   - Creditor actual principal denial reasons (four overdrafts in six months, 48% DTI) and scoring model key factors must remain in separate, distinct, and clearly labeled data fields/sections.

### exceptions
- **Incomplete / Counteroffer Exceptions:** None apply under Regulation B. The application is complete, not an unaccepted counteroffer, not an existing account, not business credit, and not subject to incomplete application notice procedures under 12 CFR § 1002.9(c).
- **Score Factor Numerical Limitation Exception (15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9); Supplement I, comment 9(b)(2)-9):** Key factors are generally capped at no more than 4; however, because the number of enquiries adversely affected the score as the 5th factor, it must be included in the disclosure as the 5th factor without regard to the numerical limitation.

### controls
- **Permissible Purpose Verification:** Prior to report access, identify and record the consumer, product, application, and listed credit transaction extension purpose (15 U.S.C. § 1681b(a)(3)(A)).
- **Reason Mapping & Pipeline Integrity:** Verify and log that the adverse action reason pipeline outputs the actual factors considered in the decision (four overdrafts in six months and 48% DTI) rather than substituting scoring model key factors or generic policy descriptions (12 CFR § 1002.9(b)(2); Supplement I, comment 9(b)(2)-9).
- **Score Payload Logging:** Log the complete Experian credit score payload (numerical score, model score range, score creation date, provider name, ranked key factors, and verification that enquiries is included as the 5th factor).
- **Reason Separation Control:** Maintain two separate labeled data fields: creditor actual principal denial reasons and score key factors.
- **Notice Rendering & Delivery Tracking:** Retain an immutable copy of the rendered combined notice, delivery channel, and delivery timestamps.
- **Record Retention:** Under 12 CFR § 1002.12(b)(1), retain for at least 25 months after notifying the applicant of action taken: the application, all written or recorded evaluation information (deposit account records, verified DTI, and credit report/score data), a copy of the notification of action taken and statement of specific reasons (or notation/memorandum if oral), and any written applicant statement alleging a violation.

### unresolved_facts
- The specific name and address of the Federal compliance administration agency applicable to the creditor (12 CFR § 1002.9(a)(2), (b)(1)).
- The exact contact details (full address and toll-free telephone number) for Experian (15 U.S.C. § 1681m(a)(1)(B)).
- The exact numerical credit score, model score range, score creation date, and exact text descriptions of the top 4 score key factors from Experian (15 U.S.C. § 1681g(f)(1)).
- The selected delivery mechanism (written postal mail vs. electronic delivery under E-SIGN) and delivery records.

### authority_ids
- 12 CFR § 1002.2(c)(1)(i)
- 12 CFR § 1002.9(a)(1)(i)
- 12 CFR § 1002.9(a)(2)
- 12 CFR § 1002.9(a)(2)(i)
- 12 CFR § 1002.9(a)(2)(ii)
- 12 CFR § 1002.9(b)(1)
- 12 CFR § 1002.9(b)(2)
- 12 CFR Part 1002, Supplement I, Paragraph 9(a)(1), Comment 1
- 12 CFR Part 1002, Supplement I, Paragraph 9(b)(1), Comment 1
- 12 CFR Part 1002, Supplement I, Paragraph 9(b)(2), Comments 1, 2, 6, 7, 9
- 12 CFR Part 1002, Appendix C (Sample Forms C-1 through C-5)
- 12 CFR § 1002.12(b)(1)
- 15 U.S.C. § 1681a(k)(1)(A)–(B)
- 15 U.S.C. § 1681a(k)(1)(B)(iv)
- 15 U.S.C. § 1681b(a)
- 15 U.S.C. § 1681b(a)(3)(A)
- 15 U.S.C. § 1681g(f)(1)(B)–(E)
- 15 U.S.C. § 1681g(f)(2)(A)
- 15 U.S.C. § 1681g(f)(2)(B)
- 15 U.S.C. § 1681g(f)(9)
- 15 U.S.C. § 1681i
- 15 U.S.C. § 1681j
- 15 U.S.C. § 1681m(a)(1)
- 15 U.S.C. § 1681m(a)(2)
- 15 U.S.C. § 1681m(a)(3)
- 15 U.S.C. § 1681m(a)(4)

### handoffs
- `e_sign_regime`: Handoff for E-SIGN Act consent and electronic disclosure compliance verification if notices are delivered electronically.
- `state_law_counsel`: Handoff for review of any applicable state-specific credit reporting or adverse action notice requirements.