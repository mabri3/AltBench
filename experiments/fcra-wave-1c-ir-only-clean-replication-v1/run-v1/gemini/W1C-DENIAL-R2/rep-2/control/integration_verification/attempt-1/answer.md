# trigger
- **Regulation B:** A completed consumer application for an unsecured, closed-end personal loan was received on July 1 and denied by the creditor on July 10 based on internal deposit-account data (four overdrafts in six months) and a verified 48 percent debt-to-income ratio. Under 12 C.F.R. § 1002.2(c)(1)(i), this refusal to grant credit constitutes an adverse action requiring notice under 12 C.F.R. § 1002.9(a)(1)(i).
- **FCRA:** The creditor had a permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer and involving the extension of credit on a completed personal loan application (15 U.S.C. § 1681b(a), § 1681b(a)(3)(A)). Denying the consumer's completed credit application is an adverse action under 15 U.S.C. § 1681a(k)(1)(A) and § 1681a(k)(1)(B)(iv). The adverse action was based in whole or in part on information in the Experian consumer report, and the creditor used a numerical credit score in taking the adverse action (15 U.S.C. § 1681m(a)(1)-(2)).

# result
The creditor must provide a written Adverse Action Notice containing both Regulation B disclosures (12 C.F.R. § 1002.9) and FCRA adverse action and credit score disclosures (15 U.S.C. § 1681m(a)). The notice must disclose the creditor's actual principal reasons for the denial (four overdrafts in six months and 48 percent debt-to-income ratio) rather than score key factors, vendor names, or internal policy statements. Under 12 C.F.R. Supplement I to Part 1002, Paragraph 9(b)(2)-9 and Appendix C (Sample Forms C-1 through C-5), these disclosures may be combined into a single integrated document, provided that the creditor's actual principal denial reasons and the bureau credit score key factors are presented distinctly.

# timing
- **Regulation B Deadline:** Under 12 C.F.R. § 1002.9(a)(1)(i) and Official Interpretation 9(a)(1)-1, the creditor must notify the applicant of adverse action within 30 days after receiving the completed application. Because the application was completed on July 1, the adverse action notice must be sent no later than July 31.
- **FCRA Timing:** Under 15 U.S.C. § 1681m(a), notice is mandated when adverse action is taken based in whole or in part on a consumer report. When integrated into a single notice with Regulation B disclosures, delivery must occur on or before July 31.

# content
Pursuant to 12 C.F.R. § 1002.9(a)(2), § 1002.9(b), and 15 U.S.C. § 1681m(a), the integrated notice must contain:
1. **Statement of Action Taken:** A statement of the action taken (credit denial) (12 C.F.R. § 1002.9(a)(2); 15 U.S.C. § 1681m(a)(1)).
2. **Creditor Identification:** The name and address of the creditor (12 C.F.R. § 1002.9(a)(2)).
3. **ECOA Notice & Enforcement Agency:** The statutory Equal Credit Opportunity Act anti-discrimination notice (§ 1002.9(b)(1)) or substantially similar text, and the name and address of the designated federal agency that administers compliance with respect to the creditor under Appendix A to Part 1002 (§ 1002.9(a)(2), § 1002.9(b)(1)).
4. **Principal Denial Reasons:** Either:
   - A statement of specific principal reasons for the action taken (§ 1002.9(a)(2)(i), (b)(2)): specifically disclosing the four overdrafts in six months and the 48 percent debt-to-income ratio; or
   - A disclosure of the applicant's right to receive a statement of specific reasons within 30 days of a request submitted within 60 days of the creditor's notification, including the name, address, and telephone number of the person or office from which the statement can be obtained, and the right to have oral reasons confirmed in writing within 30 days of receiving a written confirmation request (§ 1002.9(a)(2)(ii)).
5. **CRA Identification & Disclaimers:** The name, address, and telephone number (including toll-free telephone number) of Experian, along with a statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken (15 U.S.C. § 1681m(a)(3)).
6. **Consumer Report Rights:** Notice of the consumer's right to obtain a free copy of their consumer report from Experian within 60 days under 15 U.S.C. § 1681j, and the right to dispute the accuracy or completeness of any information in the report with Experian under 15 U.S.C. § 1681i (15 U.S.C. § 1681m(a)(4)).
7. **Credit Score Disclosure Block:** Written or electronic disclosure of:
   - The numerical credit score used in taking the adverse action (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A));
   - The range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B));
   - The date on which the credit score was created (15 U.S.C. § 1681g(f)(1)(D));
   - The name of the person or entity that provided the credit score or credit file (Experian) (15 U.S.C. § 1681g(f)(1)(E)); and
   - All key factors that adversely affected the credit score in the model used, listed in the order of their importance based on their effect on the credit score, including enquiries as the 5th factor (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(2)(B), § 1681g(f)(9)).

