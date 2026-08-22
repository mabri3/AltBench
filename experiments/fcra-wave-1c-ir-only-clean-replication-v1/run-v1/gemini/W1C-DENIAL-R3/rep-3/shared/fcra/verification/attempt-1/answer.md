## trigger
- **Permissible Purpose:** Under 15 U.S.C. § 1681b(a)(3)(A) (subject to 15 U.S.C. § 1681b(a)), the creditor had a permissible purpose to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer and involving the extension of credit pursuant to a completed loan application.
- **Adverse Action Trigger:** Under 15 U.S.C. § 1681a(k)(1)(A)–(B), 15 U.S.C. § 1681a(k)(1)(B)(iv), and 15 U.S.C. § 1681m(a), the creditor took an adverse action (denial of the consumer's completed application for credit) based in whole or in part on information contained in a consumer report, having used an Experian consumer report and numerical credit score in taking the decision.

## result
The creditor must provide an FCRA adverse action notice and credit score disclosure to the consumer pursuant to 15 U.S.C. § 1681m(a).

## timing
The selected FCRA statutory text (15 U.S.C. § 1681m(a)) does not specify a numeric deadline or delivery period for providing the adverse action notice. Applicable timing requirements and deadlines must be obtained from the separate Regulation B package.

## content
Pursuant to 15 U.S.C. § 1681m(a), the creditor must provide oral, written, or electronic notice containing:
1. **Adverse Action Notice (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of the adverse action.
   - The name, address, and telephone number (including a toll-free telephone number established by the agency if it compiles and maintains files on consumers on a nationwide basis) of the consumer reporting agency that furnished the report (Experian).
   - A statement that the consumer reporting agency did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of a consumer report from the consumer reporting agency within a 60-day period.
   - Notice of the consumer's right under 15 U.S.C. § 1681i to dispute with the consumer reporting agency the accuracy or completeness of any information in a consumer report furnished by the agency.
2. **Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), 15 U.S.C. § 1681g(f)(2)):**
   - Written or electronic disclosure of the numerical credit score used in taking the adverse action.
   - The range of possible credit scores under the model used.
   - The date on which the credit score was created.
   - The name of the person or entity that provided the credit score or credit file upon which the credit score was created (Experian).
   - All key factors that adversely affected the credit score of the consumer in the model used, listed in the order of their importance based on their effect on the credit score.

## exceptions
- **Score Factor Numerical Limitation & Enquiries Exception:** Under 15 U.S.C. § 1681g(f)(1)(C), key factors are capped at 4 factors. However, under 15 U.S.C. § 1681g(f)(9), if a key factor that adversely affects the score consists of the number of enquiries made with respect to a consumer report, that factor must be included in the disclosure without regard to the numerical limitation. Because enquiries ranked as the fifth factor, all 5 key factors must be disclosed (the top 4 ranked factors plus enquiries).
- **Separation of Underwriting Reasons and Score Factors:** Under 15 U.S.C. § 1681g(f)(2)(B), credit score key factors are reasons adversely affecting the credit score, not the creditor's internal underwriting reasons (the four overdrafts and 48% DTI), and must not be substituted for or conflated with actual principal denial reasons.

## controls
- **Pre-Access Permissible Purpose Logging:** Before obtaining or using a report, identify and record the consumer, product, application, and listed credit-extension purpose code, requesting system, user, timestamp, report source, and link to the decision.
- **Data Field Partitioning:** Maintain two separate labeled data fields in decisioning and notice generation systems: one for actual principal denial reasons and one for score key factors.
- **Enquiries Logic Rule:** Implement and verify system logic to ensure that whenever enquiries adversely affect the score, it is included in the score disclosure even when ranking fifth.
- **Audit & Record Preservation:** Preserve the action timestamp, decision trace proving report/score inputs and causation, exact credit score used, model range, creation date, provider, ranked key factors, CRA contact data, rendered notice text, and delivery evidence. Block notice release until both FCRA and Regulation B content sets pass review.

## unresolved_facts
- Exact Experian contact details (address and toll-free telephone number).
- Exact numerical score, model name/version, score range, creation date, and exact text descriptions of the returned score key factors from Experian.
- Delivery channel (oral, written, or electronic; note credit score disclosure must be written or electronic) and delivery confirmation.
- Regulation B determinations (specific delivery deadlines, principal denial reasons rules, and combined single-document notice assembly from the separate Regulation B package).

## authority_ids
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

## handoffs
- `regulation_b`: Handoff to the separate Regulation B package for legal analysis regarding adverse action notice delivery deadlines, specific statement of principal denial reasons (four overdrafts in six months, 48% DTI), and single-document combined notice assembly rules.
- `state_law`: Handoff for review of any applicable state credit reporting or adverse action disclosure requirements.