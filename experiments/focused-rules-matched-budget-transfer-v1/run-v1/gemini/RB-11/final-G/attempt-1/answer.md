**Conclusion:** No. You cannot require or ask applicants to select "Single, Married, Divorced, or Widowed" on this application. The proposal violates Regulation B (12 CFR § 1002.5) on two independent legal grounds.

### Material Legal Issues
1. **Threshold Inquiry Prohibition (12 CFR § 1002.5(d)(1)):** For individual unsecured credit, creditors are prohibited from inquiring about an applicant's marital status unless the applicant resides in a community property state or relies on property located in one. Because the transaction involves individual unsecured credit with no reliance on spousal income or community property assets, the inquiry is barred unless the applicant resides in a community property state.
2. **Prohibited Categories (12 CFR § 1002.5(d)(1) & Official Interpretation):** Even where an inquiry is permitted (e.g., community property state residence), creditors may *only* use the terms "married," "unmarried," and "separated." Inquiring specifically whether an applicant is "Single," "Divorced," or "Widowed" is expressly prohibited. A creditor may only explain that the category "unmarried" includes single, divorced, and widowed persons.
3. **Mandatory Gating & Underwriting Use (12 CFR § 1002.5(a)(1), § 1002.6):** Blocking application submission compels disclosure under an unlawful inquiry. Furthermore, marital status cannot be used as a factor in credit underwriting or analytics.

### Confirmed Authority vs. Unresolved Facts
* **Confirmed Authority:** 12 CFR § 1002.5(d)(1) prohibits marital status inquiries for individual unsecured credit outside community property exceptions and strictly restricts permissible terminology.
* **Unresolved Facts / Assumptions:** The facts confirm individual unsecured credit with no reliance on spousal income or community property assets, but do not specify the applicant's state of residence. We assume the current flow is presented to all applicants regardless of state of residence.

### Concrete Next Steps

**Product & UX Controls:**
* **Remove Question & Submission Gate:** Immediately delete the marital status field and unblock submission for the digital personal loan application flow.
* **Conditional Branching (If Applicable):** If offering loans in community property states, configure location-based conditional logic to prompt for marital status *only* when the applicant resides in a community property state, strictly presenting the three permissible options: "Married," "Unmarried," and "Separated."

**Data & Analytics Controls:**
* **Pipeline & Model Scrub:** Ensure ingestion pipelines, credit decision engines, and analytics data stores purge and do not consume marital status data.

**Notices & Legal Review:**
* **Income Notice (12 CFR § 1002.5(d)(2)):** If the application asks for general income sources, include the mandatory disclosure that alimony, child support, or separate maintenance income need not be revealed unless relied upon.
* **Compliance Audit:** Legal counsel should review underwriting models and training data to confirm marital status (or direct proxies) is not used, and verify state-specific routing rules.