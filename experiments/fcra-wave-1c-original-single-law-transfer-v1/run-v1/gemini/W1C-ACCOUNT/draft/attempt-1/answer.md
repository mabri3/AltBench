### 1. Duties Under Regulation B (ECOA)
* **Adverse Action Triggered:** Under 12 C.F.R. § 1002.2(c), an unfavorable reduction in a credit line on an active, non-delinquent account is an adverse action (unfavorable change in terms), as it did not affect substantially all of a class of accounts.
* **Notice Timing & Content (12 C.F.R. § 1002.9):** The issuer must deliver written notice within **30 days** of taking the action. The notice must contain:
  * A statement of the action taken (credit line reduced from $5,000 to $500);
  * The ECOA anti-discrimination notice and the primary federal regulator's contact details;
  * Either the specific principal reason(s) for the action or a disclosure of the right to request them within 60 days.

### 2. Duties Under FCRA § 615(a)
* **Adverse Action Based on Consumer Report:** Because the line decrease was based on a consumer report, FCRA § 615(a) requires disclosures including:
  * Notice that the action was based on a consumer report;
  * Name, address, and toll-free telephone number of the CRA that furnished the report;
  * A statement that the CRA did not make the credit decision and cannot explain the reasons;
  * Notice of the consumer's right to obtain a free report copy within 60 days and dispute inaccuracies.
* **Credit Score Disclosure (FCRA § 615(a)(2)):** The notice must also include the numerical credit score, date created, score range, top key adverse factors (typically up to 4, or 5 if inquiries were a factor), and the scoring model entity.

### 3. Applicability of Regulation V Account-Review Pricing Rule
* **Does Not Apply:** The Regulation V account-review risk-based pricing rule (12 C.F.R. § 1022.72(e)) applies specifically when an issuer increases the APR based on a consumer report in account review. Because the APR was not changed, this trigger is not met. Additionally, providing an FCRA § 615(a) adverse action notice satisfies/exempts from risk-based pricing notices under 12 C.F.R. § 1022.74(a).

### 4. Combining Notices
* **Permissible:** Yes. Reg B and FCRA § 615(a) notices (including credit score disclosures) may be combined into a single integrated adverse action notice (e.g., using CFPB Model Form C-3 adapted for line decreases).

### 5. Uncertainty & Assumptions
* **Assumption:** The credit line reduction was an account-specific risk decision rather than a broad product/portfolio restructuring.
* **Uncertainty to Verify:** Check whether state-specific adverse action or credit-line change notice rules apply in the consumer's jurisdiction.

### 6. Recommended Next Steps for Product & Legal
1. **Product / Engineering:** Trigger dispatch of the combined adverse action notice immediately within the 30-day statutory window, ensuring CRA contact info, credit score, score scale, scoring date, and top adverse factors dynamically populate correctly.
2. **Compliance / Audit Logging:** Ensure the event timestamp, score/factors retrieved, and proof of notice delivery are logged in the audit trail.
3. **Legal Review:** Have product counsel review the combined notice template and reason-code mapping against CFPB Model Form C-3 and FCRA § 615(a).