### Present Decision

1. **May the creditor ask marital status?** **Yes.** Under Regulation B (12 CFR § 1002.5(d)(1)), the prohibition against inquiring about marital status applies only to individual *unsecured* credit. Because this application is for secured credit (secured by the applicant's certificate of deposit), it qualifies as "other than individual unsecured credit," and inquiring about marital status is permitted.
2. **Can it use the proposed choices?** **No.** The proposed options (“Single,” “Married,” “Divorced,” “Widowed”) violate 12 CFR § 1002.5(d)(1), which expressly requires that a creditor "shall use only the terms married, unmarried, and separated."

---

### Required Product Changes

* **Remove:** Delete the selection options **“Single,” “Divorced,”** and **“Widowed.”**
* **Add:** Implement exclusively the three statutory options: **“Married,” “Unmarried,”** and **“Separated.”**
* **Permitted Explanatory Copy (Optional):** The form may include helper text explaining that the category *“Unmarried” includes single, divorced, and widowed persons* (12 CFR § 1002.2(u), § 1002.5(d)(1)).
* **Spouse Inquiries:** Do not add questions concerning the spouse. Under 12 CFR § 1002.5(c)(1)–(2), requesting information about an applicant’s spouse is prohibited unless a specific condition applies (e.g., account use, liability, reliance on spouse income/property, or community property), none of which exist under the fixed facts.

---

### Legal Duties vs. Prudent Recommendations

* **Mandatory Legal Duties:**
  * Limit selectable marital status values strictly to *Married*, *Unmarried*, and *Separated* (12 CFR § 1002.5(d)(1)).
  * Prohibit spouse information collection absent an applicable exception under 12 CFR § 1002.5(c)(2).
* **Prudent Recommendations (Operational Controls):**
  * **UI Helper Text:** Surface the optional definition of "Unmarried" on the form to mitigate user confusion.
  * **Conditional Form Logic:** Ensure the marital status question is suppressed dynamically if the workflow transitions to individual unsecured credit.
  * **Counsel Sign-Off:** Review the revised UI mocks, validation rules, and schema definitions before production release.

---
*Note: This assessment is provided for internal product counsel evaluation and does not constitute formal legal advice.*