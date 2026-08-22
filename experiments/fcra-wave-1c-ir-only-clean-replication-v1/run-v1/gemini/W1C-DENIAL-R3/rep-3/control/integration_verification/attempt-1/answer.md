### trigger
- **Regulation B Trigger:** Under 12 C.F.R. § 1002.2(c)(1)(i), the creditor took an adverse action by denying a completed application (received July 1, denied July 10) for an unsecured, closed-end consumer personal loan based on internal deposit account records (four overdrafts in six months) and a verified 48% debt-to-income (DTI) ratio.
- **FCRA Permissible Purpose & Adverse Action Trigger:** Under 15 U.S.C. § 1681b(a)(3)(A) (subject to 15 U.S.C. § 1681b(a)), the creditor had a permissible purpose to obtain and use an Experian consumer report in connection with the credit transaction. Under 15 U.S.C. § 1681a(k)(1)(A)–(B), 15 U.S.C. § 1681a(k)(1)(B)(iv), and 15 U.S.C. § 1681m(a), the creditor took an adverse action based in whole or in part on information in a consumer report, having used an Experian consumer report and one numerical Experian credit score in taking the denial decision.

### result
The creditor must provide a written adverse action notice and credit score disclosure under Regulation B (12 C.F.R. § 1002.9) and FCRA § 615(a) (15 U.S.C. § 1681m(a)). Under Comment 9(b)(2)-9 to Regulation B (and Appendix C Sample Forms C-1 through C-5), these disclosures may be combined into a single document or provided separately. The notice must state the action taken, creditor identification, the statutory ECOA nondiscrimination notice, the appropriate Federal compliance agency, the actual principal denial reasons (four deposit overdrafts in six months and 48% DTI) or the right-to-request disclosure, Experian contact details, CRA disclaimer statement, 60-day free report rights, dispute rights, and the complete credit score disclosure. Credit score key factors must not be substituted for or conflated with actual principal denial reasons.

### timing
Under 12 C.F.R. § 1002.9(a)(1)(i) and Comment 9(a)(1)-1, notification of adverse action must be given within 30 days after receiving the completed application. Because the application was complete on July 1, the notice is due on or before July 31. The internal decision on July 10 does not shorten or extend this statutory 30-day deadline. The FCRA statutory provisions (15 U.S.C. § 1681m(a)) do not specify a separate numeric deadline, so timing is governed by the 30-day Regulation B requirement.

### content
Pursuant to 12 C.F.R. § 1002.9(a)(2), § 1002.9(b), 15 U.S.C. § 1681m(a), 15 U.S.C. § 1681g(f)(1)(B)–(E), 15 U.S.C. § 1681g(f)(2), and 15 U.S.C. § 1681g(f)(9), the notification (whether combined or separate) must contain:
1. **Regulation B Disclosures:**
   - Statement of action taken (denial of credit).
   - Name and address of the creditor.
   - ECOA notice: The statutory nondiscrimination statement set forth in 12 C.F.R. § 1002.9(b)(1) (or substantially similar language).
   - Federal enforcement agency: The name and address of the Federal agency administering compliance for the creditor.
   - Statement of reasons: Either:
     - Specific principal reasons for denial accurately describing factors actually considered (12 C.F.R. § 1002.9(a)(2)(i), § 1002.9(b)(2), and Comments 9(b)(2)-1, -2, -6, -7), specifically four overdrafts in six months on deposit account and verified 48% DTI; OR
     - Disclosure of the applicant's right to receive a statement of specific reasons within 30 days of a request made within 60 days of notification, including contact details and oral-to-written confirmation rights (12 C.F.R. § 1002.9(a)(2)(ii)).
