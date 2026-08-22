**Decision Summary**
1. **May the creditor ask marital status?** Yes. Under 12 CFR § 1002.5(d)(1), because the application is for secured credit (collateralized by the applicant's certificate of deposit) rather than individual unsecured credit, the creditor is permitted to inquire about marital status.
2. **May the creditor use the proposed choices?** No. Under 12 CFR § 1002.5(d)(1), when inquiring about marital status, the creditor *shall use only the terms married, unmarried, and separated*. Offering “Single,” “Married,” “Divorced,” or “Widowed” violates this mandatory requirement.

---

### Material Legal & Product Analysis
* **Permissibility of Inquiry (12 CFR § 1002.5(d)(1)):** A creditor cannot inquire about marital status for individual unsecured credit (outside community property exceptions). Because this loan is secured by the applicant's CD, inquiry is permitted.
* **Mandatory Response Terms (12 CFR § 1002.5(d)(1)):** When marital status is requested, the rule restricts selectable terms strictly to:
  1. **Married**
  2. **Unmarried**
  3. **Separated**
* **Spouse Inquiries Prohibited (12 CFR § 1002.5(c)(1), (2)):** Under § 1002.5(c)(1), a creditor is affirmatively prohibited from requesting information concerning an applicant's spouse unless a specific exception in § 1002.5(c)(2) applies (e.g., authorized user, contractual liability, reliance on spouse's income/property, or community property state). Under the fixed facts, none of these exceptions apply, so no spouse inquiries may be added.

---

### Exact Product Changes
* **Field Options Update (Mandatory Legal Duty):** Update the marital status input schema and UI so the applicant can select only from:
  * `Married`
  * `Unmarried`
  * `Separated`
* **No Spouse Data Fields (Mandatory Legal Duty):** Maintain the application flow without any spouse information requests, as none of the § 1002.5(c)(2) exceptions are satisfied.
* **Helper Text / Microcopy (Prudent Control):** Under 12 CFR § 1002.5(d)(1) and § 1002.2(u), a creditor may provide explanatory copy. It is recommended to include helper text stating: *“Unmarried includes single, divorced, and widowed persons.”*

---

### Concrete Next Steps
1. **Product / Engineering:** Update the front-end drop-down/radio buttons and backend payload validation to accept exclusively `Married`, `Unmarried`, and `Separated`.
2. **Microcopy / UX:** Add the optional helper text clarifying the scope of `Unmarried`.
3. **Counsel Review:** Verify that staging forms and downstream data schemas enforce the three-term limitation and do not ingest or infer granular sub-categories.