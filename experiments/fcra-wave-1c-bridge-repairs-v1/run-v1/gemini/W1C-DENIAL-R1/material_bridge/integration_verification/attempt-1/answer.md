### trigger
- Completed application for a U.S. consumer-purpose, unsecured, closed-end personal loan received on July 1, followed by an internal denial decision on July 10 without a counteroffer (12 CFR § 1002.2(c)(1)(i); 15 U.S.C. § 1681a(k)(1)(A)–(B), 15 U.S.C. § 1681a(k)(1)(B)(iv) / Authority A1, A2).
- The creditor obtained an Experian consumer report under a permissible credit-transaction extension purpose (15 U.S.C. § 1681b(a)(3)(A); Authority A24, A25) and used the report and one numerical Experian credit score in the credit decision resulting in adverse action based in whole or in part on information in the consumer report (15 U.S.C. § 1681m(a); Authority A3, A4).

### result
- The creditor must provide a written Regulation B adverse action notice (12 CFR § 1002.9(a)(1)(i), (a)(2)) and an FCRA Section 615(a) adverse action notice with numerical credit score disclosures (15 U.S.C. § 1681m(a)(1)–(4)).
- **Combined Document Permitted:** Under 12 CFR Part 1002, Supplement I, Paragraph 9(b)(2), Comment 9 (and Appendix C Sample Forms C-1 through C-5), the required Regulation B and FCRA disclosures may appear in a single combined document, provided each distinct statutory requirement remains complete and clear.
- **Mandatory Separation of Denial Reasons and Score Factors:**
  - The Regulation B statement of reasons must specifically relate to and accurately describe the actual principal factors considered in the denial: (1) deposit-account history showing four overdrafts in six months, and (2) verified debt-to-income ratio of 48% (12 CFR § 1002.9(b)(2); Supplement I, comments 9(b)(2)-1, 9(b)(2)-2, 9(b)(2)-6, 9(b)(2)-7).
  - Disclosing or substituting FCRA credit score key factors in place of the actual principal denial reasons is prohibited and does not satisfy Regulation B (12 CFR Part 1002, Supp. I, Comment 9(b)(2)-9).
  - Score key factors represent reasons adversely affecting the credit score in the scoring model (15 U.S.C. § 1681g(f)(2)(B)) and must be maintained and disclosed in a separate, distinct labeled section from the actual principal denial reasons.

### timing
- Under Regulation B (12 CFR § 1002.9(a)(1)(i); Supplement I, Comment 9(a)(1)-1), notification must be provided within 30 days after receiving a completed application. Because the completed application was received on July 1, the notice deadline is July 31.
- FCRA Section 615(a) requires notice upon taking adverse action based in whole or in part on a consumer report (15 U.S.C. § 1681m(a)); for a single combined notice, the July 31 deadline governs delivery.

### content
1. **Regulation B Notice Content (12 CFR § 1002.9(a)(2), (b)):**
   - Statement of action taken (credit denial).
   - Name and address of the creditor.
   - ECOA nondiscrimination notice substantially similar to 12 CFR § 1002.9(b)(1).
   - Name and address of the Federal agency administering compliance for the creditor (12 CFR § 1002.9(a)(2), (b)(1)).
   - Either: (a) statement of specific principal reasons for denial (four overdrafts in six months and 48% DTI), or (b) disclosure of the applicant's right to receive a statement of specific reasons within 30 days of a request made within 60 days of notification, including contact details and oral confirmation rights.
2. **FCRA Adverse Action Disclosures (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of adverse action taken.
   - Name, address, and telephone number (including toll-free number for nationwide CRA) of the consumer reporting agency furnishing the report (Experian).
   - Statement that Experian did not make the decision to take adverse action and is unable to provide the specific reasons why adverse action was taken.
   - Notice of the consumer's right to obtain a free copy of the consumer report from Experian under 15 U.S.C. § 1681j within 60 days.
   - Notice of the consumer's right to dispute with Experian under 15 U.S.C. § 1681i the accuracy or completeness of any report information.
3. **FCRA Numerical Credit Score Disclosure Block (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), (2)):**
   - Disclosed in written or electronic form.
   - The numerical Experian credit score used in taking adverse action.
   - Range of possible credit scores under the model used.
   - Date on which the credit score was created.
   - Name of the entity providing the score or credit file (Experian).
   - All key factors that adversely affected the score in order of importance, including the enquiries factor.