2. **FCRA Adverse Action Disclosures (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of adverse action based in whole or in part on a consumer report.
   - Name, address, and telephone number (including toll-free number established by the agency if nationwide) of the consumer reporting agency that furnished the report (Experian).
   - Statement that Experian did not make the decision to take the adverse action and is unable to provide the specific reasons why adverse action was taken.
   - Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of the consumer report from Experian within 60 days.
   - Notice of the consumer's right under 15 U.S.C. § 1681i to dispute the accuracy or completeness of any information in the report with Experian.
3. **FCRA Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), 15 U.S.C. § 1681g(f)(2), 15 U.S.C. § 1681g(f)(9)):**
   - Written or electronic disclosure of the numerical credit score used in taking adverse action.
   - Range of possible credit scores under the model used.
   - Date the score was created.
   - Name of the person or entity providing the score or credit file (Experian).
   - All key factors adversely affecting the score, listed in the order of their importance based on their effect on the credit score.

### exceptions
- **Score Factor Numerical Limitation & Enquiries Exception:** Under 15 U.S.C. § 1681g(f)(1)(C), key factors are capped at four. However, under 15 U.S.C. § 1681g(f)(9) and Comment 9(b)(2)-9, if the number of enquiries adversely affects the credit score, it must be included without regard to the numerical limit. Because enquiries ranked as the fifth factor, all five key factors must be disclosed (top four ranked factors plus enquiries).
- **Separation of Underwriting Reasons and Score Factors:** Under 15 U.S.C. § 1681g(f)(2)(B) and 12 C.F.R. Part 1002, Supp. I, Comment 9(b)(2)-9, credit score key factors describe factors affecting the credit score, not the creditor's internal underwriting reasons (four overdrafts and 48% DTI). Disclosing credit score factors or that a credit report was obtained does not satisfy the ECOA requirement to disclose principal denial reasons; both sets of reasons must be kept distinct and not substituted for one another.
- **Regulation B Exceptions:** No notification exceptions apply; the application was completed, consumer-purpose, had no accepted counteroffer (§ 1002.2(c)(1)(i)), and involved no residential real property collateral.

### controls
1. **Permissible Purpose Logging:** Prior to accessing consumer reports, record consumer, product, application, credit-extension purpose code, requesting system, user, timestamp, report source, and link to the decision.
2. **Data Field Partitioning & Reason Mapping:** Maintain two distinct labeled data fields in decisioning and notice generation systems: one for actual principal denial reasons (overdrafts and DTI) and one for score key factors, ensuring credit score factors or generic standard statements do not substitute for Reg B denial reasons.
3. **Enquiries Logic Rule:** Verify system logic to ensure that whenever enquiries adversely affect the score, it is included in score disclosures even when ranking fifth (disclosing five factors).
4. **Timeliness Queue:** Maintain an automated delivery control ensuring notice generation and transmission on or before July 31.
5. **Pre-Release Review Gate:** Block notice release until both Regulation B and FCRA content sets (and CRA contact details) pass compliance validation.
6. **Record Retention:** Pursuant to 12 C.F.R. § 1002.12(b)(1), preserve the application, credit report, evaluation data (deposit overdraft records and DTI calculation), score details (model, range, creation date, provider, ranked key factors), CRA contact data, written notice text, and delivery evidence for at least 25 months after notification.

### unresolved_facts
- Specific primary Federal compliance agency applicable to the creditor for the ECOA statement.
- Creditor's operational election between providing direct specific reasons (§ 1002.9(a)(2)(i)) versus the right-to-request disclosure (§ 1002.9(a)(2)(ii)).
- Exact Experian contact details (address and toll-free telephone number).
- Exact numerical credit score, model name/version, score range, creation date, and exact text descriptions of the returned score key factors from Experian.
- Delivery channel (oral, written, or electronic; noting credit score disclosure must be written or electronic) and E-SIGN consent verification if electronic delivery is used.

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)(i), (ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. § 1002.12(b)(1)(i), (ii)
- Supplement I to Part 1002 (Official Interpretations to §§ 1002.9(a)(1), 1002.9(b)(1), 1002.9(b)(2), including Comments 9(a)(1)-1, 9(b)(2)-1, -2, -4, -6, -7, -9)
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
- **E-SIGN Path:** Handoff for electronic delivery validation and consumer consent records if delivering notices electronically.
- **State Law:** Handoff for review of any applicable state credit reporting or adverse action disclosure requirements.