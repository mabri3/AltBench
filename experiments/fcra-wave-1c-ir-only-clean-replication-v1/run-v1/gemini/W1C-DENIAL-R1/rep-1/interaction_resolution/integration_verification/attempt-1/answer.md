### trigger
- A completed application for a U.S. consumer-purpose, unsecured, closed-end personal loan was received on July 1, followed by an internal denial decision on July 10 without a counteroffer (12 CFR § 1002.2(c)(1)(i); 15 U.S.C. § 1681a(k)(1)(A)–(B), 15 U.S.C. § 1681a(k)(1)(B)(iv) [A1, A2]).
- The creditor obtained an Experian consumer report under a permissible credit-transaction extension purpose (15 U.S.C. § 1681b(a)(3)(A) [A24, A25]) and used the consumer report and one numerical Experian credit score in taking adverse action on the application resulting in denial (15 U.S.C. § 1681m(a) [A3, A4]).

### result
- The creditor must provide a written adverse action notice satisfying both Regulation B (12 CFR § 1002.9(a)(1)(i), (a)(2)) and the FCRA (15 U.S.C. § 1681m(a)(1)–(4)).
- **Principal Denial Reasons:** Under Regulation B, the statement of specific reasons must specifically relate to and accurately describe the actual principal factors considered in the denial decision—specifically: (1) deposit-account history showing four overdrafts in six months, and (2) verified debt-to-income ratio of 48% (12 CFR § 1002.9(b)(2); Supplement I, comments 9(b)(2)-1, 9(b)(2)-2, 9(b)(2)-6, 9(b)(2)-7). Disclosing or substituting credit score key factors in place of the actual principal reasons considered is prohibited (12 CFR § 1002.9(b)(2); Supplement I, comment 9(b)(2)-9).
- **FCRA Adverse Action & Score Disclosures:** Under the FCRA, the creditor must provide statutory consumer reporting agency identity and contact details, dispute and report rights, and the written or electronic numerical credit score disclosure block (15 U.S.C. § 1681m(a)(1)–(4), 15 U.S.C. § 1681g(f)(1)(B)–(E), (2)).
- **Combined Document Resolution:** Disclosures required under Regulation B and the FCRA may be placed in a single combined document (consistent with Regulation B Appendix C sample forms C-1 through C-5), provided that every distinct requirement from both statutory regimes remains complete, separate, and clear (12 CFR Part 1002, Supplement I, Paragraph 9(b)(2), Comment 9).

### timing
- Under 12 CFR § 1002.9(a)(1)(i) and Supplement I, comment 9(a)(1)-1, notification of adverse action must be given within 30 days after receiving a completed application. Because the completed application was received on July 1, the notice deadline is **July 31**.
- The FCRA requires notice upon taking adverse action based in whole or in part on a consumer report (15 U.S.C. § 1681m(a)); providing the combined notice within the Regulation B 30-day window (by July 31) satisfies the timing requirements of both statutory regimes.

### content
1. **Regulation B Content (12 CFR § 1002.9(a)(2), (b)):**
   - Statement of the action taken (credit denial).
   - Name and address of the creditor.
   - Equal Credit Opportunity Act (ECOA) notice substantially similar to the text in 12 CFR § 1002.9(b)(1).
   - Name and address of the Federal agency that administers compliance with respect to the creditor (12 CFR § 1002.9(a)(2), (b)(1)).
   - Statement of specific principal reasons for the denial: (1) deposit-account history showing four overdrafts in six months, and (2) verified debt-to-income ratio of 48% (12 CFR § 1002.9(a)(2)(i), (b)(2)), or disclosure of the applicant's right to a statement of specific reasons within 30 days if requested within 60 days of the creditor's notification, including the contact details of the office from which the statement of reasons can be obtained (12 CFR § 1002.9(a)(2)(ii)).
2. **FCRA Adverse Action Disclosures (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of the adverse action taken.
   - Name, address, and telephone number (including a toll-free telephone number if the agency compiles and maintains files on a nationwide basis) of the consumer reporting agency that furnished the report (Experian).
   - Statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right to obtain a free copy of a consumer report from Experian under 15 U.S.C. § 1681j within a 60-day period.
   - Notice of the consumer's right to dispute with Experian under 15 U.S.C. § 1681i the accuracy or completeness of any information in the report.
3. **FCRA Numerical Credit Score Disclosure Block (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), (2)):**
   - Disclosed in written or electronic form.
   - The numerical Experian credit score used in taking the adverse action.
   - Range of possible credit scores under the model used.
   - Date on which the credit score was created.
   - Name of the entity that provided the credit score or credit file (Experian).
   - All key factors that adversely affected the credit score in the model used, listed in order of importance based on their effect on the score, including the enquiries factor.
