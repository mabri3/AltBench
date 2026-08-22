### Present Decision

1. **May the creditor ask marital status?** **Yes.** Under 12 CFR § 1002.5(d)(1), the prohibition on asking marital status applies only to individual *unsecured* credit. Because this application is for credit secured by the applicant's certificate of deposit ("other than individual unsecured credit"), the creditor is permitted to inquire about marital status.
2. **Can it use the proposed choices?** **No.** The proposed choices (“Single,” “Married,” “Divorced,” “Widowed”) violate Regulation B.

---

### Required Product Changes

* **Controlled Response Terms (12 CFR § 1002.5(d)(1)):**
  When asking marital status on a secured credit application, the creditor **shall use only** three terms:
  * **“Married”**
  * **“Unmarried”**
  * **“Separated”**
* **Exact Form Modifications:**
  * **Remove:** Delete standalone options “Single,” “Divorced,” and “Widowed.”
  * **Add:** Configure the selection field to offer exclusively **“Married,” “Unmarried,”** and **“Separated.”**
  * **Permitted Helper Text (12 CFR § 1002.2(u), § 1002.5(d)(1)):** The form may optionally include text explaining that *“Unmarried” includes single, divorced, and widowed persons*.
* **Spouse Inquiries:** Do not add any spouse-information questions. Under 12 CFR § 1002.5(c)(1), spousal inquiries are prohibited unless a specific exception applies (such as spousal liability, account usage, reliance on spousal income or property, or community property), none of which exist under the fixed facts.

---

### Legal Duties vs. Prudent Recommendations

* **Legal Duties (Strict Compliance):**
  * Restrict marital-status field options strictly to *Married*, *Unmarried*, and *Separated*.
  * Omit requests for spouse information pursuant to § 1002.5(c)(1).
* **Prudent Recommendations (Operational & UI Controls):**
  * **Helper Text:** Include the permitted explanatory note below “Unmarried” to reduce applicant friction.
  * **Conditional Form Logic:** Ensure marital status questions are conditionally rendered only for secured or joint credit products and suppressed on individual unsecured applications.
  * **Counsel Review:** Submit revised UI wireframes and field logic to product counsel for validation prior to deployment.