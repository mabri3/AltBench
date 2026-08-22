**Decision & Core Findings**

* **May the creditor ask marital status?** Yes. Under Regulation B, a creditor is generally prohibited from inquiring about an applicant's marital status for individual credit, *unless* the credit transaction is secured. Because this loan is secured by the applicant's certificate of deposit, the inquiry is permitted.
* **May the creditor use the proposed choices?** No. The proposed options (“Single,” “Married,” “Divorced,” “Widowed”) violate Regulation B's explicit rules on marital status terminology.

---

### Legal Analysis (Regulation B)

1. **Permissibility of Inquiry:** Regulation B permits a creditor to inquire about an applicant's marital status if the credit is secured (regardless of whether it is an individual application).
2. **Prescribed Categories:** When marital status inquiry is permitted, Regulation B strictly restricts the terms a creditor may use. The creditor may only use the terms:
   * **“Married”**
   * **“Unmarried”**
   * **“Separated”**
3. **Prohibited Granularity & Required Clarification:** A creditor may not subdivide non-married categories into separate selections such as “Single,” “Divorced,” or “Widowed.” The rule requires the creditor to designate “Unmarried” and disclose that the category “Unmarried” includes single, divorced, and widowed persons.

---

### Required Product Changes

To ensure compliance, the product team must implement the following mandatory changes:
* **Update Selection Options:** Replace the existing options (“Single,” “Married,” “Divorced,” “Widowed”) with the exact three permissible categories: **“Married,” “Unmarried,” and “Separated.”**
* **Add Category Disclosure:** Include helper text or an inline disclosure clarifying that **“‘Unmarried’ includes single, divorced, and widowed persons.”**

---

### Prudent Recommendations & Controls

* **Operational & Systems Review:** Ensure downstream systems do not utilize marital status data for impermissible underwriting factors.
* **Quality Assurance / Testing:** Verify that UI updates and data payloads correctly map to the three permissible categories without retaining legacy non-compliant values.

---
*Disclaimer: This response is prepared for internal product counsel guidance and discussion purposes, and does not constitute formal legal advice or substitute for counsel's final sign-off.*