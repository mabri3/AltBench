**Decision & Core Findings**

* **May the creditor ask marital status?** **Yes.** Under 12 CFR § 1002.5(d)(1), the prohibition on marital status inquiries applies only to individual *unsecured* credit (unless community property exceptions apply). Because this application is for credit secured by the applicant's certificate of deposit (other than individual unsecured credit), the creditor is permitted to inquire about marital status.
* **May the creditor use the proposed choices?** **No.** Under 12 CFR § 1002.5(d)(1), when a creditor inquires about marital status, it *“shall use only the terms married, unmarried, and separated.”* Offering granular options such as “Single,” “Divorced,” or “Widowed” violates this mandatory restriction.

---

### Legal Analysis (Regulation B)

1. **Permissibility of Inquiry (§ 1002.5(d)(1)):** An inquiry into marital status is permissible because the loan is secured by the applicant's own asset (a certificate of deposit).
2. **Mandatory Terminology (§ 1002.5(d)(1), § 1002.2(u)):** A creditor may only present the three statutory terms: **“Married,” “Unmarried,” and “Separated.”** Subdividing non-married statuses into separate choices is impermissible.
3. **Permissive Category Explanation (§ 1002.5(d)(1)):** A creditor *may* explain that the category “unmarried” includes single, divorced, and widowed persons. However, providing this definition is optional under the regulation, not a legal requirement.
4. **Spouse Information (§ 1002.5(c)):** Because the spouse will not use the account, incur contractual liability, or provide property/income (and community property is not implicated), the general prohibition against requesting spouse information remains in effect. The form correctly asks no separate questions regarding a spouse.

---

### Required Product Change

* **Update Selection Values:** Replace the current dropdown/radio options (“Single,” “Married,” “Divorced,” “Widowed”) with exactly the three permissible terms:
  * **Married**
  * **Unmarried**
  * **Separated**

---

### Prudent Recommendations & Controls

* **Optional Helper Text:** Add optional UI helper text or a tooltip stating that *“‘Unmarried’ includes single, divorced, and widowed persons”* to prevent user confusion while remaining within § 1002.5(d)(1) permissions.
* **Data & Schema Alignment:** Verify that backend APIs, data pipelines, and loan origination payloads map strictly to the three allowed values and do not persist legacy categories.
* **Testing:** Perform UI/regression testing to confirm the required three options render correctly across platforms.

---
*Disclaimer: Prepared for internal product counsel guidance and discussion purposes; does not constitute formal legal advice or substitute for counsel's review.*