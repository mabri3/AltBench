### 1. Legal Classification (Regulation B / ECOA)
* **Inquiry, Not an Application:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-3, an inquiry does not become an application simply because a consumer asks for or receives loan terms. When a creditor merely provides general rate terms, lending policies, or minimum criteria without evaluating individual creditworthiness or stating whether the consumer qualifies, only an inquiry has taken place (Official Interpretation 2(f)-4(i), (iii)–(iv)). Entering a loan purpose and ZIP code to view static, published rate ranges is an inquiry, not an oral or written request for credit made under creditor procedures under § 1002.2(f).
* **No Adverse Action:** Under 12 C.F.R. § 1002.2(c)(1)(i), adverse action requires a refusal to grant credit requested in an application. Because no application exists, no individual evaluation occurred, and no negative determination was communicated, no adverse action has occurred under § 1002.2(c) or Official Interpretation 2(f)-3.

### 2. Notice Requirements
* **No Notice Triggered:** Because there is neither an application nor adverse action, no notice of action taken, adverse action notice, or notice of incompleteness is required under 12 C.F.R. § 1002.9. 
* **Conversion Risk:** If the product changes to evaluate consumer-specific data, decides to decline the request, and communicates that decision (e.g., stating the visitor does not qualify based on criteria), the creditor has treated the inquiry as an application and must provide an adverse action notice under § 1002.9 (Official Interpretation 2(f)-3, Official Interpretation 9-5).

### 3. Product Boundaries to Preserve
To prevent this exploratory inquiry flow from inadvertently converting into an application or triggering notice duties, maintain these boundaries:
* **No Ingestion of Identifying or Financial Data:** Do not collect personal identifying information (PII), SSNs, income, debt, or credit pull authorization in this workflow.
* **No Evaluative Messaging:** Do not state whether the visitor qualifies or does not qualify (e.g., avoid "You qualify," "Pre-approved," or "Ineligible") (Official Interpretation 2(f)-4(iii)–(iv)).
* **Regional/Informational Presentation Only:** Ensure ZIP code input functions strictly to select regional market pricing tables rather than feeding an individual credit scoring system or judgmental evaluation under § 1002.2(p) or (t).
* **Clear Informational Disclaimers:** Maintain prominent disclosures stating that displayed rates and criteria are general informational estimates and do not constitute an application, pre-approval, or commitment to lend.

### 4. Concrete Next Steps
* **Product:** Verify that the ZIP code logic only selects static regional rate tables and triggers no backend scoring, credit pulls, or individualized filtering rules.
* **Notices:** Confirm no automated adverse action or FCRA notice pipelines are wired to this informational rate-table flow.
* **Counsel Review:** Audit the transition UI/UX where a visitor clicks from viewing rates to initiating formal application intake (e.g., "Apply Now") to ensure application disclosures, consent capture, and § 1002.9 30-day decision clocks attach properly at that boundary.

*(Note: This analysis reflects in-house product counsel strategy under Regulation B and is not legal advice to end users.)*