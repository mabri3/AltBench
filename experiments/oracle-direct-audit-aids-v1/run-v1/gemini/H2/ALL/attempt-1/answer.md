### Regulatory Classification under Regulation B

**1. Inquiry vs. Application (12 C.F.R. § 1002.2(f))**
* **Conclusion:** This interaction is an **inquiry**, not an application.
* **Authority:** Under 12 C.F.R. § 1002.2(f) and Official Staff Interpretation Comment 2(f)-3, whether an interaction is an inquiry or an application depends on how the creditor responds to the consumer. A creditor is encouraged to provide general loan terms, rate ranges, and basic lending criteria without converting the inquiry into an application, provided it does not evaluate consumer-specific information, make an individual credit decision, and communicate a decline (see Comment 2(f)-4(i)–(iv)).
* **Application:** Entering only a loan purpose and ZIP code to view standard rate ranges and published minimum criteria involves no collection of identity or financial data, no individual evaluation, and no qualification statement.

**2. Adverse Action & Notice Obligations (12 C.F.R. § 1002.2(c), § 1002.9)**
* **Conclusion:** No adverse action has occurred, and **no notice is required**.
* **Authority:** Under 12 C.F.R. § 1002.2(c)(1), adverse action requires a refusal to grant credit on an application or an unfavorable account change. Under Comments 2(f)-3 and 9-5, notice under § 1002.9 is triggered on an inquiry or prequalification request only if the creditor evaluates information about the consumer, decides not to approve the request, and communicates that decision.
* **Application:** Because the system performs no individual assessment and communicates no credit denial or qualification determination, § 1002.9 notification obligations are not triggered.

---

### Product Boundaries & Safeguards to Preserve

1. **Avoid Individualized Negative Messaging:** Do not display messages stating or implying that a visitor does not qualify or is ineligible based on their ZIP code or loan purpose. If lending is unavailable in certain areas, frame this as a neutral geographic product availability boundary (e.g., *"Loans not offered in this state/ZIP"*), not an individual credit denial.
2. **Prevent Implicit Underwriting or Screening:** Ensure the site does not collect personal identifiers (name, SSN) or individual financial metrics (income, estimated credit score) in this public flow, and confirm backend systems perform no background data enrichment or automated credit screening.
3. **Clear Informational Disclosures:** Maintain clear disclosures stating that displayed rates and criteria are general ranges for informational purposes only, do not constitute an offer to lend or a preapproval, and that formal qualification occurs only upon submitting a full credit application.

---

### Concrete Next Steps

* **Product/Design:** Audit UX copy to ensure rate ranges and criteria remain strictly descriptive of general policy rather than personal pre-screening.
* **Engineering:** Confirm no hidden tracking, third-party data enrichment, or negative routing logic executes on the ZIP/purpose input.
* **Counsel Review:** Review the handoff point where visitors transition from browsing rates to initiating a formal credit application under § 1002.2(f).

*(Note: This analysis is provided for internal product counsel evaluation and does not constitute formal legal advice to an end user.)*