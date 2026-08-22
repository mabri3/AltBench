**Analysis & Regulatory Duties**

1. **Regulation B (ECOA)**
- **Trigger**: Lowering a credit line on an active, non-delinquent account during an account review is an "adverse action" (an unfavorable change in terms not affecting substantially all accounts of a class).
- **Requirement**: The issuer must send a written Adverse Action Notice within **30 days** of taking action. The notice must state the action taken, the specific principal reasons for the reduction (or the right to receive them), the ECOA non-discrimination statement, and the applicable federal regulator's contact details.

2. **FCRA Section 615(a)**
- **Trigger**: A consumer report and credit score were used in whole or in part to take adverse action.
- **Requirement**: The issuer must provide an FCRA adverse action notice containing: CRA contact information, a statement that the CRA did not make the decision and cannot provide reasons, notice of the consumer's right to a free report within 60 days, and the right to dispute report accuracy.
- **Credit Score Disclosure**: Because a credit score was used, the notice must include the score, date generated, score range, scoring model/source, and the key factors that adversely affected the score.

3. **Regulation V Account-Review Pricing Rule**
- **Does Not Apply**: The Reg V account-review risk-based pricing notice applies when a consumer report is used to *increase the APR* (or adjust pricing terms) on an existing account. Moreover, Reg V provides an explicit exception when an FCRA § 615(a) adverse action notice is provided. Because the APR was unchanged and an adverse action notice is required, no separate Reg V account-review notice is triggered.

4. **Notice Combination**
- **Permitted**: Reg B and FCRA § 615(a) notices (including the credit score disclosure) can be combined into a single, integrated adverse action notice (commonly utilizing CFPB model form structures).

**Immediate Next Steps for Product & Operations**
- **Dispatch Integrated Notice**: Trigger an integrated Reg B / FCRA adverse action notice to the cardholder well within the 30-day statutory window.
- **Verify Content & Bureau Data**: Ensure automated notice pipelines capture the exact credit score, score date, bureau identity, and top 4–5 key factor codes from the bureau payload.
- **Confirm Delivery Method**: Route via postal mail or electronic delivery (verifying valid E-SIGN consent if sent digitally).
- **Counsel Review**: Submit the notice template, reason-code mapping logic, and event logging to legal counsel for final sign-off.

*Assumptions & Uncertainty*: Assumes the credit score generated during the review was an actual numerical score used in the decision, standard consumer credit card regulations apply, and electronic delivery satisfies E-SIGN requirements where applicable.