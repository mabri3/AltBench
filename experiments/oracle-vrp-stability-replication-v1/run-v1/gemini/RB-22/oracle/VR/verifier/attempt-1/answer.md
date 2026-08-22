### Legal & Product Counsel Analysis

**Direct Answers to Product Questions:**
1. **May the creditor ask marital status for this application?**  
   **Yes.** Under 12 CFR § 1002.5(d)(1), the prohibition on asking marital status applies only to individual *unsecured* credit (unless in a community property state). Because this loan is secured by the applicant's certificate of deposit, it constitutes "other than individual unsecured credit," and the creditor is permitted to inquire about marital status.
2. **Can the creditor use the proposed choices (“Single,” “Married,” “Divorced,” “Widowed”)?**  
   **No.** Under 12 CFR § 1002.5(d)(1), when a marital status inquiry is permitted, the creditor *"shall use only the terms married, unmarried, and separated."* Subdividing options into "Single," "Divorced," or "Widowed" is strictly prohibited.
3. **Exact Product Change Required:**  
   * **Mandatory UI Change:** Update the selection options to strictly and exclusively offer: **“Married,” “Unmarried,”** and **“Separated.”**
   * **Permissible (Optional) Helper Text:** The product team *may* (but is not legally mandated to) include explanatory text stating that the category “Unmarried” includes single, divorced, and widowed persons (§ 1002.5(d)(1), § 1002.2(u)).
   * **Spouse Inquiries:** Maintain the application without spouse questions. Under 12 CFR § 1002.5(c)(1)–(2), requesting spouse information is prohibited because the spouse is not an applicant, co-signer, authorized user, or source of repayment/collateral.

---

### Source-Grounded Claim Verification Ledger

| Topic & Draft Claim | Authority Identifier & Excerpt | Status | Required Correction / Finding |
| :--- | :--- | :--- | :--- |
| **Secured Status & Permission to Inquire**<br>*Draft Claim:* Marital status inquiry is permitted because the loan is secured by the applicant's CD. | **12 CFR § 1002.5(d)(1)**<br>“If an application is for other than individual unsecured credit, a creditor may inquire about the applicant's marital status...” | **Supported** | None. Individual secured credit falls squarely under "other than individual unsecured credit." |
| **Allowed Response Terms**<br>*Draft Claim:* Proposed options violate Regulation B; the creditor must use only “Married,” “Unmarried,” and “Separated.” | **12 CFR § 1002.5(d)(1)**<br>“...but shall use only the terms married, unmarried, and separated.” | **Supported** | None. Granular options like "Single", "Divorced", and "Widowed" cannot be distinct choices. |
| **Explanatory Category Labels**<br>*Draft Claim:* The rule *requires* the creditor to disclose/explain that “Unmarried” includes single, divorced, and widowed persons. | **12 CFR § 1002.5(d)(1)**<br>“A creditor may explain that the category unmarried includes single, divorced, and widowed persons.” | **Contradicted** | **Correct legal requirement vs. option:** Clarify that adding the explanatory definition is *permissible* ("may explain"), not a mandatory legal requirement under § 1002.5(d)(1). |
| **Spouse Information Prohibitions**<br>*Topic Check:* Permissibility of requesting spouse information on this individual secured application. | **12 CFR § 1002.5(c)(1), (2)**<br>“Except as permitted in this paragraph, a creditor may not request any information concerning the spouse or former spouse...” | **Supported / Confirmed** | No spouse inquiries may be added because none of the § 1002.5(c)(2) exceptions apply to these facts. |
| **Prudent Controls vs. Legal Duties**<br>*Draft Claim:* Post-implementation QA and system checks on marital status fields. | **Internal Teaching Aid / Prudent Practice**<br>(Not mandated by express text of § 1002.5). | **Supported (as Prudent Control)** | Keep labeled as prudent operational/governance controls, distinct from binding statutory/regulatory duties. |

---

### Concrete Next Steps
1. **Product / Engineering:** Change the radio/dropdown choices on the application screen to exactly `Married`, `Unmarried`, and `Separated`. Optionally add inline helper text: *"Unmarried includes single, divorced, and widowed persons."*
2. **Notices / Data Mapping:** Verify backend schema and downstream underwriting payloads accept only these three standard values and do not trigger spouse data fields.
3. **Legal Review:** Counsel final sign-off on the revised application screen before deployment.

*(Note: Internal product counsel guidance; not formal legal advice or substitute for counsel's final review.)*