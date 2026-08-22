### Legal & Product Conclusion
**Yes.** The lender may evaluate the spouse as an additional guarantor and obtain the consumer report. 

The evaluation complies with Regulation B (§ 1002.7(d)) because the lender evaluated the required owner-guarantor first, documented the deficiency under neutral standards, and did not require the spouse to serve as the additional guarantor. The report pull complies with the Fair Credit Reporting Act (FCRA, 15 U.S.C. § 1681b(a)(2) and § 1681b(f)) because the spouse provided written instructions authorizing the report for the guarantor evaluation.

---

### Person & Role Analysis
* **Primary Applicant**: Closely held company (business entity requesting business credit).
* **Required Business Guarantor**: 40% owner (evaluated under a neutral policy based on business ownership).
* **Proposed Additional Guarantor**: Owner's spouse (voluntarily selected by the owner and affirmatively agreeing to be evaluated; not a contemporaneous joint applicant for the underlying loan).
* **Consumer Report Subject**: Spouse (authorizing the report specifically for the guarantor evaluation).

---

### Regulatory Analysis

1. **Equal Credit Opportunity Act (ECOA) / Regulation B (§ 1002.7(d))**:
   * **Business Owner Guarantee**: Under 12 C.F.R. § 1002.7(d)(6) (Official Interpretation cmt. 7(d)(6)-1), a creditor may require personal guarantees from shareholders of a closely held entity based on their ownership relationship.
   * **Sequential Evaluation & Additional Parties**: Under § 1002.7(d)(1), (d)(5), and cmt. 7(d)(6)-2, a lender cannot automatically require a guarantor's spouse to guarantee. However, if the required owner-guarantor does not meet neutral creditworthiness standards alone, the lender may require an additional qualified guarantor.
   * **Spouse as Permitted Additional Party**: Under § 1002.7(d)(5) and cmt. 7(d)(5)-1, an applicant's or guarantor's spouse may serve as the additional party, provided the creditor does not mandate that the spouse be the additional party and evaluates the spouse under the same neutral eligibility standards. Here, the lender evaluated the 40% owner first, documented that the owner did not qualify alone, allowed any qualified third party, and the spouse affirmatively agreed to be evaluated.

2. **Fair Credit Reporting Act (FCRA) (15 U.S.C. §§ 1681b & 1681e)**:
   * **Permissible Purpose**: Under 15 U.S.C. § 1681b(a)(2), a consumer reporting agency may furnish a consumer report *"in accordance with the written instructions of the consumer to whom it relates."* Marriage alone does not create a permissible purpose, but the spouse's express written authorization tied to the guarantor evaluation establishes an authorized purpose.
   * **User Purpose & Certification Limits**: Under 15 U.S.C. §§ 1681b(f) and 1681e(a), a user must obtain and use a consumer report only for an authorized purpose and certify that purpose. Because the report is procured and used solely for the authorized guarantor evaluation, obtaining the report is lawful.

---

### Concrete Product & Operational Next Steps

* **Product Flow & Controls**:
  * Retain a timestamped record establishing the sequential workflow: (1) evaluation and documented credit deficiency of the 40% owner alone, (2) the owner's selection of the additional guarantor, and (3) the spouse's affirmative agreement to be evaluated as guarantor.
  * Store the spouse's electronic or written FCRA authorization in the audit trail before calling the consumer reporting agency (CRA) API.
  * Evaluate the spouse using the identical neutral underwriting standards applied to other additional guarantors without imposing marital-status-based criteria.
* **Documentation & Closing**:
  * If the spouse is approved, ensure closing documentation routes the spouse to execute a personal guarantee agreement only, keeping the spouse distinct from a direct borrower or joint applicant.
* **In-House Lawyer Review**:
  * Confirm that the lender's user agreement and prospective user certifications with the CRA (§ 1681e(a)) include pulls under § 1681b(a)(2) written instructions for prospective guarantors.
  * Verify that operations does not maintain automated forms or default rules requiring spousal joinder for closely held commercial loans.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice to an end user.)*