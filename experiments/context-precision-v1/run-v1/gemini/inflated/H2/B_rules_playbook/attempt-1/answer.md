### Legal & Regulatory Analysis

**1. Application Status (12 C.F.R. § 1002.2(f))**
* **Conclusion:** This interaction is an **inquiry**, not an application.
* **Authority:** Under 12 C.F.R. § 1002.2(f) and Official Staff Commentary 2(f)-3 and 2(f)-4, providing general loan terms, published rate ranges, or basic eligibility criteria to a consumer does not constitute an application so long as the creditor does not evaluate information about the consumer, make a credit decision, and communicate that decision to the consumer.
* **Application to Facts:** Because the site collects only high-level parameters (loan purpose and ZIP code), gathers no identifying or financial information, conducts no individual evaluation, and makes no statement regarding whether the visitor qualifies, the flow remains purely informational.

**2. Adverse Action & Notice Requirements (12 C.F.R. § 1002.2(c), § 1002.9)**
* **Conclusion:** There is **no adverse action** and **no notice requirement** under Regulation B.
* **Authority:** Under 12 C.F.R. § 1002.2(c)(1)(i), adverse action generally requires a refusal to grant credit requested in an application. Under 12 C.F.R. § 1002.9(a) and Official Interpretation 9-5, notification duties are triggered only by action taken on applications (or inquiries that are converted into applications via an individual credit evaluation and decline). Because no application or denial occurred, no ECOA notice or statement of reasons is required.

---

### Product Boundaries & Recommended Next Steps

1. **Preserve the Inquiry Boundary in the UI/UX:**
   * Ensure all displayed rate ranges, APRs, and minimum criteria are clearly framed as general marketing/informational terms rather than individualized pre-approval or qualification quotes.
   * Include standard disclaimers stating that the displayed rates are general published terms and do not represent a commitment to lend or a determination of creditworthiness.

2. **Prevent "Accidental Applications":**
   * If the product team later introduces user-specific inputs (e.g., credit score range, income, debt, or SSN) or automated backend screening that filters out or declines users based on those inputs, the flow will cross from an inquiry into an application under Comment 2(f)-3, triggering 12 C.F.R. § 1002.9 adverse action notice requirements.
   * Maintain a distinct, explicit transition when a user chooses to move from browsing published rates to submitting a formal prequalification or credit application.

3. **Counsel Review Action Items:**
   * Review the public site copy and disclosures to confirm no language implies individualized qualification.
   * Verify that no background consumer reporting or device/identity enrichment (FCRA/ECOA data) is tied to the ZIP code/purpose lookup.

*(Note: This analysis is provided for internal product counseling guidance and does not constitute formal legal advice to an end user.)*