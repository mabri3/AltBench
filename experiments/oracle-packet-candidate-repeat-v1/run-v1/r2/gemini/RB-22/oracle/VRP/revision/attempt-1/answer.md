**Decision Summary**
1. **May the creditor ask marital status?** Yes. Because the loan is secured by the applicant's own certificate of deposit (i.e., other than individual unsecured credit), Regulation B permits the creditor to inquire about marital status (12 CFR § 1002.5(d)(1)).
2. **May the creditor use the proposed choices?** No. The proposed choices ("Single," "Married," "Divorced," "Widowed") violate Regulation B. When inquiring about marital status, the creditor is strictly limited to using only three terms: **"Married,"** **"Unmarried,"** and **"Separated"** (12 CFR § 1002.5(d)(1)).

---

### Legal Authority & Analysis
* **Permissibility of Inquiry (12 CFR § 1002.5(d)(1)):** A creditor cannot inquire about marital status for individual unsecured credit (unless community property exceptions apply). For any application for *other than individual unsecured credit*—such as this individual secured loan—a marital status inquiry is expressly permitted.
* **Mandated Terminology (12 CFR § 1002.5(d)(1) & § 1002.2(u)):** A creditor inquiring about marital status "shall use only the terms married, unmarried, and separated." Offering granular options like "Single," "Divorced," or "Widowed" is a regulatory violation. Under § 1002.2(u), "unmarried" legally encompasses single, divorced, and widowed individuals.
* **Spouse Inquiries (12 CFR § 1002.5(c)(1)-(2)):** The proposed form correctly omits questions regarding a spouse. Because the spouse will not use the account, sign the note, or provide property/income, none of the permissible exceptions in § 1002.5(c)(2) apply. Under § 1002.5(c)(1), requesting spouse information on this application is affirmatively prohibited.

---

### Exact Required Product Changes
1. **Form Field & Schema Update (Mandatory Legal Duty):**
   * Remove "Single," "Divorced," and "Widowed."
   * Restrict selection options strictly to:
     * `Married`
     * `Unmarried`
     * `Separated`
2. **Preserve Omission of Spousal Inquiries (Mandatory Legal Duty):**
   * Do not add any fields or questions requesting information concerning a spouse or former spouse.

---

### Prudent Controls (Recommended)
* **Clarifying Microcopy:** Add optional helper text beside the field: *"The category 'unmarried' includes single, divorced, and widowed persons."* (Explicitly permitted under 12 CFR § 1002.5(d)(1)).

---

### Concrete Next Steps
1. **Product / Engineering:** Update the application UI dropdown/radio group and backend validation schema to permit only `Married`, `Unmarried`, and `Separated`.
2. **Microcopy:** Implement the permitted explanatory text to prevent applicant confusion.
3. **Legal Review:** In-house counsel should review the staging UI and verify that data storage pipelines capture only the three compliant values.

*(Note: Prepared for internal in-house product counsel discussion; does not constitute formal legal advice or substitute for counsel's review.)*