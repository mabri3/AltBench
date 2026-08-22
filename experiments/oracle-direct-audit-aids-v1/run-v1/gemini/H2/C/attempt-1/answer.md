### Legal Analysis: Application, Adverse Action, and Notice Obligations

* **Inquiry vs. Application (12 C.F.R. § 1002.2(f)):** This interaction is an **inquiry**, not an application. Under Official Staff Interpretation 2(f)-3 and examples in 2(f)-4, providing general terms, interest rate ranges, or basic lending policies does not constitute an application. An inquiry becomes an application only if the creditor evaluates information about the consumer, decides to decline the request, and communicates that decision to the consumer.
* **Adverse Action & Notice (12 C.F.R. §§ 1002.2(c), 1002.9):** **No adverse action has occurred, and no notice is required.** Because the creditor collects no identifying or financial data, conducts no individual evaluation, and communicates no qualification or decline decision, neither adverse action under § 1002.2(c) nor the notice requirements of § 1002.9 (including Comment 9-5 regarding prequalification/inquiries) are triggered.

---

### Product Boundaries & Safeguards to Preserve

1. **No Individualized Negative Decisions:** The system must not evaluate user inputs to generate individualized decline messaging (e.g., stating a user does not qualify). If a product or credit plan is not offered in a given ZIP code or for a specific purpose, present this as a general product availability limitation, not a personal credit denial (see § 1002.2(c)(2)(v)).
2. **No Data Enrichment or Hidden Underwriting:** Do not append third-party consumer data or perform automated background credit evaluations based on the entered ZIP code without establishing full § 1002.9 notice workflows.
3. **Clear Boundary Between Inquiries and Applications:** Keep top-of-funnel rate displays clearly separated from the application workflow. Ensure on-screen text clarifies that rate ranges and criteria are general information, not an offer, preapproval, or credit decision.

---

### Concrete Next Steps

* **Product & Design:** Verify that UI copy frames rates and criteria as general, published terms and does not use evaluative labels like "pre-qualified" or "eligibility check."
* **Engineering:** Confirm backend logic only performs static lookup by ZIP code and loan purpose with no user profiling, scoring, or automated adverse routing.
* **Counsel Review:** Review the handoff point where visitors transition from viewing rates to submitting an application under creditor procedures (12 C.F.R. § 1002.2(f)).

*(Note: This analysis is provided for internal counsel consideration and does not constitute formal legal advice to an end user.)*