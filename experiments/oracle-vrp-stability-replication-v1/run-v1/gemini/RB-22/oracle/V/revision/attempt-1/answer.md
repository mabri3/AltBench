**Decision & Key Findings**

* **May the creditor ask marital status?** Yes. Under 12 CFR § 1002.5(d)(1), while a creditor is prohibited from asking marital status for individual unsecured credit (absent community property factors), a creditor *may* inquire about marital status if the application is for other than individual unsecured credit. Because this loan is secured by the applicant's certificate of deposit, the inquiry is legally permissible.
* **May the creditor use the proposed choices?** No. Under § 1002.5(d)(1), when inquiring about marital status, a creditor **shall use only** the terms **“married,” “unmarried,” and “separated.”** Splitting the non-married status into “Single,” “Divorced,” and “Widowed” is impermissible.

---

### Legal Analysis (Regulation B)

1. **Permissibility of Marital-Status Inquiry (§ 1002.5(d)(1)):** Because the credit is secured by collateral (the applicant's CD), it qualifies as "other than individual unsecured credit," permitting a marital-status inquiry.
2. **Mandatory Terminology (§ 1002.5(d)(1), § 1002.2(u)):** Regulation B restricts the inquiry to three exclusive terms: *Married*, *Unmarried*, and *Separated*. 
3. **Clarifying Disclosure (§ 1002.5(d)(1)):** A creditor *may* explain that the category “unmarried” includes single, divorced, and widowed persons. Under the rule, providing this explanatory text is optional/permissible, not mandatory.
4. **Spouse Information Prohibited (§ 1002.5(c)(1)–(2)):** Because the spouse will not use the account, be contractually liable, provide income/property, or be subject to community property or support obligations, no information concerning the spouse may be requested.

---

### Required Product Changes

* **Update Dropdown / Radio Options:** Replace the proposed choices (“Single,” “Married,” “Divorced,” “Widowed”) with exactly the three permissible terms:
  1. **Married**
  2. **Unmarried**
  3. **Separated**
* **No Spouse Questions:** Ensure no secondary or follow-up fields requesting spouse information are triggered.

---

### Prudent Recommendations & Controls

* **Optional Category Helper Text:** As permitted by § 1002.5(d)(1), add optional subtext or a tooltip: *“‘Unmarried’ includes single, divorced, and widowed persons.”* This reduces applicant confusion while maintaining full compliance.
* **Schema & Downstream Validation:** Verify that frontend forms, APIs, and backend databases only transmit and store the three approved values.
* **Underwriting Controls:** Ensure marital status is not used as an impermissible factor in credit evaluation.

---
*Note: This analysis is provided for internal product counsel review and discussion purposes.*