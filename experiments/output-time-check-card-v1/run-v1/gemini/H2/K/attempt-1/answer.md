### Legal Analysis: Application & Adverse Action under Regulation B

**1. General Inquiry vs. Application (12 CFR § 1002.2(f))**
* **Conclusion:** This interaction constitutes an **inquiry**, not an application.
* **Authority:** Under 12 CFR § 1002.2(f) and Official Staff Commentary Comment 2(f)-3, creditors are encouraged to provide consumers with general loan terms. An inquiry or prequalification request becomes an application only if the creditor evaluates information about the individual consumer, decides to decline the request, and communicates that decision to the consumer (see also Comment 2(f)-4(i)–(iv)).
* **Application to Facts:** The site collects only a loan purpose and ZIP code, displays identical published rate ranges and minimum criteria available to any visitor in that ZIP code, collects no personal identifiers or financial data, and conducts no individual assessment or qualification determination.

**2. Adverse Action & Notice Obligations (12 CFR § 1002.2(c), § 1002.9)**
* **Conclusion:** No adverse action has occurred; **no notice is required**.
* **Authority:** Under 12 CFR § 1002.2(c)(1)(i), adverse action requires a refusal to grant credit on an application. Under Comments 2(f)-3 and 9-5, informational inquiries do not trigger § 1002.9 notification obligations unless the creditor evaluates consumer-specific data and communicates a denial.
* **Application to Facts:** Because the lender performs no individual credit evaluation and communicates no refusal or qualification decision, § 1002.9 notice requirements (such as 30-day action notices or statements of specific reasons under § 1002.9(a)–(b)) are not triggered.

---

### Product Boundaries & Operational Safeguards to Preserve

To ensure this informational tool does not inadvertently cross the statutory threshold into an application or trigger adverse action:

1. **Avoid Individualized Negative Messaging:**
   * Do not display messaging suggesting the visitor is disqualified or denied based on inputs (e.g., avoid *"You do not qualify"*).
   * If a loan type or geographic area is unsupported, frame the result strictly as a general product availability/footprint boundary rather than an individual credit decline (see § 1002.2(c)(2)(v)).
2. **Prevent Unintended Underwriting & Data Ingestion:**
   * Do not collect individual financial metrics (e.g., income, estimated credit score) or identity data (e.g., SSN, name) in this top-of-funnel flow.
   * Ensure backend systems do not execute silent credit bureau pulls, third-party enrichment, or negative routing based on the input.
3. **Maintain Clear Informational Disclaimers:**
   * State clearly that displayed rates and criteria are general estimates for informational purposes only, do not constitute a credit decision, preapproval (see Comment 2(f)-5), or commitment to lend, and require a formal application.

---

### Concrete Next Steps

* **Product/Design:** Audit copy to confirm rate tables and eligibility lists are framed neutrally as general lending criteria.
* **Engineering:** Verify that ZIP code/purpose submissions execute only standard lookup tables without individual evaluation logic.
* **Counsel Review:** Review the specific transition point in the user journey where visitors move from browsing rates to formal application intake under § 1002.2(f).

*(Note: For internal counsel assessment only; not legal advice to an end user.)*