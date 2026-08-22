### trigger
- Under 15 U.S.C. § 1681a(k)(1)(A)–(B) and 15 U.S.C. § 1681a(k)(1)(B)(iv) (Authority A1, A2), the denial of a consumer-initiated credit application for an unsecured personal loan constitutes an adverse action.
- Under 15 U.S.C. § 1681m(a) (Authority A3, A4), when a person takes an adverse action with respect to any consumer based in whole or in part on information in a consumer report, the creditor must provide adverse action notice and credit score disclosures.
- The creditor obtained an Experian consumer report under a permissible credit-transaction extension purpose (15 U.S.C. § 1681b(a)(3)(A); Authority A24, A25) and used the report and one numerical Experian credit score in the credit decision resulting in denial.

### result
- The creditor is required to provide an FCRA adverse action notice containing the statutory consumer reporting agency identity and contact details, consumer rights statements, and the written or electronic numerical credit score disclosure block to the consumer (15 U.S.C. § 1681m(a)(1)–(4)).

### timing
- The selected FCRA statutory provisions require providing oral, written, or electronic notice and written or electronic score disclosures upon taking adverse action based in whole or in part on a consumer report, but do not set a specific numeric delivery period or deadline in the selected text (obtain separate Regulation B timing analysis).

### content
1. **FCRA Adverse Action Notice (15 U.S.C. § 1681m(a)(1), (3), (4)):**
   - Notice of the adverse action taken.
   - Name, address, and telephone number (including a toll-free telephone number if the agency compiles and maintains files on a nationwide basis) of the consumer reporting agency that furnished the report (Experian).
   - Statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken.
   - Notice of the consumer's right to obtain a free copy of a consumer report from Experian under 15 U.S.C. § 1681j within a 60-day period.
   - Notice of the consumer's right to dispute with Experian under 15 U.S.C. § 1681i the accuracy or completeness of any information in the report.
2. **Numerical Credit Score Disclosure (15 U.S.C. § 1681m(a)(2), 15 U.S.C. § 1681g(f)(1)(B)–(E), (2)):**
   - Disclosed in written or electronic form.
   - The numerical Experian credit score used in taking the adverse action.
   - Range of possible credit scores under the model used.
   - Date on which the credit score was created.
   - Name of the entity that provided the credit score or credit file (Experian).
   - All key factors that adversely affected the credit score in the model used, listed in order of importance based on their effect on the score, including the enquiries factor.
3. **Separation of Reasons:**
   - Score key factors represent reasons adversely affecting the credit score in the scoring model (15 U.S.C. § 1681g(f)(2)(B)) and must not be substituted for or conflated with the creditor's actual underwriting principal denial reasons (four overdrafts in six months, 48% DTI); the two reason sets must remain in distinct, labeled data fields.

### exceptions
- **Score Factor Numerical Limitation Exception (15 U.S.C. § 1681g(f)(1)(C), 15 U.S.C. § 1681g(f)(9)):**
  - While key factors are generally capped at no more than 4, if a key factor adversely affecting the score consists of the number of enquiries, that factor must be included in the disclosure without regard to the numerical limitation.
  - Because enquiries was the 5th score factor, it must be included as the 5th disclosed factor. A 5th factor that is not enquiries would not qualify for this exception.

### controls
- Prior to report access, identify and record the consumer, product, application, and listed credit transaction extension purpose (15 U.S.C. § 1681b(a)(3)(A)).
- Preserve an immutable decision trace showing the application timestamp, denial decision timestamp, report and score inputs used, and decision causal rules.
- Log the complete Experian credit score payload (numerical score, model range, score creation date, provider name, ranked key factors, and verification that enquiries is included as the 5th factor).
- Maintain two separate labeled data fields: creditor actual principal denial reasons and score key factors.
- Store a copy of the rendered notice, delivery channel, and delivery timestamp.
- Hold notice release for coordination with separate Regulation B review; do not release a combined notice until the separate Regulation B rule is loaded.

### unresolved_facts
- Exact contact details (full address and toll-free telephone number) for Experian.
- Exact numerical credit score, model score range, score creation date, and exact descriptions of the top 4 score key factors from Experian.
- Selected delivery channel (written mail vs. electronic delivery) and delivery records.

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
- **Regulation B Package / Legal Review:** Hand off for review of Regulation B adverse action requirements, principal denial reason determination and disclosure (four overdrafts in six months, 48% DTI), applicable notification deadlines, and rules governing single-document combination of Regulation B and FCRA notices.
- **State Law Counsel:** Hand off for review of any applicable state-specific credit reporting or adverse action notice requirements.