### Legal Conclusion

**1. Application & Adverse Action Status:** 
This interaction is an **inquiry**, not an application or an adverse action under Regulation B (12 C.F.R. § 1002.2). 
- Under **12 C.F.R. § 1002.2(f)** and **Official Interpretation 2(f)-3 & 2(f)-4**, providing general rate ranges, terms, or lending criteria in response to basic informational inputs without evaluating the consumer's creditworthiness does not constitute an application.
- Under **12 C.F.R. § 1002.2(c)**, adverse action requires a refusal of an application, an unfavorable change in terms, or a refusal to increase credit. Because no application was submitted, no individual evaluation occurred, and no negative credit decision was made or communicated, no adverse action has occurred (see also **Official Interpretation 9-5**).

**2. Notice Requirements:**
No adverse action notice, notice of incompleteness, or other action-taken disclosure is required under **12 C.F.R. § 1002.9**.

---

### Material Issues & Product Boundaries to Preserve

Under Official Interpretation 2(f)-3, *how the creditor responds* controls whether an inquiry becomes an application, not how the product is labeled. Counsel should establish and enforce the following product guardrails:

1. **No Individual Evaluation or Screening:** Ensure the site does not evaluate individual eligibility (e.g., using ZIP code or purpose to silently gatekeep, screen out, or declare a consumer "ineligible" or "declined").
2. **No Qualification Statements:** The UI must not communicate whether the specific visitor qualifies or would be approved/denied for credit.
3. **Informational Framing:** Keep clear UI copy explaining that displayed rates and criteria are general, published terms and that submitting a formal credit application is required for an eligibility decision.
4. **No Implicit Third-Party Data Pulls:** Confirm the system does not pull consumer reports, device-derived credit proxies, or third-party financial data in the background.

---

### Concrete Next Steps

- **Product / UX:** Confirm on-screen messaging states that rate tables and criteria are general marketing information and do not represent a credit decision or offer of credit.
- **Engineering / Data:** Audit back-end telemetry and routing logic to verify that entering a ZIP code or loan purpose only filters standard product tables and triggers no automated underwriting or adverse decision logic.
- **Counsel Review:** Re-review the workflow if the product team introduces additional input fields (e.g., income, credit score estimates, debt obligations) or conditional logic that tells users they "do not meet criteria" before formal application intake.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute a substitute for counsel's independent legal evaluation.)*