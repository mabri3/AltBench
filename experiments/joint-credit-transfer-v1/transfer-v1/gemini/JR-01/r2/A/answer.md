**Conclusion**
Yes. The lender may evaluate the spouse and obtain the consumer report.

Under the Equal Credit Opportunity Act (ECOA) / Regulation B and the Fair Credit Reporting Act (FCRA), the facts satisfy both the substantive non-discrimination / signature rules and the permissible purpose requirements.

---

### 1. Material Legal Analysis

#### A. ECOA & Regulation B (§ 1002.7(d))
* **Neutral Policy on Business Owners**: A creditor may require personal guarantees of substantial owners/shareholders of a closely held corporation based on their relationship to the business under a neutral policy (12 C.F.R. § 1002.7(d)(6), Official Staff Commentary 7(d)(6)-1).
* **Guarantor Spousal Protection**: Regulation B bars a creditor from automatically requiring the signature of a guarantor’s spouse just as it bars requiring the signature of an applicant’s spouse (Official Staff Commentary 7(d)(6)-2; § 1002.7(d)(1), (d)(6)).
* **Additional Parties (§ 1002.7(d)(5))**: When an applicant or required guarantor does not individually qualify under neutral creditworthiness standards, the creditor may require an additional guarantor. While the lender cannot mandate that the spouse be that additional party, the applicant’s spouse **may volunteer or serve as the additional party** so long as the creditor applies the same neutral eligibility standards (12 C.F.R. § 1002.7(d)(5); Official Staff Commentary 7(d)(5)-1).
* **Application to Facts**: The lender evaluated and documented that the 40% owner did not qualify alone, permitted any qualified additional guarantor, did not require spouses as a class, and the owner freely selected the spouse. Because the spouse affirmatively agreed to be evaluated under standard neutral criteria, evaluating the spouse does not violate § 1002.7(d).

#### B. FCRA Permissible Purpose & Certification (15 U.S.C. §§ 1681b & 1681e)
* **Permissible Purpose (§ 1681b(a)(2))**: The lender has an express statutory permissible purpose to obtain the spouse’s consumer report pursuant to the **written instructions of the consumer** to whom the report relates (15 U.S.C. § 1681b(a)(2)).
* **Credit Transaction Context (§ 1681b(a)(3)(A))**: Evaluating a prospective guarantor who has affirmatively agreed to be considered also aligns with credit underwriting purposes, but reliance on clear written instructions (§ 1681b(a)(2)) provides the most robust statutory footing.
* **Permissible Purpose Certification (§ 1681b(f), § 1681e)**: The lender must have certified its permissible purpose to the consumer reporting agency (CRA) and must ensure the report is procured and used solely for the certified purpose (evaluating the guarantor application).

---

### 2. Distinguishing Confirmed Authority from Inferences & Product Assumptions

* **Confirmed Authority**:
  * Reg B permits voluntary spousal guarantees after documenting that the primary party does not qualify alone, provided the creditor does not require the spouse as the additional party (§ 1002.7(d)(5), Comments 7(d)(5)-1, 7(d)(6)-2).
  * 15 U.S.C. § 1681b(a)(2) authorizes consumer reports pulled pursuant to the consumer's written instructions.
* **Inferences / Operational Assumptions**:
  * It is assumed that the spouse's "written instructions" satisfy E-SIGN / UETA standards (if captured electronically) and clearly identify the lender and the specific evaluation purpose.
  * It is assumed that the 40% ownership threshold and guarantor evaluation criteria are applied consistently without disparate impact or treatment across prohibited bases.

---

### 3. Concrete Next Steps & Action Items

1. **Product / Workflow**:
   * Ensure the credit bureau API call is logged under the appropriate permissible purpose certification code (e.g., consumer written consent / credit underwriting).
   * Restrict access to and downstream use of the spouse’s credit report strictly to this guarantor underwriting decision.
2. **Notices & Adverse Action Readiness**:
   * If the spouse is rejected or the loan is declined / conditioned based on the spouse's report, ensure the product workflow is configured to generate the required FCRA adverse action notice (§ 1681m) containing CRA contact information and credit score disclosures, as well as applicable ECOA/Reg B notices (§ 1002.9).
3. **Documentation & Compliance Audit Trail**:
   * Retain the contemporaneous credit file documentation demonstrating:
     1. The initial neutral evaluation and documented shortfall of the 40% owner.
     2. The owner's unconstrained choice of the additional guarantor.
     3. The spouse's affirmative agreement and timestamped written authorization.
4. **Counsel Review**:
   * Review the written instruction / authorization language to ensure it explicitly covers consumer reporting inquiries for guarantor evaluation.
   * Verify alignment between the lender’s CRA subscriber agreement certifications and the automated pull flow.

*(Note: This analysis is provided for internal product counseling and compliance design purposes and does not constitute formal legal advice to an end user.)*