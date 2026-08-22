### Legal Analysis & Conclusions

**1. Application Status (12 C.F.R. § 1002.2(f))**
* **Conclusion:** This interaction is an **inquiry**, not an **application** under Regulation B.
* **Authority:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-3 & 2(f)-4, providing basic loan terms, general interest rate ranges, or lending criteria without evaluating consumer-specific creditworthiness or communicating whether the consumer qualifies constitutes an inquiry rather than an application.
* **Application to Facts:** The site collects only a desired loan purpose and ZIP code, collects no identifying or financial information, performs no individual credit evaluation, and displays standard published rate ranges and general eligibility criteria applicable to any visitor in that ZIP code.

**2. Adverse Action (12 C.F.R. § 1002.2(c))**
* **Conclusion:** No **adverse action** has occurred.
* **Authority:** Under 12 C.F.R. § 1002.2(c)(1) and Official Interpretation 2(f)-3 and Comment 9-5, an inquiry only converts into an application triggering adverse action rules if the creditor evaluates information about the consumer, decides to decline the request, and communicates that denial to the consumer. Because no evaluation or denial takes place, there is no adverse action.

**3. Notice Obligations (12 C.F.R. § 1002.9)**
* **Conclusion:** **No notice is required** under Regulation B.
* **Authority:** The notice requirements of 12 C.F.R. § 1002.9 (such as adverse action or incompleteness notices) apply only to applications and existing accounts. Informational inquiries do not trigger notice requirements.

---

### Product Boundaries to Preserve
To prevent this informational inquiry tool from inadvertently crossing into an application or triggering adverse action obligations:
1. **No Individualized Evaluation:** Do not run credit checks, scoring algorithms, or automated rules against user-entered data to filter or restrict the display.
2. **Neutral, Informational Presentation:** Ensure the UI copy explicitly presents rates and criteria as general, published terms for that geographic area, rather than personalized quotes.
3. **Avoid Qualification Statements:** Do not include language stating or implying that the user qualifies, is prequalified, or is ineligible/rejected based on their inputs.
4. **Data Minimization:** Maintain the boundary of not collecting personally identifiable information (PII) (e.g., SSN, full name, DOB) or financial details (e.g., income, debt) on this screen.

---

### Concrete Next Steps
* **Product / Engineering:**
  * Verify that entering a ZIP code or purpose does not trigger any background consumer report or credit pull (which would implicate FCRA, 15 U.S.C. § 1681m).
  * Include clear disclosures stating that published rates and criteria are estimates for informational purposes only and do not constitute an offer of credit or an approval.
* **Notices:** No adverse action or incompleteness notices are required or should be generated for this flow.
* **Legal Review:** Review UI copy, disclaimers, and transition points where the user proceeds from viewing general rates into a formal application flow to ensure clear demarcation.