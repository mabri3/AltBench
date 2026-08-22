**Decision**
No. Neither the marketplace nor the partner lender may use this routing rule.

**Creditor Status**
Under Regulation B:
- **Partner Lender:** Qualifies as a creditor because it regularly participates in credit decisions and sets routing and offer terms.
- **Marketplace:** Qualifies as a creditor because it regularly selects lenders to which consumers may send credit requests, refers applicants, and jointly approved the credit routing logic.

**Controlling Discrimination Rule**
Regulation B prohibits a creditor from discriminating against an applicant on a prohibited basis, including race, regarding any aspect of a credit transaction. 
- Steering Black applicants with identical credit facts and requested products to higher-price credit while routing White applicants to lower-price credit constitutes direct, intentional disparate treatment based on race. 
- Knowledge and joint approval by both entities establish liability for both parties across the selection, referral, and term-setting aspects of the transaction.

**Required Legal Duties vs. Prudent Controls**

1. **Immediate Legal Duties:**
   - **Halt Rule Immediately:** Instantly disable and remove the race-based routing rule in production; route credit requests solely on permissible, non-prohibited underwriting and pricing criteria.
   - **Adverse Action Review:** Review whether routing applicants to less favorable terms or denying access to the partner's lower-price product triggers adverse action notice requirements under Regulation B.

2. **Prudent Controls (Recommended):**
   - **Data Firewalls:** Segregate self-reported demographic data from credit routing, underwriting, and pricing engines to prevent use in decisioning algorithms.
   - **Historical Impact Audit:** Conduct a portfolio review to quantify past routing disparities, financial impact on affected applicants, and potential remediation.
   - **Fair Lending Governance:** Institute formal legal and compliance sign-off requirements for all credit routing rules, algorithms, and partnering agreements.

**Next Steps & Review**
- **Product:** Disable the rule immediately; verify that no demographic fields are mapped to routing inputs.
- **Notices:** Assess notice obligations for impacted applicants.
- **Counsel Review:** Legal counsel should review partner contracts, data flows, and remediation scope. (Assumption: The rule was active in production; if it was only in pre-deployment testing, document the rejection prior to go-live.)