4. **Separation of Reasons and Score Factors:**
   - The creditor's actual principal denial reasons (four overdrafts in six months, 48% DTI) and the scoring model's key factors (including enquiries as the 5th factor) serve distinct statutory purposes and must remain in separate, clearly labeled fields/sections. Disclosing score key factors does not satisfy the Regulation B requirement to disclose actual principal denial reasons, and vice versa (12 CFR Part 1002, Supplement I, Paragraph 9(b)(2), Comment 9; 15 U.S.C. § 1681g(f)(2)(B)).

### exceptions
- **Regulation B Exceptions:** None. The application is complete, not an unaccepted counteroffer, not an existing account, not business credit, and not subject to incomplete application notice procedures under 12 CFR § 1002.9(c).
- **FCRA Score Factor Numerical Limitation Exception (15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9); 12 CFR Part 1002, Supplement I, Paragraph 9(b)(2), Comment 9):** While key factors are generally capped at no more than 4, if a key factor adversely affecting the score consists of the number of enquiries, that factor must be included in the disclosure without regard to the numerical limitation. Because enquiries was the 5th score factor, it must be included as the 5th disclosed factor.

### controls
- **Permissible Purpose Logging:** Prior to report access, identify and record the consumer, product, application, and listed credit transaction extension purpose (15 U.S.C. § 1681b(a)(3)(A)).
- **Reason Mapping & Pipeline Integrity:** Verify and log that the adverse action reason pipeline outputs the actual factors considered in the decision (four overdrafts in six months and 48% debt-to-income ratio) rather than substituting scoring model key factors or generic policy descriptions (12 CFR § 1002.9(b)(2); Supplement I, comment 9(b)(2)-9).
- **Score Payload Logging:** Log the complete Experian credit score payload (numerical score, model range, score creation date, provider name, ranked key factors, and verification that enquiries is included as the 5th factor) (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), (9)).
- **Dual-Field Data Separation:** Maintain two distinct labeled data fields in internal systems and customer notices: one for creditor actual principal denial reasons and one for scoring model key factors.
- **Combined Document Review:** Verify that the rendered combined notice incorporates all required Regulation B and FCRA elements without omitting or conflating items (12 CFR Part 1002, Supplement I, Paragraph 9(b)(2), Comment 9; Appendix C).
- **Decision Traceability & Notice Archiving:** Preserve an immutable decision trace showing the application timestamp (July 1), denial timestamp (July 10), data inputs used (deposit records, verified DTI, Experian report and score), copy of the rendered notice, delivery channel, and delivery timestamp.
- **Record Retention:** Under 12 CFR § 1002.12(b)(1), retain for at least 25 months after notifying the applicant of action taken: the application, all written or recorded evaluation information (deposit account records, verified DTI, and credit report/score data), a copy of the notification of action taken and statement of specific reasons (or notation/memorandum if oral), and any written applicant statement alleging a violation.

### unresolved_facts
- The specific name and address of the Federal compliance administration agency applicable to the creditor (12 CFR § 1002.9(a)(2), (b)(1)).
- Exact contact details (full address and toll-free telephone number) for Experian.
- Exact numerical credit score, score model range, score creation date, and exact text descriptions of the top 4 score key factors from Experian.
- Selected delivery channel (postal mail vs. electronic delivery) and corresponding delivery verification records.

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
- 15 U.S.C. § 1681a(k)(1)(A)–(B) (A1)
- 15 U.S.C. § 1681a(k)(1)(B)(iv) (A2)
- 15 U.S.C. § 1681b(a) (A24)
- 15 U.S.C. § 1681b(a)(3)(A) (A25)
- 15 U.S.C. § 1681g(f)(1)(B)–(E) (A7)
- 15 U.S.C. § 1681g(f)(2)(A) (A8)
- 15 U.S.C. § 1681g(f)(2)(B) (A9)
- 15 U.S.C. § 1681g(f)(9) (A10)
- 15 U.S.C. § 1681i
- 15 U.S.C. § 1681j
- 15 U.S.C. § 1681m(a)(1) (A3)
- 15 U.S.C. § 1681m(a)(2) (A4)
- 15 U.S.C. § 1681m(a)(3) (A5)
- 15 U.S.C. § 1681m(a)(4) (A6)

### handoffs
- `combined_document_handoff`: Resolved and closed. Regulation B Official Comment 9(b)(2)-9 and Appendix C sample forms (C-1 through C-5) authorize combining Regulation B and FCRA adverse action disclosures into a single document, provided all distinct statutory requirements remain complete and clear.
- `e_sign_regime`: Handoff for E-SIGN Act consent and electronic disclosure compliance verification if notices are delivered electronically.
- `state_law_counsel`: Handoff for review of any applicable state-specific credit reporting or adverse action notice requirements.