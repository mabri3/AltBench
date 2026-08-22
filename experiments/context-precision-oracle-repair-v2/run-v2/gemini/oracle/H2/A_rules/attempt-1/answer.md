### Legal Analysis under Regulation B (12 C.F.R. Part 1002)

**1. Inquiry vs. Application**
* **Conclusion:** This interaction constitutes an **inquiry**, not an application.
* **Authority:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-3 and 2(f)-4, providing general loan terms, published rate ranges, or basic lending policies without evaluating information about the consumer or communicating whether the consumer qualifies is treated as an inquiry rather than an application. 
* **Application to Facts:** Because the site collects only high-level parameters (desired loan purpose and ZIP code), collects no identity or financial information, performs no individual evaluation, and makes no representation regarding qualification, the visitor has not submitted an application.

**2. Adverse Action & Notice Requirements**
* **Conclusion:** No adverse action has occurred, and **no notice is required** under § 1002.9.
* **Authority:** Under 12 C.F.R. § 1002.2(c)(1)(i), adverse action generally requires a refusal to grant credit requested in an application. Under Official Interpretation 2(f)-3 and Comment 9-5, an inquiry only converts to an application triggering adverse action notice duties under § 1002.9 if the creditor evaluates information about the consumer, decides to decline the request, and communicates that negative decision to the consumer.
* **Application to Facts:** Presenting uniform, published terms and eligibility criteria to all visitors in a ZIP code does not constitute a denial or credit decision.

---

### Key Product Boundary to Preserve
To prevent an informational inquiry from inadvertently converting into an application triggering § 1002.9 requirements:
1. **No Individualized Qualification Statements:** Do not tell the visitor whether they qualify or do not qualify based on entered data.
2. **No Data Evaluation / Screening:** Do not collect credit/financial data or run back-end underwriting/filtering rules that reject users before they reach formal application flows.
3. **Clear Informational Disclaimers:** Display clear disclosures that rate ranges and criteria are general guidelines/estimates and do not constitute an offer, preapproval, or credit decision.

---

### Concrete Next Steps
* **Product:** 
  * Confirm that the UI copy framing rate ranges and minimum criteria is strictly descriptive (e.g., "Typical rates for this area" or "General eligibility criteria") rather than personalized (e.g., "You are eligible for...").
  * Ensure the call-to-action transitions the user into a clearly demarcated application/prequalification flow where required disclosures and notice workflows are activated.
* **Notices:** No notice triggers or mailings are needed for this public viewing step.
* **Counsel Review:** 
  * Review screen flows, microcopy, and disclaimers to ensure no language implies an individualized credit assessment.
  * Audit backend routing to ensure entering an unsupported ZIP code or purpose displays a standard "product unavailable in this region" informational message rather than an individual credit decline.

*(Note: This analysis is provided for internal in-house product counsel support and does not constitute formal legal advice or a substitute for specific legal review.)*