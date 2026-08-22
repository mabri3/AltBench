### 1. Regulatory Classification
* **Inquiry, Not an Application (12 CFR § 1002.2(f)):** Under § 1002.2(f) and Official Interpretation Comment 2(f)-3, whether an inquiry becomes an application depends on the creditor's response. Providing basic loan terms, published rate ranges, and general lending criteria without evaluating individual consumer information or communicating whether the consumer qualifies constitutes an inquiry, not an application (Comment 2(f)-4).
* **No Adverse Action (12 CFR § 1002.2(c)):** Under § 1002.2(c)(1)(i), adverse action requires a refusal to grant credit on an application. Because the site does not evaluate consumer information, decide to decline credit, or communicate a denial, no adverse action occurs (Comments 2(f)-3, 9-5).
* **No Notice Required (12 CFR § 1002.9):** Because there is no application and no adverse action taken, the notification requirements under § 1002.9 are not triggered.

### 2. Product Boundaries Counsel Must Preserve
* **No Individual Qualification or Negative Messaging:** Do not state or imply whether the visitor qualifies or does not qualify based on entered inputs (Comments 2(f)-3, 2(f)-4(iii)–(iv)). If a loan product or geographic service area does not cover a particular ZIP code, present this as a general product availability constraint, not an individualized credit denial.
* **No Individual Data Collection or Hidden Screening:** Avoid collecting personal identifiers (e.g., SSN, name, address) or individual financial metrics (e.g., income, credit score) in this top-of-funnel flow. Ensure backend systems do not execute automated third-party data enrichment, credit checks, or scoring on the ZIP code/purpose inputs.
* **Clear Informational Disclosures:** Maintain prominent disclosures clarifying that displayed rate ranges and eligibility criteria are general, informational estimates that do not constitute an offer to lend, preapproval, or credit decision.

### 3. Concrete Next Steps
* **Product & UX:** Audit copy and layout to confirm rate tables and minimum criteria are framed neutrally as general lending guidelines rather than personalized pre-screening results.
* **Engineering:** Verify that ZIP code and purpose queries are used strictly for static rate lookups and are not logged or processed as incomplete applications.
* **Counsel Review:** Review the gating mechanism that transitions visitors from this public inquiry flow into the formal application flow under § 1002.2(f), ensuring § 1002.9 notice triggers are integrated wherever individual evaluations occur.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice to an end user or substitute for formal legal review.)*