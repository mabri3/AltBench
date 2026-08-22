### Legal Analysis: Application & Adverse Action under Regulation B

**1. Inquiry vs. Application (§ 1002.2(f))**
* **Conclusion:** This flow is a **general inquiry**, not an "application."
* **Authority:** Under 12 CFR § 1002.2(f) and Official Staff Interpretation Comment 2(f)-3, whether an inquiry becomes an application depends on how the creditor responds to the consumer. A creditor is encouraged to provide information about loan terms; so long as the creditor does not evaluate information about the individual consumer, decide to decline, and communicate that decision, the interaction remains an inquiry (see Comment 2(f)-4(i)–(iv)).
* **Application to Facts:** Because the site only collects a general loan purpose and ZIP code, presents the same standard rate ranges and minimum criteria shown to any visitor in that ZIP code, collects no personal identifiers or financial data, and conducts no individual assessment, it does not constitute an application under creditor procedures.

**2. Adverse Action & Notice Requirements (§ 1002.2(c), § 1002.9)**
* **Conclusion:** No adverse action has occurred; **no notice is required**.
* **Authority:** Under 12 CFR § 1002.2(c)(1), adverse action requires a refusal to grant credit on an application or an unfavorable account change. Under Comment 2(f)-3 and Comment 9-5 (Prequalification requests), an inquiry triggers § 1002.9 adverse action notice obligations only if the creditor evaluates consumer-specific information, decides not to approve, and communicates that decline.
* **Application to Facts:** Because there is no consumer-specific evaluation and no communication of a credit decline or qualification determination, § 1002.9 notice obligations are not triggered.

---

### Product Boundaries & Operational Safeguards to Preserve

To ensure this informational tool does not inadvertently cross the statutory threshold into an application or trigger adverse action requirements:

1. **No Automated Declines or Negative Eligibility Messaging:**
   * Do not display messages indicating that a visitor is ineligible, disqualified, or denied based on their inputs (e.g., do not say *"You do not qualify in this ZIP code"*).
   * If lending is unavailable in certain ZIP codes or for certain loan purposes, present this as general product availability/footprint disclosures (e.g., *"Products not available in [Region]"*), not as an individualized credit denial.
2. **Preserve Separation from Underwriting & Prequalification:**
   * Avoid collecting personal identifiers (SSN, name, address) or individual financial metrics (income, credit score estimates) in this public top-of-funnel flow.
   * If interactive rate calculators or prequalification tools are introduced later, ensure any logic that declines a consumer based on inputted criteria routes directly into § 1002.9 notice workflows.
3. **UX & Disclosure Baseline:**
   * Maintain clear disclosure language stating that rate ranges and criteria are informational only, do not constitute a credit decision, preapproval, or offer to lend, and that formal evaluation requires submitting a full application.

---

### Recommended Next Steps

* **Product/Design:** Audit copy to confirm rate ranges and eligibility lists are framed neutrally as general criteria rather than personal pre-screening.
* **Engineering:** Verify that no behind-the-scenes credit screening, third-party data enrichment, or negative routing occurs on the ZIP/purpose submission.
* **Counsel Review:** Review the transition point in the user journey where visitors move from browsing rate ranges to initiating a formal application under § 1002.2(f).

*(Note: This analysis is provided for internal product counsel evaluation and does not constitute formal legal advice to an end user.)*