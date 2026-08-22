### 1. Legal Classification (Regulation B / ECOA)
* **Inquiry Only, Not an Application:** Under 12 C.F.R. § 1002.2(f), an application is a request for credit made in accordance with the creditor's procedures. Official Interpretation 2(f)-2 establishes that actual creditor practices control. Under Official Interpretation 2(f)-3 and 2(f)-4, providing basic loan terms, rate ranges, and general lending criteria without evaluating a consumer's creditworthiness constitutes an inquiry rather than an application.
* **No Adverse Action:** Under 12 C.F.R. § 1002.2(c)(1)(i), adverse action requires a refusal to grant credit requested in an application. Because the site collects no personal or financial details, conducts no individual evaluation, and makes no credit decision, no adverse action has occurred (see Official Interpretations 2(f)-3 and 2(f)-4(iii)).

### 2. Notice Requirements
* **No Notice Triggered:** Because this workflow is solely an inquiry, no notice of adverse action under 12 C.F.R. § 1002.9(a) or notice of incompleteness under § 1002.9(c) is required. Under Official Interpretation 9-5 and Comment 2(f)-3, notification obligations attach only if the creditor evaluates information about the consumer, decides to decline the request, and communicates that negative decision.

### 3. Product Boundaries to Preserve
Under Official Interpretations 2(f)-3 and 2(f)-4, the inquiry boundary turns on the creditor's conduct and response, not product labels:
* **No Individual Evaluation or Underwriting:** Do not run backend credit-scoring models, automated rule checks, or risk-based adjustments against user inputs.
* **No Qualification Statements:** Avoid evaluative messaging such as "You qualify," "Pre-approved," or "You do not meet our criteria." Comment 2(f)-4(iii)–(iv) emphasizes describing basic lending policies without telling the consumer whether they qualify.
* **Standard Published Information:** Keep rate ranges and minimum criteria strictly general and tied to regional product availability rather than personalized pricing.
* **Clear Informational Context:** Present rates and criteria as general lending parameters for informational purposes.

### 4. Concrete Next Steps
* **Product:** Confirm that ZIP code and purpose selections map exclusively to static regional rate and criteria tables without invoking scoring algorithms.
* **Notices:** Verify that no automated Regulation B notice generation hooks are wired to this informational tool.
* **Counsel Review:** Audit the transition point where a user navigates from viewing general terms to initiating formal application intake (e.g., clicking "Apply Now") to ensure application disclosures, consent capture, and § 1002.9 timing requirements attach precisely at that boundary.