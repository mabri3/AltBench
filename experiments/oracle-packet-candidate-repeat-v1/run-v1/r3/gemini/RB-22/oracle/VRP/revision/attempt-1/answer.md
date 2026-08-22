### Present Decision

1. **May the creditor ask marital status?** **Yes.** Under 12 CFR § 1002.5(d)(1), the prohibition on requesting marital status applies to individual *unsecured* credit. Because this application is for credit secured by the applicant's certificate of deposit (secured credit), the creditor is legally permitted to inquire about marital status.
2. **Can it use the proposed choices?** **No.** Under 12 CFR § 1002.5(d)(1), whenever a creditor inquires about marital status on an application for other than individual unsecured credit, it **shall use only** the terms *married*, *unmarried*, and *separated*. The proposed choices (“Single,” “Married,” “Divorced,” “Widowed”) violate this requirement.

---

### Required Product Changes

* **Update Marital Status Field Options:**
  * **Remove:** Delete “Single,” “Divorced,” and “Widowed.”
  * **Add:** Provide only the three mandatory options: **“Married,” “Unmarried,”** and **“Separated.”**
* **Permitted Clarification (Optional):**
  * The form may include helper text explaining that *“unmarried” includes single, divorced, and widowed persons* (12 CFR § 1002.5(d)(1); 12 CFR § 1002.2(u)).
* **Spouse Inquiries:**
  * Do not add any questions or data collection concerning a spouse. Because the spouse will not use the account, sign the note, or provide property/income (and no other 12 CFR § 1002.5(c)(2) exception applies), information about the spouse remains prohibited under 12 CFR § 1002.5(c)(1).

---

### Legal Duties vs. Prudent Recommendations

* **Legal Duties (Strict Regulation B Requirements):**
  * Restrict response options strictly to *Married*, *Unmarried*, and *Separated*.
  * Prohibit spouse inquiries in this individual secured credit workflow.
* **Prudent Recommendations (Operational & UX Controls):**
  * **UI Helper Text:** Display the permitted explanation alongside "Unmarried" to prevent applicant drop-off or confusion.
  * **Conditional Logic:** Ensure marital status questions are dynamically presented only for secured applications (or community property / joint credit flows) and suppressed for individual unsecured credit.
  * **Counsel Review:** Submit revised UI wireframes and field validation schemas to product counsel for final approval before production release.

---
*Note: This analysis is provided for internal product counsel guidance and does not constitute legal advice to an end user or a substitute for formal legal review.*