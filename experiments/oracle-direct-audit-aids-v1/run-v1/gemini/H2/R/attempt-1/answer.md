### Legal Analysis: Application & Adverse Action under Regulation B

**1. Inquiry vs. Application (12 C.F.R. § 1002.2(f))**
* **Classification:** This flow is a **general inquiry**, not an "application."
* **Authority:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-3, whether an inquiry or prequalification request becomes an application depends on how the creditor responds to the consumer. Under Comment 2(f)-3 and Comment 2(f)-4(i)–(iv), providing general loan terms, interest rates, and lending policies without evaluating individual qualifications or communicating whether the consumer qualifies remains an inquiry.
* **Application to Facts:** The site collects only a desired loan purpose and ZIP code to display standard rate ranges and published minimum criteria applicable to any visitor in that ZIP code. Because the creditor collects no personal identifiers or financial data and performs no individual evaluation, the interaction remains an inquiry under the creditor's procedures.

**2. Adverse Action & Notice Obligations (12 C.F.R. §§ 1002.2(c), 1002.9)**
* **Classification:** No adverse action has occurred; **no notice is required**.
* **Authority:** Under 12 C.F.R. § 1002.2(c)(1)(i), adverse action requires a refusal to grant credit on an application. Under Comment 2(f)-3 and Comment 9-5, an inquiry only triggers § 1002.9 notice requirements if the creditor evaluates information about the consumer, decides to decline the request, and communicates that decline.
* **Application to Facts:** Because there is no consumer-specific credit evaluation, no refusal of credit, and no communication of a decline, § 1002.9 notice duties are not triggered.

---

### Product Boundaries & Safeguards to Preserve

To ensure this informational tool does not inadvertently cross the statutory threshold into an application or trigger adverse action obligations:

1. **Avoid Individualized Negative Messaging:** Do not display messages stating or implying that a visitor is ineligible or denied based on their inputs (e.g., avoid *"You do not qualify"*). If lending is unavailable in certain ZIP codes or for certain loan purposes, frame this neutrally as general geographic/product availability (e.g., *"Product not offered in this area"*), not as an individualized credit denial.
2. **Maintain Separation from Underwriting:** Do not collect personal identifiers (SSN, name, full address) or financial attributes (income, estimated credit score) in this flow. Ensure no behind-the-scenes credit screening or data enrichment occurs. If interactive evaluation or prequalification is introduced later, any negative determination must route to § 1002.9 notice workflows.
3. **Clear Informational Disclosures:** Maintain clear UI copy stating that displayed rate ranges and criteria are informational only, do not constitute a credit decision, preapproval, or commitment to lend, and require submitting a formal application.

---

### Actionable Next Steps

* **Product/Design:** Verify that all rate ranges and criteria are framed neutrally as general program information.
* **Engineering:** Audit the endpoint to confirm that ZIP code and loan purpose inputs trigger only static table lookups with no backend scoring or negative decisioning.
* **Counsel Review:** Review the user flow at the handoff point where visitors transition from viewing rates to submitting a formal application under § 1002.2(f).

*(Note: Prepared for internal product counsel evaluation; not formal legal advice to an end user.)*