# exceptions
- **Enquiries as 5th Key Factor:** While 15 U.S.C. § 1681g(f)(1)(C) generally caps disclosed key factors at four, 15 U.S.C. § 1681g(f)(9) creates an express exception requiring the number of enquiries to be included without regard to numerical limitation whenever it is a key factor adversely affecting the score. Because enquiries ranked as the fifth factor, all five key factors (the top four factors plus enquiries as the fifth) must be disclosed in the score block.
- **Separation of Actual Reasons from Score Factors:** Under 12 C.F.R. Supplement I to Part 1002, Paragraph 9(b)(2)-9, disclosing score key factors or that a consumer report was obtained does not satisfy the Regulation B requirement to disclose actual principal reasons for adverse action. Credit score key factors represent reasons adversely affecting the bureau score; they are not the creditor's internal underwriting reasons and must remain strictly separate from, and never substituted for, the creditor's actual principal denial reasons (four overdrafts in six months, 48% DTI).
- **Transaction Exceptions:** No counteroffer was made, accepted, or used (12 C.F.R. § 1002.2(c)(1)(i), § 1002.9(a)(1)(iv)), no incomplete application notice procedure was initiated under § 1002.9(c), and no business credit rules apply.

# controls
1. **Data Field & Template Separation:** Maintain separate, dedicated data fields in notification systems and document templates for (1) ECOA actual principal denial reasons and (2) FCRA bureau credit score key factors to ensure no crossover, mixing, or substitution.
2. **Score Factor Ordering & Enquiries Logic:** Configure notice generation logic to list score key factors in order of importance and automatically include the 5th factor when enquiries is identified as an adverse key factor under 15 U.S.C. § 1681g(f)(9).
3. **Combined Document Formatting:** If using a single integrated notice (permitted under Comment 9(b)(2)-9 and Appendix C Sample Forms C-1 through C-5), verify that both ECOA and FCRA disclosures are complete, distinct, and clearly labeled.
4. **Audit Logging & Record Retention:** Prior to release, the product system must log and retain for at least 25 months under 12 C.F.R. § 1002.12(b)(1): the application, permissible purpose verification and link, internal evaluation data (deposit-account overdraft history, verified DTI), Experian consumer report and score payload, score creation date, model score range, factor rankings, rendered notice content, and delivery timestamp.

# unresolved_facts
- Exact name and address of the creditor's designated federal compliance agency under Appendix A to Part 1002.
- Whether the creditor elects to provide specific principal reasons directly on the notice (§ 1002.9(a)(2)(i)) or utilize the two-step right-to-request option (§ 1002.9(a)(2)(ii)).
- Experian's exact street address and toll-free telephone number.
- The exact numerical credit score value, model score range, score creation date, and text descriptions of the top 4 score key factors.
- Notice delivery method (written mail vs. electronic under applicable E-SIGN standards) and confirmation of whether the disclosures will be combined into a single integrated document.

# authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)
- 12 C.F.R. § 1002.9(a)(2)(i)
- 12 C.F.R. § 1002.9(a)(2)(ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. Supplement I to Part 1002, Paragraph 9(a)(1)-1
- 12 C.F.R. Supplement I to Part 1002, Paragraph 9(b)(1)-1
- 12 C.F.R. Supplement I to Part 1002, Paragraphs 9(b)(2)-1 through 9(b)(2)-9
- 12 C.F.R. Part 1002, Appendix C (Sample Forms C-1 through C-5)
- 12 C.F.R. § 1002.12(b)(1)
- A1 (15 U.S.C. § 1681a(k)(1)(A)-(B))
- A2 (15 U.S.C. § 1681a(k)(1)(B)(iv))
- A3 (15 U.S.C. § 1681m(a)(1))
- A4 (15 U.S.C. § 1681m(a)(2))
- A5 (15 U.S.C. § 1681m(a)(3))
- A6 (15 U.S.C. § 1681m(a)(4))
- A7 (15 U.S.C. § 1681g(f)(1)(B)-(E))
- A8 (15 U.S.C. § 1681g(f)(2)(A))
- A9 (15 U.S.C. § 1681g(f)(2)(B))
- A10 (15 U.S.C. § 1681g(f)(9))
- A24 (15 U.S.C. § 1681b(a))
- A25 (15 U.S.C. § 1681b(a)(3)(A))

# handoffs
- `state_law`: Handoff to state consumer credit counsel for any applicable state-specific adverse action, credit score disclosure, or timing mandates.