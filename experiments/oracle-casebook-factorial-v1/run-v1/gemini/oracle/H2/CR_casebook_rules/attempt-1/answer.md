### Legal Assessment & Classification

1. **Inquiry vs. Application (12 C.F.R. § 1002.2(f))**
   * **Conclusion:** This interaction is an **inquiry**, not an application.
   * **Authority:** Under 12 C.F.R. § 1002.2(f) and Official Staff Commentary (Comment 2(f)-3, Comment 2(f)-4, and Comment 9-5), a creditor is encouraged to provide general loan terms and rate quotes. An inquiry only converts into an application if the creditor evaluates information about the consumer, decides to decline the request, and communicates that decision.
   * **Application to Facts:** The visitor provides only high-level criteria (loan purpose and ZIP code). The creditor collects no identity or financial data, performs no individual credit evaluation, and makes no statement regarding whether the visitor qualifies.

2. **Adverse Action & Notice Duties (12 C.F.R. §§ 1002.2(c), 1002.9)**
   * **Conclusion:** There is **no adverse action**, and **no Regulation B notice is required**.
   * **Authority:** Under § 1002.2(c)(1), adverse action requires a refusal or unfavorable action on an application or account. Because this interaction remains an inquiry and no credit decision was made or communicated, § 1002.9 notification requirements do not apply.

---

### Key Product Boundary to Preserve

The critical legal boundary is the line between **inquiry** and **evaluation/decline**:
* **Do not evaluate or reject individually:** Under Comment 2(f)-3 and Comment 9-5, if the site begins evaluating user-specific creditworthiness data (e.g., credit score, income, debt, or third-party reports) and communicates that the consumer is ineligible or will not be approved, the flow becomes an application triggering written adverse action notice obligations under § 1002.9(a)(2) (including specific principal reasons and ECOA notices).
* **Labels do not control:** Product terminology (e.g., "rate check," "estimator," or "preview") cannot shield an interaction if the backend actually evaluates consumer data and communicates a denial.

---

### Concrete Next Steps

1. **Product & UX:**
   * Maintain current informational messaging making clear that displayed rate ranges and criteria are general, published terms and do not constitute an offer, preapproval, or individual qualification.
   * Ensure user inputs at this stage remain limited to generic parameters (e.g., ZIP code, desired loan amount/purpose) without collecting identifying or credit-qualifying data.
2. **Notices:**
   * No ECOA adverse action or incompleteness notices are required for this flow.
3. **Counsel Review:**
   * Review the transition point in the user journey where the visitor moves from this public rate-table view into the actual loan application or prequalification funnel to ensure that § 1002.9 notice triggers and 30-day decision clocks are properly implemented upon receipt of applicant data.

*(Note: This analysis assumes no automated behind-the-scenes consumer identity resolution or credit screening is occurring on the visitor's IP/device.)*