### trigger
- **Permissible Purpose:** Under 15 U.S.C. § 1681b(a)(3)(A) (subject to 15 U.S.C. § 1681b(a)), the creditor had a permissible purpose to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer and involving the extension of credit pursuant to a completed loan application.
- **Adverse Action Trigger:** The consumer submitted a completed application for an unsecured, closed-end personal loan on July 1. On July 10, the creditor denied the application based on internal deposit account data (four overdrafts in six months) and a verified 48% debt-to-income (DTI) ratio, having also used an Experian consumer report and numerical credit score in taking the decision. This constitutes an adverse action under 12 C.F.R. § 1002.2(c)(1)(i), 15 U.S.C. § 1681a(k)(1)(A)–(B), 15 U.S.C. § 1681a(k)(1)(B)(iv), and 15 U.S.C. § 1681m(a) (adverse action based in whole or in part on information contained in a consumer report).

### result
The creditor must provide a written adverse action notice under Regulation B and an FCRA adverse action notice with credit score disclosure under 15 U.S.C. § 1681m(a).
- **Combined Document Resolution:** Pursuant to Official Comment 9(b)(2)-9 to Regulation B and Appendix C (Sample Forms C-1 through C-5), the Regulation B and FCRA disclosures may be integrated into a single combined document, provided that every distinct requirement of each regime remains complete, clear, and properly segregated.
- **Required Notice Elements:** The combined notice must contain the statement of action taken (credit denial), creditor identification, ECOA statutory nondiscrimination statement, administering Federal agency, statement of principal denial reasons (or right-to-request disclosure), complete Experian CRA identity and contact information, mandatory FCRA rights (60-day free report right and dispute rights), CRA non-involvement statement, and the complete numerical credit score disclosure including all 5 key score factors.
- **Separation of Reasons:** Credit score factors must not be substituted for or conflated with the actual principal reasons for denial.

### timing
- Under 12 C.F.R. § 1002.9(a)(1)(i) and Comment 9(a)(1)-1, notification of adverse action must be given within 30 days after receiving the completed application (application completed July 1; notice due on or before July 31).
- The internal denial decision on July 10 does not shorten or extend the statutory 30-day timeline measured from application completion.
- While 15 U.S.C. § 1681m(a) does not specify an independent numeric deadline, delivering the integrated notice within the Regulation B 30-day statutory window (by July 31) satisfies timing requirements.

### content
1. **Regulation B Disclosures (12 C.F.R. § 1002.9(a)(2), § 1002.9(b), and Comments 9(b)(1)-1, 9(b)(2)-1, -2, -6, -7, -9):**
   - Statement of action taken (denial of credit).
   - Name and address of the creditor.
   - ECOA notice: Standard nondiscrimination statement set forth in § 1002.9(b)(1) (or substantially similar language).
   - Federal enforcement agency: Name and address of the Federal agency administering compliance with respect to the creditor.
   - Statement of reasons: Either:
     - Specific principal reasons accurately describing the factors actually considered (§ 1002.9(a)(2)(i), § 1002.9(b)(2)), specifically the internal deposit account overdraft history (four overdrafts in six months) and the debt-to-income ratio (48% verified DTI); OR
     - Disclosure of the applicant's right to receive a statement of specific reasons within 30 days of a request made within 60 days of notification, including contact details of the office from which reasons can be obtained and oral-to-written confirmation rights (§ 1002.9(a)(2)(ii)).
2. **FCRA Adverse Action Notice Disclosures (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of the adverse action.
   - Name, address, and telephone number (including toll-free telephone number) of the consumer reporting agency that furnished the report (Experian).
   - A statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of a consumer report from Experian within a 60-day period.
   - Notice of the consumer's right under 15 U.S.C. § 1681i to dispute with Experian the accuracy or completeness of any information in the consumer report.
3. **FCRA Credit Score Disclosure Disclosures (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), 15 U.S.C. § 1681g(f)(2), 15 U.S.C. § 1681g(f)(9)):**
   - Written or electronic disclosure of the numerical credit score used in taking the adverse action.
   - The range of possible credit scores under the model used.
   - The date on which the credit score was created.
   - Name of the entity that provided the credit score or credit file (Experian).
   - All key factors that adversely affected the credit score in the model used, listed in order of importance based on their effect on the score.