### exceptions
- **Regulation B:** None. The application is complete, not an unaccepted counteroffer, not an existing account, not business credit, and not subject to incomplete application notice procedures (12 CFR § 1002.9(c)).
- **FCRA Score Factor Numerical Limitation Exception (15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9)):**
  - While score key factors are generally capped at no more than 4, if a key factor consists of the number of enquiries, that factor must be included without regard to the numerical cap.
  - Because enquiries was the 5th score factor, it must be included as the 5th disclosed factor.

### controls
1. **Permissible Purpose Verification:** Prior to report access, verify and log the consumer, product, application, and permissible purpose under 15 U.S.C. § 1681b(a)(3)(A).
2. **Decision Traceability & Reason Mapping:** Preserve an immutable decision trace logging application timestamp (July 1), denial decision timestamp (July 10), report and score data, and decision rules. Ensure the adverse action engine outputs actual principal reasons (four overdrafts in six months, 48% DTI) rather than scoring model factors (12 CFR § 1002.9(b)(2)).
3. **Score Payload Logging:** Log the complete Experian credit score payload (numerical score, score range, creation date, provider name, ranked key factors with enquiries verified as factor 5).
4. **Field Separation:** Maintain strict database and template separation between creditor actual principal denial reasons and score key factors.
5. **Notice Verification & Combined Document Controls:** Ensure single-document rendering contains all required Regulation B and FCRA elements without omitting required text; block release until both content sets pass review.
6. **Record Retention:** Retain application, written/recorded evaluation records (deposit account history, verified DTI, credit report/score), notice copy, and delivery records for at least 25 months under 12 CFR § 1002.12(b)(1).
7. **Delivery Logging:** Log rendered notice, delivery channel, and delivery timestamp.

### unresolved_facts
- Exact contact details (full address and toll-free telephone number) for Experian.
- Exact numerical credit score, model score range, score creation date, and exact text descriptions of the top 4 score key factors from Experian.
- Specific name and address of the Federal compliance administration agency applicable to the creditor (12 CFR § 1002.9(a)(2), (b)(1)).
- Delivery channel selected (written postal mail vs. electronic delivery) and verification of E-SIGN consent if delivered electronically.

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
- 12 CFR § 1002.12(b)(1)
- 15 U.S.C. § 1681a(k)(1)(A)–(B) (A1)
- 15 U.S.C. § 1681a(k)(1)(B)(iv) (A2)
- 15 U.S.C. § 1681m(a)(1) (A3)
- 15 U.S.C. § 1681m(a)(2) (A4)
- 15 U.S.C. § 1681m(a)(3) (A5)
- 15 U.S.C. § 1681m(a)(4) (A6)
- 15 U.S.C. § 1681g(f)(1)(B)–(E) (A7)
- 15 U.S.C. § 1681g(f)(2)(A) (A8)
- 15 U.S.C. § 1681g(f)(2)(B) (A9)
- 15 U.S.C. § 1681g(f)(9) (A10)
- 15 U.S.C. § 1681b(a) (A24)
- 15 U.S.C. § 1681b(a)(3)(A) (A25)

### handoffs
- `e_sign_regime`: Handoff for E-SIGN Act consent and electronic delivery compliance if notices are provided electronically.
- `state_law_counsel`: Handoff for review of any applicable state-specific credit reporting or adverse action notice requirements.
- `compliance_legal_review`: Final legal and compliance review of the rendered adverse action notice template (verifying Federal regulator details and separation of reasons/score factors) prior to production release.