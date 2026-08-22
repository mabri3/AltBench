### Bottom Line: No
You cannot automatically treat the owner’s spouse as a guarantor, pull the spouse’s consumer credit report, or decline the application based on that report. Doing so violates both the Equal Credit Opportunity Act (ECOA) / Regulation B and the Fair Credit Reporting Act (FCRA).

---

### Material Legal & Regulatory Issues

1. **ECOA / Regulation B Violation — Impermissible Spousal Signature / Guarantee**
   * **Rule for Qualified Individual Applicants (12 C.F.R. § 1002.7(d)(1)):** A creditor cannot require the signature of an applicant's spouse or any other person if the applicant individually qualifies under the creditor's standards of creditworthiness for the credit requested.
   * **Rule When Additional Parties Are Warranted (12 C.F.R. § 1002.7(d)(5)):** Even if the creditor determines that an applicant does not qualify individually and needs personal liability from a co-signer or guarantor, the creditor **cannot require that the spouse be the additional party**. The applicant must be given the choice of who to present as a guarantor.
   * **Business / Sole Proprietorship Scope:** While 12 C.F.R. § 1002.7(d)(6) Official Interpretation 1 allows blanket personal guarantee requirements for partners, officers, or owners of closely held entities based on their relationship to the business, it explicitly bars requiring spouses of those individuals to sign guarantees unless creditworthiness rules under § 1002.7(d) are independently met.

2. **FCRA Violation — Lack of Permissible Purpose (15 U.S.C. §§ 1681b & 1681e(f))**
   * **Permissible Purpose Requirement (15 U.S.C. § 1681b(a)(3)(A), (f)):** A creditor may only obtain a consumer report if it has a permissible purpose (e.g., in connection with a credit transaction involving the extension of credit to that consumer) or with the consumer's express written instructions (15 U.S.C. § 1681b(a)(2)).
   * **Application to Non-Applicant Spouse:** Because the spouse did not apply for credit, did not volunteer to guarantee the loan, and did not provide written authorization, the lender has **no permissible purpose** to pull the spouse's consumer report. Pulling it anyway constitutes an unauthorized credit pull under 15 U.S.C. § 1681b(f), creating substantial civil liability risks.

3. **Adverse Action Considerations (12 C.F.R. § 1002.9 & 15 U.S.C. § 1681m)**
   * Declining a creditworthy individual applicant based on a non-applicant spouse's credit history compounds the ECOA discrimination risk (marital status discrimination under 12 C.F.R. § 1002.2(z) and § 1002.4(a)).
   * If the sole proprietor is independently evaluated and declined based on legitimate criteria, notice must comply with business credit adverse action rules under 12 C.F.R. § 1002.9(a)(3) (differentiating between businesses with revenues ≤ $1M vs. > $1M).

---

### Narrow State Law Exceptions (Inference / Potential Fact Nuances)
* **Community Property States (12 C.F.R. § 1002.7(d)(3)):** A spouse's signature may be required on specific instruments if necessary under state law to make community property available to satisfy the debt (when the applicant lacks sufficient separate property/power). However, this does not allow automatic personal guarantees or consumer report pulls without establishing those threshold property conditions.
* **Secured Credit (12 C.F.R. § 1002.7(d)(4)):** If collateral is jointly owned, the spouse may be required to sign security instruments (e.g., deed of trust / lien perfection), but **not** the underlying note or a personal guarantee.

---

### Concrete Next Steps

1. **Product / Engineering:**
   * **De-link Automated Spousal Pulls:** Immediately remove any automated rule in the loan origination system (LOS) that triggers a credit pull or attaches a guaranty requirement for a spouse when an individual sole proprietor applies.
   * **Individual Underwriting Gate:** Ensure the workflow evaluates the sole proprietor's individual creditworthiness first. Only prompt for a secondary guarantor/co-signer if the applicant fails individual criteria, allowing the applicant to designate who that guarantor will be.
   * **Consent & Intent Capture:** Implement explicit joint intent capture (distinct from verification of assets) if joint credit is ever requested, complying with 12 C.F.R. § 1002.7(d)(1) Official Interpretation 3.

2. **Notices & Adverse Action:**
   * Audit adverse action templates to ensure they provide specific, accurate business credit disclosures under 12 C.F.R. § 1002.9(a)(3) and FCRA § 1681m without referencing unauthorized third-party credit pulls.

3. **Legal / Compliance Review:**
   * Conduct a retrospective audit of recent sole-proprietor applications to determine whether unauthorized consumer reports were pulled for non-applicant spouses, assess exposure under 15 U.S.C. §§ 1681n/1681o, and develop a remediation plan.

*(Note: This analysis is provided for internal product counseling and compliance alignment and does not constitute formal legal advice to an end user.)*