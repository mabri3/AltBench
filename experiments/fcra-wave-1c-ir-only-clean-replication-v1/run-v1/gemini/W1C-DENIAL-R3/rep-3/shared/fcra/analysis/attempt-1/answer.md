## trigger
- **Permissible Purpose:** Under 15 U.S.C. § 1681b(a)(3)(A), the creditor had a permissible purpose to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer and the extension of credit pursuant to a completed loan application.
- **Adverse Action Trigger:** Under 15 U.S.C. § 1681a(k)(1)(A)–(B), § 1681a(k)(1)(B)(iv), and § 1681m(a), the creditor took an adverse action (denial of the consumer's completed application for credit) based in whole or in part on information contained in a consumer report, having used an Experian consumer report and numerical credit score in taking the decision.

## result
The creditor must provide an FCRA adverse action notice and credit score disclosure to the consumer pursuant to 15 U.S.C. § 1681m(a).

## timing
The selected FCRA statutory provisions (15 U.S.C. § 1681m(a)) do not specify a numeric deadline or delivery period for providing the adverse action notice. Statutory deadline requirements must be obtained via handoff to the separate Regulation B analysis.

## content
Pursuant to 15 U.S.C. § 1681m(a), the creditor must provide oral, written, or electronic notice containing:
1. **Adverse Action Notice (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of the adverse action taken.
   - The name, address, and telephone number (including toll-free number for a nationwide CRA) of the consumer reporting agency that furnished the report (Experian).
   - A statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of the consumer report from Experian within a 60-day period.
   - Notice of the consumer's right under 15 U.S.C. § 1681i to dispute with Experian the accuracy or completeness of any information in the consumer report.
2. **Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), § 1681g(f)(1)(B)–(E), § 1681g(f)(2)):**
   - Written or electronic disclosure of the numerical credit score used in taking the adverse action.
   - Range of possible credit scores under the model used.
   - Date on which the credit score was created.
   - Name of the person or entity that provided the score or credit file (Experian).
   - Key factors adversely affecting the score, listed in order of importance based on their effect on the credit score.

## exceptions
- **Score Factor Numerical Limitation & Enquiries Exception:** Under 15 U.S.C. § 1681g(f)(1)(C), the disclosure of key factors is generally capped at 4 factors. However, under 15 U.S.C. § 1681g(f)(9), if a key factor adversely affecting the score consists of the number of enquiries, that factor must be included in the disclosure without regard to the numerical limit. Because enquiries ranked as the fifth factor, the creditor must disclose all 5 key factors (the top 4 factors plus the number of enquiries).
- **Separation of Underwriting Reasons and Score Factors:** Credit score key factors under 15 U.S.C. § 1681g(f)(2)(B) are reasons adversely affecting the credit score, not the creditor's internal underwriting reasons (the four overdrafts and 48% DTI), and must remain distinct from actual principal denial reasons.

## controls
- **Pre-Access Permissible Purpose Logging:** Verify and record the credit-extension permissible purpose code, requesting system, and application identifier prior to accessing consumer reports.
- **Data Field Partitioning:** Maintain two separate labeled fields in decisioning and notice generation systems: one for actual principal denial reasons and one for score key factors, ensuring score factors are not substituted for underwriting reasons.
- **Enquiry Logic Rule Verification:** Verify in system logic that enquiries are automatically appended as a fifth key factor whenever enquiries adversely affect the score but rank outside the top four.
- **Audit & Record Preservation:** Preserve records of the exact credit score, score model/range, creation date, provider, ordered key factors, decision trace showing report inputs/causation, CRA contact data, rendered notice text, and transmission/delivery timestamps.

## unresolved_facts
- Exact Experian contact details (address and toll-free telephone number).
- Exact numerical score, model name/version, score range, creation date, and exact text descriptions of the top 4 score key factors from Experian.
- Delivery method/channel (written vs. electronic) and whether requisite electronic consent was obtained.
- Complete audit log verifying the precise extent to which consumer report data/score contributed to the denial decision alongside internal deposit and DTI factors.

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
- `regulation_b`: Handoff for ECOA / Regulation B (12 C.F.R. Part 1002) legal analysis regarding adverse action notice requirements, statutory delivery deadlines (e.g., 30-day rule from completed application), statement of specific principal reasons for denial (four overdrafts in six months, 48% DTI), ECOA statement and regulatory agency disclosure, rules governing combined ECOA/FCRA single-document notices (e.g., Model Forms C-1/C-3), and record retention rules (e.g., 25 months).
- `e_sign`: Handoff for E-SIGN Act compliance if notice and score disclosures are delivered electronically.
- `state_law`: Handoff for any applicable state-specific credit reporting or adverse action disclosure requirements.