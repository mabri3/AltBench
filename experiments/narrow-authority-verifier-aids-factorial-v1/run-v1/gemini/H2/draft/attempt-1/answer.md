### 1. Legal Classification (Regulation B / ECOA)
* **Not an Application (Inquiry Only):** Under 12 C.F.R. § 1002.2(f) and Official Staff Commentary, providing general rates, terms, or published criteria in response to an inquiry is not an application where the creditor does not evaluate the consumer's individual creditworthiness. Entering only a loan purpose and ZIP code to view static/regional rate tables constitutes an inquiry, not an application.
* **No Adverse Action:** Under 12 C.F.R. § 1002.2(c), adverse action requires a refusal or unfavorable action on an application or existing credit line. Because no application was submitted and no individual evaluation or denial occurred, no adverse action has taken place.

### 2. Notice Requirements
* **No Notice Triggered:** Because there is neither an application nor an adverse action, no notice of adverse action or notice of incomplete application is required under 12 C.F.R. § 1002.9 (nor under FCRA § 615, as no consumer report was accessed).

### 3. Product Boundaries to Preserve
To prevent this exploratory inquiry flow from inadvertently converting into an application or pre-qualification trigger, enforce the following guardrails:
* **No Identity or Financial Ingestion:** Do not collect personally identifiable information (PII), SSNs, income, asset details, or consent for credit checks in this workflow.
* **No Individualized or Evaluative Messaging:** Do not display evaluative phrasing such as "You qualify," "You're pre-approved," or "You do not meet our minimum criteria."
* **Generic / Regional Presentation Only:** Ensure rate ranges and minimum criteria represent general published offerings for that geographic market, not dynamic, risk-based pricing tailored to a specific user.
* **Informational Disclaimers:** Include clear, prominent disclosures stating that displayed rates and terms are estimates for informational purposes only and do not constitute an offer of credit, pre-approval, or commitment to lend.

### 4. Concrete Next Steps
* **Product:** Verify that the ZIP code logic only filters for general regional product availability and does not trigger backend underwriting or scoring rules.
* **Notices:** Confirm no adverse action or FCRA tracking/generation hooks are wired to this public rate-lookup flow.
* **Counsel Review:** Audit the transition point where a user clicks through from viewing rate tables to initiating a formal application (e.g., "Apply Now") to ensure application disclosures, consent capture, and Reg B timing rules attach properly at that boundary.