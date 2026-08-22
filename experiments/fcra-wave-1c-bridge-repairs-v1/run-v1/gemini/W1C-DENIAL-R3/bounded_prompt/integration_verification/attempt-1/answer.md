### trigger
- **Regulation B:** A completed application for an unsecured, closed-end consumer personal loan received on July 1 was denied on July 10 based on internal deposit account data (four overdrafts in six months) and a verified 48% debt-to-income (DTI) ratio, constituting an adverse action under 12 C.F.R. § 1002.2(c)(1)(i).
- **FCRA Permissible Purpose & Adverse Action Trigger:** Under 15 U.S.C. § 1681b(a)(3)(A) (subject to 15 U.S.C. § 1681b(a)), the creditor had a permissible purpose to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer and involving the extension of credit pursuant to a completed loan application. Under 15 U.S.C. § 1681a(k)(1)(A)–(B), 15 U.S.C. § 1681a(k)(1)(B)(iv), and 15 U.S.C. § 1681m(a), the denial constitutes an adverse action based in whole or in part on information contained in a consumer report, having used an Experian consumer report and numerical credit score in taking the decision.

### result
- **Regulation B Notice:** The creditor must provide a written adverse action notice under Regulation B. The notice must state the action taken, creditor information, the statutory ECOA nondiscrimination statement, the administering federal agency, and either the specific principal reasons actually considered for the denial (deposit account overdrafts and 48% DTI) or the complete right-to-request disclosure (12 C.F.R. § 1002.9(a)(2), (b)). The creditor must not substitute the Experian credit score factors for the actual principal reasons for denial.
- **FCRA Notice & Score Disclosure:** The creditor must provide an FCRA adverse action notice and credit score disclosure to the consumer pursuant to 15 U.S.C. § 1681m(a).
- **Combined Single-Document Resolution:** Under Official Comment 9(b)(2)-9 and Appendix C sample forms (C-1 through C-5), the Regulation B and FCRA disclosures may appear in a single combined document, provided every distinct requirement of each regime remains complete, clear, and unmerged in function.

### timing
- Under 12 C.F.R. § 1002.9(a)(1)(i) and Comment 9(a)(1)-1, notification of adverse action must be given within 30 days after receiving the completed application (due by July 31). The internal denial decision on July 10 does not shorten or extend the statutory 30-day timeline measured from application completion.
- 15 U.S.C. § 1681m(a) does not specify a separate numeric deadline or delivery period; the applicable delivery deadline is governed by the Regulation B 30-day requirement (due by July 31).

### content
1. **Regulation B Content (12 C.F.R. § 1002.9(a)(2), § 1002.9(b)):**
   - Statement of action taken (denial of credit).
   - Name and address of the creditor.
   - ECOA notice: The standard nondiscrimination statement set forth in § 1002.9(b)(1) (or substantially similar language).
   - Federal enforcement agency: The name and address of the Federal agency administering compliance with respect to the creditor.
   - Statement of specific reasons: Either:
     - A statement of specific principal reasons for the denial accurately describing the factors actually considered (§ 1002.9(a)(2)(i), § 1002.9(b)(2), Comments 9(b)(2)-1, -2, -6, -7), specifically the deposit account overdraft history (four overdrafts in six months) and the debt-to-income ratio (48% verified DTI); OR
     - A disclosure of the applicant's right to receive a statement of specific reasons within 30 days of a request made within 60 days of notification, including the contact details of the person or office from which reasons can be obtained and oral-to-written confirmation rights (§ 1002.9(a)(2)(ii)).
2. **FCRA Adverse Action Disclosures (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of the adverse action.
   - Name, address, and telephone number (including a toll-free telephone number established by the agency if it compiles and maintains files on consumers on a nationwide basis) of the consumer reporting agency that furnished the report (Experian).
   - Statement that the consumer reporting agency did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of a consumer report from the consumer reporting agency within a 60-day period.
   - Notice of the consumer's right under 15 U.S.C. § 1681i to dispute with the consumer reporting agency the accuracy or completeness of any information in a consumer report furnished by the agency.
3. **FCRA Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), 15 U.S.C. § 1681g(f)(2)):**
   - Written or electronic disclosure of the numerical credit score used in taking the adverse action.
   - The range of possible credit scores under the model used.
   - The date on which the credit score was created.
   - The name of the person or entity that provided the credit score or credit file upon which the credit score was created (Experian).
   - All key factors that adversely affected the credit score of the consumer in the model used, listed in the order of their importance based on their effect on the credit score (including enquiries as the fifth factor).
