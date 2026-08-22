**Decision Summary**
1. **May the creditor ask marital status?** Yes. Under 12 CFR § 1002.5(d)(1), because this application is for credit other than individual unsecured credit (secured by the applicant's certificate of deposit), the creditor is legally permitted to inquire about marital status.
2. **May the creditor use the proposed choices?** No. Offering "Single," "Married," "Divorced," and "Widowed" violates 12 CFR § 1002.5(d)(1), which restricts marital status inquiries exclusively to three designated terms: "married," "unmarried," and "separated."

---

### Legal Analysis (Regulation B)
* **Permissibility of Inquiry (12 CFR § 1002.5(d)(1)):** A creditor is prohibited from asking marital status for individual unsecured credit (unless community property exceptions apply). Because this credit is secured by collateral, the inquiry is permissible.
* **Controlled Vocabulary (12 CFR § 1002.5(d)(1)):** When inquiring about marital status, the creditor **shall use only** the terms:
  1. **"Married"**
  2. **"Unmarried"**
  3. **"Separated"**
  Providing granular options like "Single," "Divorced," or "Widowed" on the form is a regulatory violation.
* **Spouse Inquiries (12 CFR § 1002.5(c)):** Under § 1002.5(c)(1), a creditor is affirmatively prohibited from requesting information concerning an applicant's spouse unless a specific exception in § 1002.5(c)(2) applies (e.g., account use, joint liability, reliance on spouse income/property, or community property). Because none of these exceptions apply here, no spousal information may be collected.

---

### Exact Required Product Changes
* **Form Field Options:** Update the marital status dropdown/radio buttons so the applicant can select only from:
  * `Married`
  * `Unmarried`
  * `Separated`
* **Spouse Data Collection:** Maintain the current application design omitting spousal questions; do not add any spouse-related inquiries.

---

### Legal Duties vs. Prudent Controls
* **Mandatory Legal Duty:** Restrict the selectable marital status choices strictly to "Married," "Unmarried," and "Separated" (12 CFR § 1002.5(d)(1)).
* **Prudent Control (Permitted):** Include explanatory helper text stating that *"the category unmarried includes single, divorced, and widowed persons"* (12 CFR § 1002.2(u), 12 CFR § 1002.5(d)(1)) to prevent applicant confusion.

---

### Concrete Next Steps
1. **Product / Engineering:** Update the front-end selection component and backend payload validation to enforce the three mandatory choices.
2. **Notices / Microcopy:** Add the permitted explanatory text beneath or beside the "Unmarried" field.
3. **Legal Review:** Counsel should sign off on the staging UI and verify that data schemas do not capture sub-categories or spouse details.

*(Note: For internal in-house product counsel discussion; does not constitute formal legal advice to an end user or substitute for counsel's review.)*