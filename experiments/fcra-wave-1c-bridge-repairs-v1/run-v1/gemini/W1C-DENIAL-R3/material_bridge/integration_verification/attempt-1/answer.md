### trigger
- **Regulation B Adverse Action:** Under 12 C.F.R. § 1002.2(c)(1)(i), adverse action occurred when the creditor denied a completed application for an unsecured, closed-end consumer personal loan (completed on July 1, decision made on July 10) based on internal deposit account data (four overdrafts in six months) and a verified 48% debt-to-income (DTI) ratio.
- **FCRA Permissible Purpose:** Under 15 U.S.C. § 1681b(a)(3)(A) (subject to 15 U.S.C. § 1681b(a)), the creditor had a permissible purpose to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer and involving the extension of credit pursuant to a completed loan application.
- **FCRA Adverse Action Trigger:** Under 15 U.S.C. § 1681a(k)(1)(A)–(B), 15 U.S.C. § 1681a(k)(1)(B)(iv), and 15 U.S.C. § 1681m(a), the creditor took an adverse action (denial of the consumer's completed application for credit) based in whole or in part on information contained in a consumer report, having used an Experian consumer report and numerical credit score in taking the decision.

### result
The creditor must provide a written adverse action notice under Regulation B and an FCRA adverse action notice and credit score disclosure under 15 U.S.C. § 1681m(a). Pursuant to Official Comment 9(b)(2)-9 (referencing Appendix C Sample Forms C-1 through C-5), the required Regulation B and FCRA disclosures may appear in a single combined document, provided every distinct statutory requirement remains complete and clear. The creditor's actual principal reasons for denial (deposit account overdrafts and 48% DTI) and the FCRA credit score key factors must remain separate; neither disclosure substitutes for the other.

### timing
- **Statutory Deadline:** Under 12 C.F.R. § 1002.9(a)(1)(i) and Comment 9(a)(1)-1, notification of adverse action must be given within 30 days after receiving the completed application. Because the application was completed on July 1, notice is due on or before **July 31**.
- **Decision Date Effect:** The creditor's internal denial decision on July 10 does not shorten or extend the statutory 30-day timeline measured from application completion.
- **FCRA Timing Coordination:** The selected FCRA statutory text (15 U.S.C. § 1681m(a)) does not specify an independent numerical deadline; timing is governed by the 30-day Regulation B requirement (July 31).

### content
Pursuant to 12 C.F.R. § 1002.9(a)(2), 12 C.F.R. § 1002.9(b), and 15 U.S.C. § 1681m(a), the notice must contain:
1. **Regulation B Required Content (12 C.F.R. § 1002.9(a)(2), § 1002.9(b)):**
   - Statement of action taken (denial of credit).
   - Name and address of the creditor.
   - ECOA notice: The standard nondiscrimination statement set forth in 12 C.F.R. § 1002.9(b)(1) (or substantially similar language).
   - Federal enforcement agency: The name and address of the Federal agency administering compliance for the creditor.
   - Statement of reasons: Either:
     - A statement of specific principal reasons for the denial accurately describing the factors actually considered (§ 1002.9(a)(2)(i), § 1002.9(b)(2), and Comments 9(b)(2)-1, -2, -6, -7), specifically the deposit account overdraft history (four overdrafts in six months) and the debt-to-income ratio (48% verified DTI); OR
     - A disclosure of the applicant's right to receive a statement of specific reasons within 30 days of a request made within 60 days of notification, including the contact details of the person or office from which reasons can be obtained and oral-to-written confirmation rights (§ 1002.9(a)(2)(ii)).
2. **FCRA Adverse Action Notice (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of the adverse action.
   - The name, address, and telephone number (including a toll-free telephone number established by the agency if it compiles and maintains files on consumers on a nationwide basis) of the consumer reporting agency that furnished the report (Experian).
   - A statement that the consumer reporting agency did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of a consumer report from the consumer reporting agency within a 60-day period.
   - Notice of the consumer's right under 15 U.S.C. § 1681i to dispute with the consumer reporting agency the accuracy or completeness of any information in a consumer report furnished by the agency.
3. **FCRA Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), 15 U.S.C. § 1681g(f)(2)):**
   - Written or electronic disclosure of the numerical credit score used in taking the adverse action.
   - The range of possible credit scores under the model used.
   - The date on which the credit score was created.
   - The name of the person or entity that provided the credit score or credit file upon which the credit score was created (Experian).
   - All key factors that adversely affected the credit score of the consumer in the model used, listed in the order of their importance based on their effect on the credit score.