4. **Separation Rule:** Under Comment 9(b)(2)-9 and 15 U.S.C. § 1681g(f)(2)(B), credit score key factors and CRA notices do not satisfy the ECOA requirement to disclose principal denial reasons; actual underwriting reasons and credit score key factors must be presented in separate, distinct sections.

### exceptions
- **Regulation B:** No Regulation B notification exceptions apply:
  - The credit is consumer-purpose and completed, so incomplete application alternative notices (§ 1002.9(c)) do not apply.
  - No counteroffer was extended or accepted (§ 1002.2(c)(1)(i)).
  - The transaction does not involve residential real property collateral.
- **FCRA Score Factor Numerical Limitation & Enquiries Exception:** Under 15 U.S.C. § 1681g(f)(1)(C), key factors are capped at 4 factors. However, under 15 U.S.C. § 1681g(f)(9), if a key factor that adversely affects the score consists of the number of enquiries made with respect to a consumer report, that factor must be included in the disclosure without regard to the numerical limitation. Because enquiries ranked as the fifth factor, all 5 key factors must be disclosed (the top 4 ranked factors plus enquiries).
- **Separation of Underwriting Reasons and Score Factors:** Under 15 U.S.C. § 1681g(f)(2)(B) and Comment 9(b)(2)-9, credit score key factors describe reasons adversely affecting the credit score, not the creditor's internal underwriting reasons (the four overdrafts and 48% DTI), and must not be substituted for or conflated with actual principal denial reasons.

### controls
1. **Data Field Partitioning & Reason Mapping:** Maintain two separate labeled data fields in decisioning and notice generation systems: one for actual principal denial reasons (four overdrafts, 48% DTI) and one for score key factors, ensuring that score key factors or generic policy/internal standard statements do not substitute for or populate Reg B denial reason fields.
2. **Enquiries Logic Rule:** Implement and verify system logic to ensure that whenever enquiries adversely affect the score, it is included in the score disclosure even when ranking fifth.
3. **Pre-Access Permissible Purpose Logging:** Before obtaining or using a report, identify and record the consumer, product, application, listed credit-extension purpose code, requesting system, user, timestamp, report source, and link to the decision.
4. **Combined Document Integrity:** Confirm that the combined single-document template strictly maintains all distinct Regulation B and FCRA elements per Official Comment 9(b)(2)-9 and Appendix C sample forms.
5. **Timeliness Queue:** Set an automated notification delivery control to ensure delivery on or before July 31.
6. **Audit Trail & Record Preservation:** Pursuant to 12 C.F.R. § 1002.12(b)(1) and FCRA audit requirements, preserve the application, credit report, evaluation data (deposit overdraft records and DTI calculation), exact credit score used, model range, creation date, provider, ranked key factors, CRA contact data, copy of the written notification of action taken, statement of specific reasons, rendered notice text, timestamp, and delivery evidence for at least 25 months after notifying the applicant; block release until both content sets pass review.

### unresolved_facts
- Specific primary Federal compliance agency administering ECOA for the creditor.
- Creditor's election between providing direct specific reasons (§ 1002.9(a)(2)(i)) versus the right-to-request disclosure (§ 1002.9(a)(2)(ii)).
- Exact Experian contact details (address and nationwide toll-free telephone number).
- Exact numerical score, model name/version, score range, creation date, and exact returned text descriptions of the 5 score key factors from Experian.
- Delivery channel (oral, written, or electronic; note credit score disclosure must be written or electronic) and E-SIGN consumer consent verification if notice is delivered electronically.

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)(i), (ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. § 1002.12(b)(1)(i), (ii)
- Supplement I to Part 1002 (Official Interpretations to §§ 1002.9(a)(1), 1002.9(b)(1), 1002.9(b)(2))
- Appendix C to Part 1002 (Sample Forms C-1 through C-5)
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
- E-SIGN / Operations: Review electronic delivery mechanism and confirm E-SIGN consent records if electronic delivery is used.
- State Law: Review applicable state credit reporting and adverse action notice requirements.