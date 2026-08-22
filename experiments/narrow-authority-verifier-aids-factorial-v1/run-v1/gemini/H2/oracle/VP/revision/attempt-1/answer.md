### Legal Classification (Regulation B)
* **Inquiry, Not an Application:** Under 12 C.F.R. § 1002.2(f) and Official Staff Commentary 2(f)-3 and 2(f)-4(i), providing general loan terms, interest rates, and minimum eligibility criteria in response to high-level parameters (loan purpose and ZIP code) constitutes an inquiry, not an application. Because the creditor collects no identifying or financial data and does not evaluate individual creditworthiness, the interaction has not crossed into an application.
* **No Adverse Action:** Under 12 C.F.R. § 1002.2(c)(1)(i) and Comment 2(f)-3, adverse action requires a refusal to grant credit on an application or an evaluation resulting in a communicated decline. Because there is no application, no individualized evaluation, and no negative determination communicated to the visitor, no adverse action has occurred.

### Notice Requirements
* **No Notice Triggered:** Under 12 C.F.R. § 1002.9(a)(1) and § 1002.9(c)(1), notice obligations (such as an adverse action notice or notice of incompleteness) apply only upon receiving an application or taking adverse action. Under Comment 2(f)-3 and Comment 9-5, providing informational loan terms without evaluating or declining the consumer requires no notice under § 1002.9. (Companion FCRA notice duties are likewise untriggered as no consumer report was accessed or used.)

### Product Boundaries to Preserve
To ensure this informational flow remains strictly an inquiry and does not inadvertently convert into an application or adverse action:
1. **No Ingestion of Identifying or Financial Data:** Do not collect PII, Social Security numbers, income, debt details, or credit check authorization in this workflow.
2. **No Evaluative or Qualification Messaging:** Avoid presenting individualized feedback (e.g., "You qualify," "Pre-approved," or "You do not meet our criteria"). Under Comment 2(f)-4(iii)–(iv), explaining basic lending criteria is permissible, but telling a consumer whether they qualify triggers application treatment.
3. **Generic / Regional Presentation Only:** Verify that displayed rate ranges and criteria reflect published baseline terms for the geographic market rather than personalized, risk-based pricing.
4. **Informational Disclaimers:** Display clear disclosures stating that rates and terms are informational estimates only and do not constitute an offer, pre-qualification, or commitment to lend.

### Concrete Next Steps
* **Product:** Confirm that ZIP code logic strictly filters regional product availability and does not invoke backend underwriting rules or scoring.
* **Notices:** Verify that no automated adverse action or incompleteness notice pipelines are wired to this rate-lookup page.
* **Counsel Review:** Audit the transition point where a user moves from browsing rates to initiating a formal application (e.g., clicking "Apply Now") to ensure application disclosures, consent capture, and 30-day Reg B decision timing (§ 1002.9(a)(1)) attach properly at that boundary.