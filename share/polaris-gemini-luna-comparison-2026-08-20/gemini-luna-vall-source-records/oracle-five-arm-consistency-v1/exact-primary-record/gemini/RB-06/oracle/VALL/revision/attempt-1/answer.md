**Launch Decision**
**No, Product may not launch these variables now.** Deployment should be held until adverse-action reason generation is configured and tested under Regulation B, and prudent model governance reviews are completed.

**Current Regulation B Framework**
* **General Use of Information (§ 1002.6(a)):** A creditor may consider any obtained information so long as it is not used to discriminate on a prohibited basis (§ 1002.2(z), § 1002.4(a)). Section 1002.6(a) expressly provides that the Act does not provide that the "effects test" applies for determining discrimination.
* **Facially Neutral Criteria & Proxies (Comment 6(a)-2):** Regulation B does not prohibit facially neutral practices, except to the extent that neutral criteria function as proxies for protected characteristics designed or applied with the intention of advantaging or disadvantaging individuals on a prohibited basis.
* **General Discrimination Rule (§ 1002.4(a)):** Creditors may not treat applicants less favorably on a prohibited basis regarding any aspect of a credit transaction, which is unlawful whether or not resulting from conscious intent.
* **Adverse Action Disclosures (§ 1002.9(b)(2)):** When adverse action is based on a credit scoring system, the notice must disclose the specific, principal factor(s) actually scored in the system (Comments 9(b)(2)-2, 9(b)(2)-4). Disclosing only that an applicant failed internal standards or failed to achieve a qualifying score is legally insufficient.

**What the Preliminary Disparity Does and Does Not Establish**
* **What it does NOT establish:** Under the supplied § 1002.6(a) text, demographic disparity alone does not establish an automatic legal violation, unlawful disparate treatment, or proxy discrimination, because the educational variables are facially neutral, protected-basis data was not used, and there is no evidence of discriminatory intent.
* **What it DOES establish:** It serves as an operational risk signal indicating the need to verify data integrity, confirm variables do not operate as intentional proxies in application, and ensure adverse-action reason generation is fully configured before deployment.

**Controls Needed Before Launch**

1. **Strict Legal Requirements:**
   * **Adverse Action Reason Mapping (12 C.F.R. § 1002.9(b)(2)):** The scorecard must accurately identify and disclose the specific principal factors scored (e.g., degree major, school ranking, college identity) whenever they serve as principal reasons for adverse action.

2. **Prudent Product Controls (Recommendations):**
   * **Credit Relevance Validation:** Validate the empirical relationship between the educational variables and credit performance (repayment/stability).
   * **Proxy & Design Review:** Document development records to confirm variables were not selected or structured to advantage/disadvantage protected classes.
   * **Demographic Auditing & Alternative Search:** Quantify demographic disparities and assess whether alternative predictive variables achieve credit objectives with less demographic divergence.
   * **Production Monitoring:** Establish ongoing tracking to detect unintended demographic skew or scoring drift.

**Next Concrete Steps**
1. **Product & Data Science:** Hold launch; complete empirical credit validation; configure adverse-action reason codes for all educational variables.
2. **Operations & Notices:** Test and map adverse action disclosures under § 1002.9(b)(2).
3. **Counsel Review:** Review validation documentation, proxy assessments, and adverse-action mapping prior to launch approval.