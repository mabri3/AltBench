### Present Decision

1. **May the creditor ask marital status?** **Yes.** Under Regulation B (12 CFR § 1002.5(d)(1)), the prohibition against inquiring about marital status applies to individual *unsecured* credit. Because this application is for **secured credit** (secured by the applicant's certificate of deposit), the creditor is legally permitted to ask the applicant's marital status.
2. **Can it use the proposed choices?** **No.** The proposed options (“Single,” “Married,” “Divorced,” “Widowed”) violate Regulation B.

---

### Regulation B Rule & Required Product Changes

* **Legal Requirement (12 CFR § 1002.5(d)(1)):**
  When a creditor inquires about marital status on an application for secured credit, it **shall only** use the following three terms:
  * **“Married”**
  * **“Unmarried”**
  * **“Separated”**

* **Exact Product Changes Required:**
  * **Remove:** Delete the options “Single,” “Divorced,” and “Widowed.”
  * **Add:** Implement the three exclusive options: **“Married,” “Unmarried,”** and **“Separated.”**
  * **Permitted Clarification (Optional):** The form may include helper text explaining that the category *“Unmarried” includes single, divorced, and widowed persons.*

---

### Legal Duties vs. Prudent Recommendations

* **Legal Duties (Strict Compliance):**
  * Confine marital status selection fields strictly to *Married*, *Unmarried*, and *Separated*.
  * Do not require or add inquiries regarding the applicant's spouse, as the spouse has no liability, usage, or property pledged.

* **Prudent Recommendations (Product Controls):**
  * **UI Helper Text:** Include the permitted definition beneath "Unmarried" to prevent user drop-off or confusion.
  * **Conditional Form Logic:** Ensure the marital status question is conditionally triggered only for secured credit products (or joint credit/community property contexts) and suppressed for individual unsecured credit flows.
  * **Pre-Release Review:** Submit the updated UI screens and field validation rules to product counsel for final sign-off before launch.

---
*Note: This memorandum is for internal product counsel evaluation and does not constitute formal legal advice to end users.*