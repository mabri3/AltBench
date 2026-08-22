### trigger
- Under 15 U.S.C. § 1681a(k)(1)(A)–(B) and 15 U.S.C. § 1681a(k)(1)(B)(iv) (Authority A1, A2), the denial of a consumer-initiated personal loan application constitutes an adverse action.
- Under 15 U.S.C. § 1681m(a) (Authority A3, A4), when a person takes an adverse action with respect to any consumer that is based in whole or in part on any information contained in a consumer report, the creditor must provide adverse action notices and credit score disclosures.
- The creditor obtained an Experian consumer report under a permissible credit-transaction purpose (15 U.S.C. § 1681b(a)(3)(A); Authority A24, A25) and used the report and one numerical Experian credit score in the credit decision resulting in denial.

### result
- The creditor is required to provide an FCRA adverse action notice containing statutory agency disclosures, consumer rights statements, and the written or electronic numerical credit score disclosure block to the consumer (15 U.S.C. § 1681m(a)(1)–(4)).

### timing
- The selected FCRA statutory provisions mandate providing oral, written, or electronic notice and written or electronic score disclosures upon taking adverse action based in whole or in part on a consumer report, but do not set a specific numeric day count or deadline in the selected text (see Regulation B handoff for the separate 30-day deadline).

### content
The FCRA notice must include:
1. **Adverse Action Notice (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice that adverse action was taken on the application.
   - Name, address, and telephone number (including toll-free number if nationwide) of the consumer reporting agency that furnished the report (Experian).
   - Statement that Experian did not make the decision to take the adverse action and is unable to provide the specific reasons why the adverse action was taken.
   - Notice of the consumer's right to obtain a free copy of the consumer report from Experian under 15 U.S.C. § 1681j within 60 days.
   - Notice of the consumer's right to dispute with Experian under 15 U.S.C. § 1681i the accuracy or completeness of any information in the report.
2. **Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), (2)):**
   - The numerical Experian credit score used in taking the adverse action.
   - Range of possible credit scores under the model used.
   - Date on which the credit score was created.
   - Name of the entity providing the credit score or credit file (Experian).
   - Key factors that adversely affected the credit score in order of importance, including the enquiries factor.
3. **Separation of Reasons:**
   - Score key factors represent reasons adversely affecting the credit score in the scoring model (15 U.S.C. § 1681g(f)(2)(B)) and must not be substituted for or conflated with the creditor's actual underwriting principal denial reasons; they must appear in a distinct, labeled credit score disclosure section.

### exceptions
- **Score Factor Numerical Limitation Exception (15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9)):**
  - While key factors are generally limited to no more than 4, if a key factor adversely affecting the score consists of the number of enquiries, that factor must be included in the disclosure without regard to the numerical limitation.
  - Because enquiries was the 5th score factor, it must be included as the 5th disclosed factor. A 5th factor that is not enquiries would not qualify for this exception.

### controls
- Prior to accessing consumer reports, ensure the application and permissible credit transaction purpose are recorded and linked (15 U.S.C. § 1681b(a)(3)(A)).
- Preserve an immutable decision trace showing the application timestamp, denial decision timestamp, report/score inputs used, and decision causal rules.
- Log the complete Experian credit score payload (numerical score, model range, score date, provider name, ordered factor codes/descriptions, and verification that enquiries is included as the 5th factor).
- Maintain strict database separation between the creditor's underwriting principal denial reasons and the bureau score key factors.
- Store a copy of the rendered notice, delivery channel metadata, and dispatch/delivery timestamp.
- Hold notice release for coordination with Regulation B / ECOA review.

### unresolved_facts
- Exact contact details (full address and toll-free telephone number) for Experian.
- Exact numerical score, model score range, creation date, and exact descriptions of the top 4 score key factors from Experian's payload.
- Delivery channel (written mail vs. electronic delivery) and verification of electronic consent mechanisms if sent electronically.

### authority_ids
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
- **Regulation B / ECOA (12 CFR Part 1002 / 15 U.S.C. § 1691 et seq.):** Hand off for legal review of ECOA adverse action notice requirements, principal reason disclosures (four overdrafts in six months, 48% DTI), 30-day notification timing requirements from completed application (July 31 deadline for July 1 completed application), mandatory anti-discrimination notices, regulatory agency contact disclosures, 25-month record retention rules, and rules regarding combining ECOA and FCRA disclosures in a single document (e.g., CFPB Model Forms).
- **State Credit Reporting Laws:** Hand off to verify any state-specific disclosure requirements or restrictions.
- **E-SIGN Act (15 U.S.C. § 7001 et seq.):** Hand off for compliance verification if notices are delivered electronically.