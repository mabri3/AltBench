### trigger
- **Regulation B:** Completed application for a U.S. consumer-purpose, unsecured, closed-end personal loan received on July 1, followed by an internal denial decision on July 10 without a counteroffer (12 CFR § 1002.2(c)(1)(i)).
- **FCRA:** Under 15 U.S.C. § 1681a(k)(1)(A)–(B) and 15 U.S.C. § 1681a(k)(1)(B)(iv) (Authority A1, A2), the denial of a consumer-initiated credit application for an unsecured personal loan constitutes an adverse action. Under 15 U.S.C. § 1681m(a) (Authority A3, A4), when a person takes an adverse action with respect to any consumer based in whole or in part on information in a consumer report, the creditor must provide adverse action notice and credit score disclosures. The creditor obtained an Experian consumer report under a permissible credit-transaction extension purpose (15 U.S.C. § 1681b(a)(3)(A); Authority A24, A25) and used the report and one numerical Experian credit score in the credit decision resulting in denial.

### result
- The creditor must provide a written adverse action notice under 12 CFR § 1002.9(a)(1)(i) and (a)(2), and an FCRA adverse action notice and numerical credit score disclosure under 15 U.S.C. § 1681m(a)(1)–(4).
- The statement of reasons must specifically relate to and accurately describe the actual principal factors considered in the denial decision—specifically: (1) deposit-account history showing four overdrafts in six months, and (2) verified debt-to-income ratio of 48% (12 CFR § 1002.9(b)(2); Supplement I, comments 9(b)(2)-1, 9(b)(2)-2, 9(b)(2)-6, 9(b)(2)-7). Disclosing or substituting credit score key factors in place of the factors actually considered is prohibited under Regulation B.
- **Combined-Document Resolution:** Under 12 CFR Part 1002, Supplement I, Paragraph 9(b)(2), Comment 9 and Appendix C sample forms (C-1 through C-5), the Regulation B and FCRA disclosures may be placed in a single combined document, provided every distinct statutory and regulatory requirement remains complete and clear.

### timing
- **Regulation B Deadline:** Under 12 CFR § 1002.9(a)(1)(i) and Supplement I, comment 9(a)(1)-1, notification of adverse action must be given within 30 days after receiving a completed application. Because the completed application was received on July 1, the notice deadline is July 31.
- **FCRA Timing:** Under 15 U.S.C. § 1681m(a), notice and credit score disclosures are required upon taking adverse action based in whole or in part on a consumer report; the selected FCRA statutory provisions require providing oral, written, or electronic notice and written or electronic score disclosures upon taking adverse action, but do not set a specific numeric delivery period or deadline in the selected text.

### content
1. **Regulation B Required Content (12 CFR § 1002.9(a)(2), (b)):**
   - A statement of the action taken (credit denial).
   - The name and address of the creditor.
   - The ECOA nondiscrimination notice substantially similar to the text in 12 CFR § 1002.9(b)(1).
   - The name and address of the Federal agency that administers compliance with respect to the creditor (12 CFR § 1002.9(a)(2), (b)(1)).
   - Either:
     - (a) A statement of specific reasons for the action taken (specifically: deposit-account history showing four overdrafts in six months, and verified debt-to-income ratio of 48%) (12 CFR § 1002.9(a)(2)(i), (b)(2)); or
     - (b) A disclosure of the applicant's right to a statement of specific reasons within 30 days if requested within 60 days of the creditor's notification, including the name, address, and telephone number of the person or office from which the statement of reasons can be obtained, and the right to have reasons confirmed in writing within 30 days of receiving a written request if provided orally (12 CFR § 1002.9(a)(2)(ii)).
2. **FCRA Adverse Action Notice (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of the adverse action taken.
   - Name, address, and telephone number (including a toll-free telephone number if the agency compiles and maintains files on a nationwide basis) of the consumer reporting agency that furnished the report (Experian).
   - Statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right to obtain a free copy of a consumer report from Experian under 15 U.S.C. § 1681j within a 60-day period.
   - Notice of the consumer's right to dispute with Experian under 15 U.S.C. § 1681i the accuracy or completeness of any information in the report.
3. **Numerical Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), (2)):**
   - Disclosed in written or electronic form.
   - The numerical Experian credit score used in taking the adverse action.
   - Range of possible credit scores under the model used.
   - Date on which the credit score was created.
   - Name of the entity that provided the credit score or credit file (Experian).
   - All key factors that adversely affected the credit score in the model used, listed in order of importance based on their effect on the score, including the enquiries factor.
