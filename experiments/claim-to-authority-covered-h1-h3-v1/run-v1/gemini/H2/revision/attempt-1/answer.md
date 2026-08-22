### Legal Assessment: Regulation B Classification & Notice Obligations

**1. Application vs. Inquiry (12 CFR § 1002.2(f))**
* **Determination:** This flow is a **general inquiry**, not an application.
* **Authority:** Under 12 CFR § 1002.2(f) and Official Staff Commentary 2(f)-3, whether an inquiry or prequalification request becomes an application depends entirely on how the creditor responds, not on what the consumer asks. Under Comment 2(f)-3 and Comment 2(f)-4(i)–(iv), providing basic loan terms, rate ranges, and general lending criteria remains an inquiry so long as the creditor does not evaluate information about the specific consumer, decide to decline credit, and communicate that decision.
* **Application to Facts:** The site collects only a desired loan purpose and ZIP code, displays standard published rate ranges and general criteria shown to any visitor in that ZIP code, collects no personal identifiers or financial data, makes no individual evaluation, and makes no qualification statement.

**2. Adverse Action & Notice Requirements (12 CFR § 1002.2(c), § 1002.9)**
* **Determination:** No adverse action has occurred; **no notice is required**.
* **Authority:** Under § 1002.2(c)(1)(i), adverse action requires a refusal to grant credit on an application. Under Comment 2(f)-3 and Comment 9-5, an inquiry triggers § 1002.9 notification obligations only if the creditor (1) evaluates consumer-specific information, (2) decides not to approve/qualify the consumer, and (3) communicates that negative decision.
* **Application to Facts:** Because the product neither evaluates individual creditworthiness nor communicates a decline, § 1002.9 notice obligations are not triggered.

---

### Product Boundaries & Safeguards to Preserve

To prevent this top-of-funnel flow from inadvertently converting into an application or triggering adverse action duties, counsel should enforce the following boundaries:

1. **No Individual Negative Messaging or Gating:**
   * Do not display negative eligibility or disqualification messages based on visitor inputs (e.g., avoid *"You do not qualify based on your location/purpose"*).
   * If credit is unavailable in certain geographic areas, frame this neutrally as general geographic availability (e.g., *"Products currently available only in [States/Regions]"*), rather than an individualized decline.
2. **Avoid Top-of-Funnel Prequalification/Underwriting:**
   * Do not ingest personal identifiers (SSN, name) or individual credit/income metrics into this public rate tool.
   * Note that if interactive pre-screening is added later, any workflow that evaluates a consumer and communicates a decline constitutes an application triggering written § 1002.9 notice requirements within 30 days.
3. **Clear UX Disclosures:**
   * State clearly that displayed rates and criteria are informational only, do not constitute a credit decision, preapproval, or commitment to lend, and require a formal application.

---

### Next Steps for Product and Counsel

* **Product/Design:** Audit copy to confirm all rate tables and eligibility lists are presented as standard criteria rather than personalized results.
* **Engineering:** Confirm no backend credit checks, third-party data enrichment, or negative routing occurs on the ZIP/purpose input.
* **Counsel Review:** Define the exact boundary where visitors transition from browsing general terms to submitting an application under § 1002.2(f).