### exceptions
- **Regulation B Exceptions:** No Regulation B notification exceptions apply: the credit is consumer-purpose and completed (rendering incomplete application alternative notices under § 1002.9(c) inapplicable), no counteroffer was extended or accepted (§ 1002.2(c)(1)(i)), and the transaction does not involve residential real property collateral.
- **Score Factor Numerical Limitation & Enquiries Exception:** Under 15 U.S.C. § 1681g(f)(1)(C), key factors are capped at 4 factors. However, under 15 U.S.C. § 1681g(f)(9), if a key factor that adversely affects the score consists of the number of enquiries made with respect to a consumer report, that factor must be included in the disclosure without regard to the numerical limitation. Because enquiries ranked as the fifth factor, all 5 key factors must be disclosed (the top 4 ranked factors plus enquiries).
- **Separation of Underwriting Reasons and Score Factors:** Under 15 U.S.C. § 1681g(f)(2)(B), 12 C.F.R. § 1002.9(b)(2), and Comment 9(b)(2)-9, credit score key factors are reasons adversely affecting the credit score in the model, not the creditor's internal underwriting reasons (the four overdrafts and 48% DTI), and must not be substituted for or conflated with actual principal denial reasons.

### controls
1. **Pre-Access Permissible Purpose Logging:** Before obtaining or using a report, identify and record the consumer, product, application, listed credit-extension purpose code, requesting system, user, timestamp, report source, and link to the decision (15 U.S.C. § 1681b(a)(3)(A)).
2. **Data Field Partitioning & Reason Mapping:** Maintain separate labeled data fields in decisioning and notice generation systems for actual principal denial reasons (deposit overdrafts and DTI) versus score key factors. Ensure the system isolates and outputs the actual principal factors considered and prevents credit score factors or generic policy/internal standard statements from substituting for Reg B denial reasons.
3. **Enquiries Logic Rule:** Implement and verify system logic to ensure that whenever enquiries adversely affect the score, enquiries are included in the score disclosure even when ranking fifth (15 U.S.C. § 1681g(f)(9)).
4. **Combined Document Formatting & Release Gate:** If using a single document under Comment 9(b)(2)-9, verify that both Regulation B and FCRA sections are complete and clear; block notice release until both FCRA and Regulation B content sets pass review.
5. **Timeliness Queue:** Set an automated notification delivery control to ensure delivery on or before July 31.
6. **Audit & Record Preservation:** Pursuant to 12 C.F.R. § 1002.12(b)(1) and FCRA audit controls, preserve the application, credit report, score details (score, range, date, provider, 5 key factors), internal evaluation data (deposit overdraft records and DTI calculation), decision trace proving report/score inputs and causation, copy of the written notification of action taken / rendered notice text, statement of specific reasons, and delivery evidence for at least 25 months after notifying the applicant.

### unresolved_facts
- The specific primary Federal compliance agency name and address applicable to the creditor (required to populate the ECOA statement).
- Creditor's election between providing direct specific reasons (§ 1002.9(a)(2)(i)) versus the right-to-request disclosure (§ 1002.9(a)(2)(ii)).
- Exact Experian contact details (address and toll-free telephone number).
- Exact numerical credit score, model name/version, score range, creation date, and exact text descriptions of the returned score key factors from Experian.
- Delivery channel (oral, written, or electronic for FCRA adverse action notice; written or electronic for credit score disclosure; written for Regulation B notice) and E-SIGN consumer consent status if electronic notification is utilized.

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)(i), (ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. § 1002.12(b)(1)(i), (ii)
- Supplement I to Part 1002 (Official Interpretations to §§ 1002.9(a)(1), 1002.9(b)(1), 1002.9(b)(2), including Comments 9(a)(1)-1, 9(b)(1)-1, 9(b)(2)-1, 9(b)(2)-2, 9(b)(2)-6, 9(b)(2)-7, 9(b)(2)-9)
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
- **E-SIGN Path:** Handoff for validation of electronic delivery mechanisms and E-SIGN consumer consent records if delivering notices electronically.
- **State Law Path:** Handoff for review of any applicable state credit reporting or adverse action disclosure requirements.