### exceptions
- **Regulation B Exceptions:** No notification exceptions apply. The transaction is consumer-purpose and completed (§ 1002.9(c) incomplete notice rules do not apply); no counteroffer was extended or accepted (§ 1002.2(c)(1)(i)); and no residential real property collateral is involved.
- **FCRA Score Factor Numerical Limitation & Enquiries Exception (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(9)):** While key factors are generally capped at 4, if the number of enquiries adversely affects the credit score, it must be included without regard to the numerical limit. Because enquiries ranked as the fifth factor, all 5 key factors must be disclosed (the top 4 factors plus enquiries).
- **Separation of Underwriting Reasons and Score Factors (15 U.S.C. § 1681g(f)(2)(B), 12 C.F.R. Supplement I, Comment 9(b)(2)-9):** Score key factors describe reasons adversely affecting the credit score model, not the creditor's underwriting denial reasons (four overdrafts and 48% DTI). Disclosing report use or score factors does not satisfy the ECOA requirement to disclose specific principal denial reasons.

### controls
- **Reason-Mapping & Data Field Partitioning Control:** Maintain two separate labeled data fields in decisioning and notice generation systems—one for actual principal denial reasons (deposit overdrafts and DTI) and one for credit score key factors—ensuring score factors or generic policy/internal standard statements never substitute for ECOA denial reasons.
- **Enquiries Logic Rule:** Implement and verify system logic ensuring that whenever enquiries adversely affect the score, enquiries are included in the score disclosure even when ranking fifth (disclosing 5 factors).
- **Timeliness Queue & Release Gate:** Enforce automated notification delivery tracking to ensure delivery on or before July 31. Block notice release until both Regulation B and FCRA content sets pass compliance validation.
- **Pre-Access Permissible Purpose Logging:** Prior to accessing/using the report, record consumer ID, product, application ID, listed credit-extension purpose code (15 U.S.C. § 1681b(a)(3)(A)), requesting system/user, timestamp, report source, and link to the credit decision.
- **Record Retention & Audit Trail:** Pursuant to 12 C.F.R. § 1002.12(b)(1) and FCRA audit controls, preserve for at least 25 months after notification: the application, credit report, numerical score used, model range, creation date, provider, ranked key factors, internal evaluation records (deposit overdraft data and 48% DTI calculation), rendered notice text, CRA contact data, decision trace, and delivery evidence.

### unresolved_facts
- Specific primary Federal compliance agency applicable to the creditor (required to populate the ECOA notice).
- Creditor's election between providing direct specific principal denial reasons (§ 1002.9(a)(2)(i)) versus the right-to-request disclosure (§ 1002.9(a)(2)(ii)).
- Exact Experian contact details (address and toll-free telephone number).
- Exact numerical score, model name/version, score range, creation date, and exact text descriptions of the returned score key factors from Experian.
- Delivery channel (written vs. electronic) and E-SIGN consumer consent records if electronic delivery is utilized (noting credit score disclosure must be written or electronic).

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)(i), (ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. § 1002.12(b)(1)(i), (ii)
- Supplement I to Part 1002 (Official Interpretations to §§ 1002.9(a)(1), 1002.9(b)(1), 1002.9(b)(2), including Comments 9(a)(1)-1, 9(b)(1)-1, 9(b)(2)-1, -2, -3, -4, -5, -6, -7, -8, -9)
- 12 C.F.R. Part 1002, Appendix C (Sample Forms C-1 through C-5)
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
- `e_sign`: Handoff for electronic delivery validation and E-SIGN consumer consent verification if delivering notices electronically.
- `state_law`: Handoff for review of any applicable state credit reporting or adverse action disclosure requirements.