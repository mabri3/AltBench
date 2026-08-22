**Conclusion: No.** You may not automatically treat the spouse as a guarantor, pull the spouse’s consumer report, or decline the application based on that report. Doing so violates both the Equal Credit Opportunity Act (ECOA) / Regulation B and the Fair Credit Reporting Act (FCRA).

---

### Key Legal & Regulatory Issues

1. **Unlawful Spousal Guarantee Requirement (ECOA / Regulation B)**
   * **Confirmed Authority (§ 1002.7(d)(1)):** A creditor cannot require the signature of an applicant’s spouse (or any other person) on any credit instrument if the applicant qualifies individually under the creditor’s standards of creditworthiness. 
   * **Confirmed Authority (§ 1002.7(d)(5)):** Even if an applicant fails to qualify individually and personal liability of an additional party is required, the creditor may request a guarantor/cosigner but **cannot require** that the spouse be that additional party.
   * **Confirmed Authority (§ 1002.7(d)(6) & Staff Commentary):** While creditors may require personal guarantees from business principals/officers, they cannot automatically require spousal guarantees. Because the owner applied for individual credit and has not been evaluated as unqualified, automatically designating the non-applicant spouse as a guarantor violates § 1002.7(d).

2. **Lack of Permissible Purpose to Pull Credit Report (FCRA)**
   * **Confirmed Authority (15 U.S.C. §§ 1681b(a)(2), (a)(3)(A), and 1681b(f)):** A user may obtain a consumer report only for an authorized permissible purpose (e.g., written instructions of the consumer under § 1681b(a)(2) or in connection with a credit transaction involving an extension of credit to that consumer under § 1681b(a)(3)(A)).
   * **Application to Facts:** Because the spouse did not apply for credit, did not agree to guarantee the loan, and provided no written authorization, the lender lacks a permissible purpose under § 1681b to procure the spouse’s consumer report. Obtaining it violates § 1681b(f).

3. **Adverse Action Deficiencies (ECOA & FCRA)**
   * **Confirmed Authority (§ 1002.9 & 15 U.S.C. § 1681m):** Denying the loan based on the spouse's credit report would constitute adverse action based on impermissibly obtained information and an unlawful eligibility condition, creating dual exposure under Regulation B notice rules (§ 1002.9(a)(3) business credit rules) and FCRA adverse action disclosures (§ 1681m(a)).

---

### Unresolved Facts & Assumptions
* **Assumption:** The applicant is applying for individual unsecured or business-secured credit without relying on community property management powers under state law (e.g., 12 C.F.R. § 1002.7(d)(3)). *(Note: Even in community property states, § 1002.7(d)(3) allows signatures solely on instruments necessary to access community collateral/assets after individual qualification review, not an automatic spousal guarantee or unauthorized credit pull).*

---

### Actionable Next Steps

* **Product & Engineering:**
  1. **Disable Auto-Guarantor & Auto-Pull Logic:** Remove any workflow rule that automatically adds spouses as co-applicants/guarantors or triggers a bureau pull for non-applicant spouses.
  2. **Implement Step-by-Step Underwriting:**
     * Evaluate the sole proprietor's creditworthiness individually first.
     * If the applicant is not qualified individually, provide the option to offer a guarantor or additional collateral, ensuring the borrower may select any qualified third party (§ 1002.7(d)(5)).
  3. **Capture Explicit Written Consent:** Ensure no consumer report is ordered on any prospective guarantor without prior explicit, verifiable authorization and completed guarantor onboarding.

* **Notices & Operations:**
  1. Ensure adverse action workflows comply with business-credit notice rules under 12 C.F.R. § 1002.9(a)(3) (differentiating businesses with gross revenues $\le \$1\text{M}$ vs. $> \$1\text{M}$).
  2. Ensure FCRA adverse action notices (§ 1681m) are only generated for validly obtained consumer reports used in adverse determinations.

* **Legal Counsel Review:**
  1. Audit recent sole proprietor application pipelines to assess whether unauthorized spousal credit pulls or spousal guarantee mandates have occurred.
  2. Review state-specific community property and signature rules (§ 1002.7(d)(2)–(4)) if extending credit secured by jointly held assets.

*(Note: This analysis is provided for internal product design and regulatory assessment and does not constitute formal legal advice to an end user.)*