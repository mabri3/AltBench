### Decision Summary
1. **May the creditor ask marital status?** **Yes.** Under 12 CFR § 1002.5(d)(1), while marital status inquiries are prohibited for individual unsecured credit, a creditor is permitted to inquire about marital status when credit is other than individual unsecured credit (here, individual credit secured by the applicant's certificate of deposit).
2. **May the creditor use the proposed choices?** **No.** Under 12 CFR § 1002.5(d)(1), when inquiring about marital status, the creditor *shall use only* the terms **"Married,"** **"Unmarried,"** and **"Separated."** Providing "Single," "Divorced," or "Widowed" as distinct selectable options violates the rule.

---

### Exact Required Product Changes
* **Field Options / Controlled Vocabulary:** Update the application field to strictly restrict selectable options to:
  * `Married`
  * `Unmarried`
  * `Separated`
* **Spouse Inquiries:** Do not add questions requesting information about a spouse. Under 12 CFR § 1002.5(c)(1)–(2), requesting spouse information is prohibited unless a specific exception applies (such as account use, contractual liability, reliance on spousal income/property, or community property). None apply to this individual CD-secured loan.

---

### Legal Duties vs. Prudent Controls
* **Mandatory Legal Duty:** Restrict the selectable response terms strictly to "Married," "Unmarried," and "Separated" (12 CFR § 1002.5(d)(1)).
* **Prudent Control (Permitted):** Add helper text/microcopy beneath the field stating: *"The category 'Unmarried' includes single, divorced, and widowed persons."* This explanatory text is expressly permitted under 12 CFR § 1002.5(d)(1) and 12 CFR § 1002.2(u).

---

### Concrete Next Steps
1. **Product / Engineering:** Update the UI input component and backend schema validation to enforce the three permissible values exclusively.
2. **Notices / Microcopy:** Implement the permitted explanatory text for the "Unmarried" option to prevent applicant drop-off or confusion.
3. **Lawyer Review:** In-house counsel should verify the revised staging UI and confirm that downstream systems do not collect, request, or infer prohibited marital sub-categories or spouse details.

*(Note: Prepared for internal in-house product counsel discussion; does not constitute formal legal advice or substitute for counsel's review.)*