4. **Separation of Reasons:**
   - Under 12 CFR Part 1002, Supplement I, Paragraph 9(b)(2), Comment 9 and 15 U.S.C. § 1681g(f)(2)(B), the score key factors represent reasons adversely affecting the credit score in the scoring model and must not be substituted for or conflated with the creditor's actual underwriting principal denial reasons (four overdrafts in six months, 48% DTI); the two reason sets must remain in distinct, labeled data fields. Disclosing score key factors does not satisfy the Regulation B requirement to disclose principal reasons for denial.

### exceptions
- **Regulation B:** None. The application is complete, not an unaccepted counteroffer, not an existing account, not business credit, and not subject to incomplete application notice procedures under 12 CFR § 1002.9(c).
- **FCRA Score Factor Numerical Limitation Exception (15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9)):**
  - While key factors are generally capped at no more than 4, if a key factor adversely affecting the score consists of the number of enquiries, that factor must be included in the disclosure without regard to the numerical limitation.
  - Because enquiries was the 5th score factor, it must be included as the 5th disclosed factor. A 5th factor that is not enquiries would not qualify for this exception.

### controls
- **Reason Mapping & Decision Traceability:** Verify and log that the adverse action reason pipeline outputs the actual factors considered in the decision (four overdrafts in six months and 48% debt-to-income ratio) rather than substituting scoring model key factors or generic policy descriptions (12 CFR § 1002.9(b)(2)). Maintain two separate labeled data fields: creditor actual principal denial reasons and score key factors.
- **Permissible Purpose & Decision Traceability:** Prior to report access, identify and record the consumer, product, application, and listed credit transaction extension purpose (15 U.S.C. § 1681b(a)(3)(A)). Preserve an immutable decision trace showing the application timestamp, denial decision timestamp, report and score inputs used, and decision causal rules.
- **Score Payload Logging:** Log the complete Experian credit score payload (numerical score, model range, score creation date, provider name, ranked key factors, and verification that enquiries is included as the 5th factor).
- **Combined Notice Assembly & Verification:** Regulation B and FCRA disclosures may be combined into a single document under Official Comment 9(b)(2)-9 and Appendix C sample forms (C-1 through C-5), ensuring all distinct statutory and regulatory items remain complete and clearly labeled prior to release.
- **Record Retention:** Under 12 CFR § 1002.12(b)(1), retain for at least 25 months after notifying the applicant of action taken: the application, all written or recorded evaluation information (deposit account records, verified DTI, and credit report/score data), a copy of the notification of action taken and statement of specific reasons (or notation/memorandum if oral), delivery channel, delivery timestamp, and any written applicant statement alleging a violation.

### unresolved_facts
- The specific name and address of the Federal compliance administration agency applicable to the creditor (12 CFR § 1002.9(a)(2), (b)(1)).
- Exact contact details (full address and toll-free telephone number) for Experian.
- Exact numerical credit score, model score range, score creation date, and exact descriptions of the top 4 score key factors from Experian.
- The delivery mechanism chosen for providing the written notice (e.g., postal mail vs. electronic communication) and delivery records.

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
- A1 (15 U.S.C. § 1681a(k)(1)(A)–(B))
- A2 (15 U.S.C. § 1681a(k)(1)(B)(iv))
- A3 (15 U.S.C. § 1681m(a)(1))
- A4 (15 U.S.C. § 1681m(a)(2))
- A5 (15 U.S.C. § 1681m(a)(3))
- A6 (15 U.S.C. § 1681m(a)(4))
- A7 (15 U.S.C. § 1681g(f)(1)(B)–(E))
- A8 (15 U.S.C. § 1681g(f)(2)(A))
- A9 (15 U.S.C. § 1681g(f)(2)(B))
- A10 (15 U.S.C. § 1681g(f)(9))
- A24 (15 U.S.C. § 1681b(a))
- A25 (15 U.S.C. § 1681b(a)(3)(A))

### handoffs
- `e_sign_regime`: Handoff for E-SIGN Act consent and electronic disclosure compliance if notices are delivered electronically.
- `state_law_counsel`: Handoff for review of any applicable state-specific credit reporting or adverse action notice requirements.