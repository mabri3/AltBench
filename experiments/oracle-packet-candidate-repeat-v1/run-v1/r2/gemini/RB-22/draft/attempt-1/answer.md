**Decision Summary**
1. **May the creditor ask marital status?** Yes. Because the loan is secured (collateralized by the applicant's certificate of deposit), Regulation B permits an inquiry into marital status.
2. **May the creditor use the proposed choices?** No. The proposed choices ("Single," "Married," "Divorced," "Widowed") violate Regulation B, which strictly restricts permissible marital status terms.

---

### Legal Authority & Analysis (Regulation B)
* **Permissibility of Inquiry (12 CFR § 1002.5(d)(1)):** A creditor is generally prohibited from inquiring about marital status for individual, unsecured credit. However, if an applicant applies for credit that is secured (here, secured by the applicant's own CD), the creditor is legally permitted to inquire about marital status.
* **Mandated Terminology (12 CFR § 1002.5(d)(1)):** When inquiring about marital status, the creditor **must only** use the following three designated terms:
  1. **"Married"**
  2. **"Unmarried"** (which encompasses single, divorced, and widowed individuals)
  3. **"Separated"**
  Offering "Single," "Divorced," or "Widowed" as options on the application form is a direct regulatory violation.

---

### Exact Required Product Change
* **Form Field & Schema Update:** Modify the application options so the applicant can only select from:
  * `Married`
  * `Unmarried`
  * `Separated`
* **Spouse Inquiries:** Do not add questions requesting information about a spouse. Because this is an individual application secured solely by the applicant's own asset with no spousal involvement, signature, or property reliance, requesting spouse information is not required.

---

### Legal Duties vs. Prudent Controls
* **Legal Duty (Mandatory):** Restrict marital status options strictly to "Married," "Unmarried," and "Separated."
* **Prudent Control (Recommended):** Include helper text stating: *"Unmarried includes single, divorced, and widowed persons"* (consistent with official staff interpretations) to prevent applicant confusion.

---

### Concrete Next Steps
1. **Product / Engineering:** Update the UI component and backend schema validation to allow only the three required options.
2. **Notices / Microcopy:** Add standard clarification text explaining what "Unmarried" encompasses.
3. **Legal Review:** Counsel should sign off on the revised staging form UI and verify that backend data pipelines do not infer or collect granular marital sub-categories.

*(Note: Prepared for internal in-house product counsel discussion; does not constitute formal legal advice or substitute for counsel's review.)*