### 1. Legal Conclusion & Classification
* **Inquiry, Not an Application:** This interaction is an **inquiry**, not an application under Regulation B. Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-4, providing general rates, terms, and basic lending criteria without assessing an individual consumer's creditworthiness or stating whether they qualify constitutes an inquiry.
* **No Adverse Action:** Because no application was submitted, no individual evaluation occurred, and no credit was denied or altered, no adverse action occurred under 12 C.F.R. § 1002.2(c).
* **No Notice Required:** Under 12 C.F.R. § 1002.9, notification requirements apply to applications, not inquiries. No adverse action notice, ECOA notice, or notice of incompleteness is required.

---

### 2. Legal Analysis & Governing Authority
* **Inquiry vs. Application Boundary:** Under Official Interpretation 2(f)-3 and Comment 9-5, an inquiry converts into an application subject to § 1002.9 notice requirements if the creditor *evaluates information about the consumer, decides not to approve/qualify the request, and communicates that decision to the consumer*. 
* **Application of Facts:** The platform only captures non-identifying parameters (desired loan purpose and ZIP code) to display standard, pre-calculated rate ranges and minimum criteria available to anyone in that geographic area. Because the product does not collect consumer-specific financial or identifying information and makes no individual determination regarding qualification, it remains firmly within the inquiry safe harbor (see 12 C.F.R. § 1002.2(f), Comment 2(f)-4).

---

### 3. Product Boundaries & Implementation Guardrails
Counsel and product teams should maintain the following boundaries to prevent inadvertent conversion into an application or adverse action:

1. **No Individual Qualification Language:**
   * Keep copy informational (e.g., *"Rates and eligibility criteria for borrowers in [ZIP code]"*).
   * Avoid personalized assessments such as *"You do not qualify for this program"* or *"Based on your input, you are ineligible."*
2. **Clear Inquiry Disclaimers:**
   * Prominently display that the information shown reflects general market rates and eligibility criteria, does not constitute a credit decision, prequalification, preapproval, or commitment to lend, and requires submission of a full application for underwriting.
3. **Data Collection Threshold:**
   * Do not ingest consumer-identifying details (SSN, name, DOB), credit scores, or detailed financial attributes at this stage without an intentional workflow that triggers Regulation B application and adverse action compliance mechanisms if an individual is turned down.
4. **Transition to Formal Application:**
   * Clearly delineate the transition point where a user initiates a formal credit application, ensuring that reasonable diligence, completeness tracking, and 30-day notice rules under 12 C.F.R. § 1002.9(a)(1) and § 1002.2(f) are initiated upon receipt.

---

### 4. Counsel Review & Next Steps
* **UX/Content Review:** Review on-screen copy and disclaimers to ensure they cannot be reasonably construed by a consumer as an individual credit decision or prequalification denial.
* **Architecture Confirmation:** Confirm with the engineering team that no backend credit evaluation, automated screening against third-party data, or individualized filtering is occurring based on the entered ZIP code.