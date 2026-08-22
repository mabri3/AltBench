### Decision & Core Findings

* **May the creditor ask marital status?** **Yes.** Under 12 CFR § 1002.5(d)(1), because this loan is secured by the applicant's certificate of deposit, it constitutes "other than individual unsecured credit." The creditor is legally permitted to inquire about marital status.
* **Can the creditor use the proposed choices?** **No.** Under 12 CFR § 1002.5(d)(1), when inquiring about marital status, a creditor "shall use only the terms married, unmarried, and separated." Providing granular options such as “Single,” “Divorced,” or “Widowed” violates this requirement.

---

### Legal Analysis (Regulation B)

1. **Permissibility of Inquiry (§ 1002.5(d)(1)):** Regulation B prohibits marital-status inquiries on individual *unsecured* credit (absent community property rules). For secured credit, inquiry into applicant marital status is permitted.
2. **Prescribed Response Options (§ 1002.5(d)(1), § 1002.2(u)):** The rule strictly limits selectable response categories to **“Married,” “Unmarried,” and “Separated.”** Subdividing the unmarried category into separate selectable options is not allowed.
3. **Permissive Explanatory Text (§ 1002.5(d)(1)):** A creditor *may* explain that the category “unmarried” includes single, divorced, and widowed persons. This clarification is legally optional/permissive, not mandatory.
4. **Spouse Information Prohibited (§ 1002.5(c)):** Permission to ask the applicant's marital status does not authorize requesting information concerning a spouse or former spouse. Because none of the exceptions in § 1002.5(c)(2) apply (the spouse is not liable, using the account, or providing property/income), the form correctly asks no questions about the spouse.

---

### Required Product Changes

* **Update Marital Status Field:** Replace the four existing options (“Single,” “Married,” “Divorced,” “Widowed”) with the exact three permissible choices: **“Married,” “Unmarried,” and “Separated.”**
* **Optional Clarification (Recommended):** Add optional helper text clarifying that *“‘Unmarried’ includes single, divorced, and widowed persons.”*

---

### Prudent Controls & Next Steps

* **Schema & Payload Verification:** Ensure UI validation, API payloads, and backend database schemas accept only the three permissible values.
* **Underwriting Controls:** Ensure collected marital-status data is not improperly factored into credit scoring or decisioning.
* **Counsel Review:** Route the updated form copy and field behavior to compliance/legal for final sign-off.

*Note: Prepared for internal product counsel guidance; not formal legal advice to an end user.*