### Decision Summary
1. **May the creditor ask marital status?** **Yes.** Under 12 CFR § 1002.5(d)(1), a creditor is prohibited from inquiring about marital status only for individual, unsecured credit (unless a community property exception applies). Because this application is for secured credit (secured by the applicant's certificate of deposit), the creditor is permitted to inquire about marital status.
2. **May the creditor use the proposed choices?** **No.** Under 12 CFR § 1002.5(d)(1), if a creditor inquires about marital status, it "shall use only the terms married, unmarried, and separated." Offering "Single," "Divorced," or "Widowed" as selectable options violates this requirement.

---

### Exact Required Product Changes
* **Dropdown / Selection Options (Mandatory Legal Duty):** Update the application field choices to strictly and exclusively provide:
  * **Married**
  * **Unmarried**
  * **Separated**
* **Explanatory Helper Text (Permissible / Prudent Control):** The product may add microcopy/helper text clarifying that *"The category unmarried includes single, divorced, and widowed persons"* (12 CFR § 1002.5(d)(1); 12 CFR § 1002.2(u)).
* **Spouse Inquiries:** Maintain the current form's omission of spouse-specific inquiries. Under 12 CFR § 1002.5(c)(1), requesting spouse information is prohibited unless a specific exception in § 1002.5(c)(2) applies (none apply here, as the loan is individual, solely secured by the applicant's CD, and does not rely on spousal income or property).

---

### Concrete Next Steps
1. **Product / Engineering:** Update the marital status UI component and backend validation schema to accept only `Married`, `Unmarried`, and `Separated`.
2. **Design & Content:** Add standard explanatory helper text for `Unmarried` to reduce applicant confusion.
3. **Legal Review:** Counsel should review and sign off on the staging UI and verify that data storage pipelines do not capture or infer prohibited granular categories.

*(Note: Prepared for internal in-house legal and product discussions; does not constitute formal legal advice or substitute for counsel's review.)*