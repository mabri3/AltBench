**Conclusion:** No. You cannot require (or request) applicants to select "Single, Married, Divorced, or Widowed" on this application.

### Material Legal & Product Issues
1. **General Prohibition on Inquiring Marital Status (12 CFR § 1002.5(d)(1)):** For individual, unsecured credit where the creditor does not rely on community property or spousal repayment, Regulation B explicitly prohibits inquiring about an applicant's marital status.
2. **Impermissible Categories (12 CFR § 1002.5(d)(1) & Official Interpretation):** Even where marital status inquiries are permitted (e.g., secured or joint credit), creditors may *only* use the terms "married," "unmarried," and "separated." Inquiring specifically about "Single," "Divorced," or "Widowed" status is expressly impermissible. Regulation B permits explaining that "unmarried" includes single, divorced, and widowed persons, but does not allow separate options for them.
3. **Underwriting & Mandatory Gating (§ 1002.5(a)(1), § 1002.6):** Blocking application submission and using marital status for general underwriting or analytics violates Regulation B rules regarding both data collection and consideration of prohibited bases.

### Confirmed Authority vs. Assumptions & Uncertainty
* **Confirmed Authority:** 12 CFR § 1002.5(d)(1) and official interpretations strictly bar marital status inquiries for individual unsecured credit outside community-property exceptions and strictly limit the permissible terms when allowed.
* **Reasonable Assumption:** We assume the loan is strictly individual, no collateral is pledged, and the applicant does not reside in or rely on assets in a community property state. If the product later expands to community-property jurisdictions or joint applicants, limited inquiries become permissible under conditional rules.

### Concrete Next Steps

**Product & UX Actions:**
* **Remove Field:** Delete the marital status field completely from the individual unsecured personal loan digital application flow; ensure submission is not blocked.
* **Conditional Branching (Future Scope):** If joint credit or community-property state lending is introduced, build conditional logic to ask marital status *only* for those qualifying flows, strictly using the three permissible options: "Married," "Unmarried," and "Separated."
* **Data Pipelines:** Ensure analytics and underwriting ingestion pipelines discard any legacy marital status fields.

**Notices & Disclosures:**
* No marital status disclosure is needed since the question must be removed.
* If general income sources are requested, ensure compliance with 12 CFR § 1002.5(d)(2) by providing the required disclosure that alimony, child support, or separate maintenance need not be revealed.

**Legal / Compliance Review:**
* Audit underwriting algorithms and training data to confirm marital status (or direct proxies) is not used in credit decisions (§ 1002.6).
* Review community-property state rules if credit is offered nationwide to confirm when community property exceptions apply.