### trigger
- **Regulation B Adverse Action:** Under 12 C.F.R. § 1002.2(c)(1)(i), adverse action occurred when the creditor denied a completed application for an unsecured, closed-end consumer personal loan (completed on July 1, decision made on July 10) based on internal deposit account data (four overdrafts in six months) and a verified 48% debt-to-income (DTI) ratio.
- **FCRA Permissible Purpose:** Under 15 U.S.C. § 1681b(a)(3)(A) (subject to 15 U.S.C. § 1681b(a)), the creditor had a permissible purpose to obtain and use an Experian consumer report in connection with a credit transaction involving the consumer and involving the extension of credit pursuant to a completed application.
- **FCRA Adverse Action Trigger:** Under 15 U.S.C. § 1681a(k)(1)(A)–(B), 15 U.S.C. § 1681a(k)(1)(B)(iv), and 15 U.S.C. § 1681m(a), the creditor took an adverse action (denial of credit) based in whole or in part on information contained in a consumer report, having used an Experian consumer report and one numerical Experian credit score in taking the decision.

### result
The creditor must provide a written adverse action notice under Regulation B and an FCRA adverse action notice with credit score disclosures under 15 U.S.C. § 1681m(a). Pursuant to Official Comment 9(b)(2)-9 (referencing Appendix C Sample Forms C-1 through C-5), the required Regulation B and FCRA disclosures may appear in a single combined document, provided every distinct statutory requirement remains complete and clear. The creditor's actual principal reasons for denial (deposit account overdrafts and 48% DTI) and the FCRA credit score key factors must remain separate; neither substitutes for the other.

### timing
- **Statutory Deadline:** Under 12 C.F.R. § 1002.9(a)(1)(i) and Comment 9(a)(1)-1, notification of adverse action must be given within 30 days after receiving the completed application. Because the application was completed on July 1, notice is due on or before **July 31**.
- **Decision Date Effect:** The creditor's internal decision on July 10 does not shorten or extend the statutory 30-day timeline measured from application completion.
- **FCRA Timing Coordination:** 15 U.S.C. § 1681m(a) does not specify an independent numerical deadline; timing is governed by the 30-day Regulation B requirement (July 31).

### content
The notice must contain the following distinct elements:
1. **Regulation B Required Content (12 C.F.R. § 1002.9(a)(2), § 1002.9(b)):**
   - Statement of action taken (denial of credit application).
   - Name and address of the creditor.
   - ECOA notice: The standard nondiscrimination statement set forth in 12 C.F.R. § 1002.9(b)(1) (or substantially similar language).
   - Federal enforcement agency: The name and address of the Federal agency administering compliance for the creditor.
   - Statement of reasons (either direct specific reasons under § 1002.9(a)(2)(i) or right-to-request disclosure under § 1002.9(a)(2)(ii)): Specifically, the actual principal reasons considered—deposit account overdraft history (four overdrafts in six months) and debt-to-income ratio (48% verified DTI).
2. **FCRA Adverse Action Disclosures (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of the adverse action taken.
   - Name, address, and telephone number (including a toll-free telephone number for nationwide CRAs) of the consumer reporting agency that furnished the report (Experian).
   - Statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of the consumer report from Experian within 60 days.
   - Notice of the consumer's right under 15 U.S.C. § 1681i to dispute with Experian the accuracy or completeness of any information in the consumer report.
3. **FCRA Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), 15 U.S.C. § 1681g(f)(2)):**
   - The numerical Experian credit score used in taking the adverse action.
   - The range of possible credit scores under the model used.
   - The date on which the credit score was created.
   - The name of the entity that provided the score or credit file (Experian).
   - All key factors that adversely affected the credit score in the model used, listed in order of importance.

### exceptions
- **Regulation B Exceptions:** None apply. The credit is consumer-purpose and completed (rendering incomplete application rules under § 1002.9(c) inapplicable), no counteroffer was made, and no residential real property collateral is involved.
- **Score Factor Numerical Limitation & Enquiries Exception:** Under 15 U.S.C. § 1681g(f)(1)(C), key score factors are normally capped at 4. However, under 15 U.S.C. § 1681g(f)(9), if number of enquiries is a key factor adversely affecting the score, it must be included without regard to the numerical limitation. Because enquiries ranked as the fifth factor, all 5 key factors must be disclosed (the top 4 factors plus enquiries).
- **Separation of Underwriting Reasons and Score Factors:** Under 15 U.S.C. § 1681g(f)(2)(B), 12 C.F.R. § 1002.9(b)(2), and Comment 9(b)(2)-9, credit score key factors reflect reasons affecting the score model, not the creditor's internal underwriting reasons (four overdrafts and 48% DTI), and must not be substituted for or conflated with actual principal denial reasons.

### controls
1. **Pre-Access Permissible Purpose Logging:** Prior to obtaining/using the report, record consumer, product, application, listed credit-extension purpose code, requesting system, user, timestamp, report source, and link to the decision (§ 1681b(a)(3)(A)).
2. **Data Field Partitioning & Reason Mapping:** Maintain separate labeled fields in decisioning and notice generation systems for actual principal denial reasons (overdrafts and DTI) versus credit score key factors to prevent substitution or conflation.
3. **Enquiries Logic Rule:** Verify system logic ensures that whenever enquiries adversely affect the score, enquiries are included in the disclosure even when ranking fifth (§ 1681g(f)(9)).
4. **Combined Document Formatting & Release Gate:** If using a single document under Comment 9(b)(2)-9, verify that both Regulation B and FCRA sections are complete and clear; block notice release until both content sets pass review.
5. **Timeliness Queue:** Maintain an automated delivery control ensuring notification is transmitted on or before July 31.
6. **Record Retention:** Under 12 C.F.R. § 1002.12(b)(1) and FCRA audit controls, preserve the application, consumer report, score details (score, range, date, provider, 5 key factors), internal evaluation data (deposit overdrafts and DTI calculation), decision trace, rendered notice text, and delivery evidence for at least 25 months after notification.

### unresolved_facts
- The specific primary Federal compliance agency name and address applicable to the creditor (required for the ECOA notice).
- Creditor's election between providing direct specific reasons (§ 1002.9(a)(2)(i)) versus right-to-request disclosure (§ 1002.9(a)(2)(ii)).
- Exact Experian contact details (address and toll-free telephone number).
- Exact numerical credit score, model name/version, score range, creation date, and exact text descriptions of the 5 score key factors returned by Experian.
- Delivery channel (written vs. electronic; credit score disclosure must be written or electronic) and E-SIGN consumer consent status if electronic delivery is used.

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)(i), (ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. § 1002.12(b)(1)(i), (ii)
- Supplement I to Part 1002 (Official Interpretations to §§ 1002.9(a)(1), 1002.9(b)(1), 1002.9(b)(2), including Comment 9(b)(2)-9)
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