### 1. Legal Classification (Regulation B / ECOA)
* **Not an Application (Inquiry Only):** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-3, an interaction remains an inquiry rather than an application when a creditor merely provides general loan terms, published rate ranges, or basic lending policies without evaluating individual creditworthiness. Entering only a loan purpose and ZIP code to view static regional rate tables and minimum criteria constitutes an inquiry (see Official Interpretation 2(f)-4(i)–(iv)).
* **No Adverse Action:** Under 12 C.F.R. § 1002.2(c)(1), adverse action requires a refusal to grant credit or an unfavorable action regarding an application or existing account. Because no application was submitted, no individual evaluation took place, and no credit decision was made or communicated, no adverse action has occurred.

### 2. Notice Requirements
* **No Notice Triggered:** Under 12 C.F.R. § 1002.9(a)(1) and (c)(1), notice requirements (such as adverse action notices or notices of incompleteness) apply only to applications or existing accounts. 
* **Trigger That Would Change This:** Under Official Interpretation 2(f)-3 and Comment 9-5, an inquiry converts into an application requiring a § 1002.9 notice only if the creditor evaluates information about the consumer, decides not to approve/qualify the consumer, and communicates that negative decision.

### 3. Product Boundaries to Preserve
Under Official Interpretation 2(f)-3 and 2(f)-4, the controlling legal boundary is whether the creditor evaluates consumer data and communicates an individual qualification determination:
* **No Evaluative Messaging:** Do not state or imply whether the visitor qualifies (e.g., avoid copy such as "You qualify," "Pre-approved," or "You do not meet our criteria").
* **Generic / Regional Display Only:** Ensure ZIP code and loan purpose function solely to display standard regional product availability and published rate tiers, without running backend credit scoring, automated underwriting rules, or individualized eligibility screening.
* **Clear Informational Context:** Clearly present displayed rate ranges and criteria as general published guidelines for informational purposes, not an individual credit offer or decision.

### 4. Concrete Next Steps
* **Product:** Verify that the rate-display endpoint only performs static table lookups based on geographic availability and does not pass inputs to underwriting models or decisioning engines.
* **Notices:** Confirm that automated adverse action notice triggers under § 1002.9 remain unlinked from this public inquiry flow.
* **Counsel Review:** Audit the UI boundary where a user chooses to move from viewing rates to formally applying (e.g., clicking "Apply Now") to ensure formal application disclosures and Reg B timing rules attach properly at that step.