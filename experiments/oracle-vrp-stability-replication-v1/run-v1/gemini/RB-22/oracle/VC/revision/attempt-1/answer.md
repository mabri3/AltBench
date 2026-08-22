**Decision & Core Findings**

* **May the creditor ask marital status?** Yes. Under 12 CFR § 1002.5(d)(1), a creditor may inquire about marital status if an application is for "other than individual unsecured credit." Because this loan is secured by the applicant's certificate of deposit, the inquiry is legally permissible.
* **May the creditor use the proposed choices?** No. Under 12 CFR § 1002.5(d)(1), when marital status is requested, the creditor "shall use only the terms married, unmarried, and separated." Offering "Single," "Divorced," or "Widowed" as selectable options violates the rule.

---

### Required Product Change
* **Update Form Fields:** Modify the application selection options strictly to the three permissible categories: **“Married,” “Unmarried,” and “Separated.”**

---

### Permissible Clarifications & Scope Limits
* **Optional Explanatory Text:** Under 12 CFR § 1002.5(d)(1) and § 1002.2(u), the creditor *may* include helper text explaining that "unmarried" includes single, divorced, and widowed persons. Adding this explanation is permitted but not legally required.
* **No Spousal Information Inquiries:** Inquiring into the applicant's marital status on a secured transaction does not grant permission to request information about a spouse or former spouse. Under 12 CFR § 1002.5(c), requesting spouse information remains prohibited because the spouse will not use the account, sign the note, or provide property/income, and no community property or alimony reliance exceptions apply.

---

### Next Steps & Prudent Controls
1. **UI / Product Update:** Update the front-end inputs to present only the three required options, optionally including the explanatory helper text.
2. **Payload & Validation:** Verify that APIs and backend schemas map only to "Married," "Unmarried," and "Separated," removing legacy granular values.
3. **Counsel Review:** Confirm that no spouse-related data collection triggers are inadvertently added to the flow.

---
*Note: This response provides product counsel analysis and discussion guidance and does not constitute formal legal advice or replace counsel's final review.*