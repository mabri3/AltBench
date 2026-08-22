### 1. Legal Classification (Regulation B / ECOA)
* **Inquiry, Not an Application:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-3, whether an interaction is an inquiry or an application depends on the creditor’s actual procedures and how it responds. Presenting general rate ranges and minimum criteria based solely on loan purpose and ZIP code is an inquiry (see Official Interpretation 2(f)-4(i)). Because the site collects no identity or financial data, conducts no individual evaluation, and does not state whether the visitor qualifies, it is not an application.
* **No Adverse Action:** Under 12 C.F.R. § 1002.2(c)(1)(i), adverse action requires a refusal to grant credit requested in an application. Because no application exists and no individual evaluation or decline occurred, no adverse action has taken place.

### 2. Notice Obligations
* **No Notice Required:** Because there is neither an application nor an adverse action, no notice of action taken or notice of incompleteness is triggered under 12 C.F.R. § 1002.9.
* **Trigger to Watch:** Under Official Interpretations 2(f)-3 and 9-5, if the site were to evaluate consumer-specific information, decide to decline credit, and communicate that decision, the inquiry would convert into an application and trigger written adverse action notification requirements under § 1002.9(a)(2).

### 3. Product Boundaries to Preserve
To maintain the inquiry boundary and prevent inadvertently triggering Regulation B application or adverse action rules:
* **No Individual Data Ingestion:** Do not collect personally identifiable information (PII), credit authorization, income, or debt information in this flow.
* **No Evaluative Messaging:** Do not display individualized eligibility determinations (e.g., avoid phrasing like "You qualify," "Pre-approved," or "You do not meet our criteria").
* **Generic/Regional Pricing Only:** Ensure rate ranges and criteria reflect general published offerings for the geographic area, not personalized or risk-scored pricing.
* **Informational Disclaimers:** Include clear disclosures that displayed rates are general informational estimates, not a credit decision or commitment to lend. Note that under Official Interpretations 2(f)-2 and 2(f)-3, disclaimers do not preserve inquiry status if the system actually makes and communicates a credit decision.

### 4. Concrete Next Steps
* **Product:** Confirm that ZIP code and loan purpose inputs only filter general regional tables and do not invoke backend underwriting or scoring logic.
* **Notices:** Ensure no adverse action or incompleteness notice workflows are wired to this public exploratory flow.
* **Counsel Review:** Audit the transition point where a user initiates a formal application (e.g., clicking "Apply Now") to verify that application procedures, disclosures, and 30-day notice timing under 12 C.F.R. § 1002.9(a)(1) attach strictly at that boundary.