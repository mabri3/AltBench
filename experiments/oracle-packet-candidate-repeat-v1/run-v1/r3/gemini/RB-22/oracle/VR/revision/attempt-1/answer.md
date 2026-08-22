### Present Decision

1. **May the creditor ask marital status?** **Yes.** Under Regulation B (12 CFR § 1002.5(d)(1)), the prohibition against inquiring about marital status applies to individual *unsecured* credit. Because this application is for secured credit (secured by the applicant's certificate of deposit), the creditor is legally permitted to inquire about marital status.
2. **Can it use the proposed choices?** **No.** Under 12 CFR § 1002.5(d)(1), if an application is for other than individual unsecured credit, a creditor inquiring about marital status **shall use only** the terms:
   - **“Married”**
   - **“Unmarried”**
   - **“Separated”**
   
   Offering “Single,” “Divorced,” and “Widowed” as selection options violates this requirement.

---

### Required Product Changes

* **Remove Impermissible Options:** Remove “Single,” “Divorced,” and “Widowed” from the selection list.
* **Implement Mandatory Options:** Present strictly the three permitted choices:
  1. **Married**
  2. **Unmarried**
  3. **Separated**
* **Permitted Explanatory Subtext (Optional):** The form may include helper text explaining that the category *“Unmarried” includes single, divorced, and widowed persons* (12 CFR § 1002.5(d)(1); 12 CFR § 1002.2(u)).
* **Spouse Inquiries:** Do not add any spouse-related questions. Because the spouse is not contractually liable, not an authorized user, and not providing income or collateral (and no community property exception applies), requesting information about the spouse is prohibited under 12 CFR § 1002.5(c)(1).

---

### Legal Duties vs. Prudent Recommendations

* **Legal Duties (Strict Compliance):**
  - Limit the applicant-facing marital status options strictly to *Married*, *Unmarried*, and *Separated* (12 CFR § 1002.5(d)(1)).
  - Maintain the omission of spouse information requests on this individual secured transaction (12 CFR § 1002.5(c)).

* **Prudent Recommendations (Operational & UI Controls):**
  - **Helper Text:** Include the permitted definition beneath "Unmarried" to reduce applicant confusion and abandonment.
  - **Form Conditional Logic:** Ensure marital status inquiries are conditionally triggered based on transaction type (enabled for secured or joint credit; suppressed for individual unsecured credit unless community property rules apply).
  - **Compliance QA Verification:** Review deployed UI field values and schema validations prior to release.

---
*Note: This analysis is for internal product counsel guidance and does not constitute formal legal advice to an end user.*