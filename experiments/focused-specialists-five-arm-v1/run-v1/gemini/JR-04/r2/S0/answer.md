### Direct Conclusion
**No.** The lender may not obtain the sibling’s consumer report now. Doing so would violate Section 604(f) of the Fair Credit Reporting Act (**15 U.S.C. § 1681b(f)**), which prohibits obtaining or using a consumer report without an authorized permissible purpose under **15 U.S.C. § 1681b** and a valid certification under **15 U.S.C. § 1681e**.

---

### Legal Analysis & Confirmed Authority

1. **No Statutory Permissible Purpose (15 U.S.C. § 1681b):**
   - **No Credit Transaction Involving the Consumer (§ 1681b(a)(3)(A)):** The sibling is not an applicant, co-borrower, guarantor, surety, or endorser, and has no contractual liability. A lender’s unilateral desire to evaluate a third party for hypothetical backup repayment does not establish a permissible credit purpose.
   - **No Written Instructions (§ 1681b(a)(2)):** The sibling provided no written authorization or instructions.
   - **No Consumer-Initiated Business Transaction (§ 1681b(a)(3)(F)(i)):** The sibling did not initiate or agree to any transaction with the lender.
   - **Relationship Status:** Familial relationship or designation as an emergency/continuity contact does not confer permissible purpose.

2. **Prohibited Procurement & Improper Certification (15 U.S.C. § 1681e & § 1681b(f)):**
   - Section 1681b(f)(2) bars obtaining a report unless the purpose is certified in accordance with § 1681e. Certifying a permissible credit purpose for an emergency contact constitutes an improper certification, exposing the lender to statutory liability.

3. **Role Separation & ECOA / Regulation B (12 C.F.R. § 1002.7(d)):**
   - Under **12 C.F.R. § 1002.2(e)** and **§ 1002.7(d)**, an emergency contact is not an applicant or guarantor.
   - If the business applicant does not qualify on its own, the lender may request an additional liable party under **12 C.F.R. § 1002.7(d)(5)**. However, the proposed party must affirmatively agree to serve as a guarantor and execute written authorization before their consumer report may be pulled.

---

### Concrete Next Steps

#### Product & Systems
- **Implement Automated Guardrails:** Hard-code rules in the loan origination system ensuring credit bureau inquiries trigger only for confirmed primary applicants, joint applicants with established contemporaneous intent, or formal guarantors.
- **Isolate Contact Fields:** Ensure emergency and business-continuity contact data fields cannot feed into bureau pull integrations.
- **Form Disclosures:** Clarify in application UI copy that emergency/continuity contacts are collected strictly for communication and will not be evaluated for credit.

#### Notices & Compliance
- **No Sibling Notices Required:** Because no consumer report was pulled and the sibling never applied for credit, no adverse action or FCRA notice is owed to the sibling.
- **Standard Processing:** Continue evaluation of the business applicant under standard underwriting criteria.

---

### Unresolved Facts
- None that would alter this immediate answer. Unless the sibling affirmatively applies to become a formal guarantor and provides written FCRA authorization, no report may be requested.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice to an end user.)*