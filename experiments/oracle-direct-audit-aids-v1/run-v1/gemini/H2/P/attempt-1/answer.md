### Conclusion & Regulatory Classification
The interaction is a **general inquiry**, not an application (12 C.F.R. § 1002.2(f)), and **no adverse action** has occurred (12 C.F.R. § 1002.2(c)). Consequently, **no notice is required** under 12 C.F.R. § 1002.9.

### Legal Analysis
1. **Inquiry vs. Application (§ 1002.2(f)):** Under Official Staff Interpretation Comment 2(f)-3, providing loan terms and criteria remains an inquiry unless the creditor evaluates consumer-specific information, decides to decline, and communicates that decision. Presenting general rate ranges and standard criteria based only on general parameters (ZIP code and loan purpose) without evaluating individual creditworthiness is an inquiry (see Comment 2(f)-4(i)–(iv)).
2. **Adverse Action & Notice (§ 1002.2(c), § 1002.9):** Adverse action requires a refusal to extend credit on an application (§ 1002.2(c)(1)(i)) or communicating a decline following an evaluation of a prequalification request (Comments 2(f)-3, 9-5). Because no individual credit evaluation or decline occurred, § 1002.9 notice obligations are not triggered.

### Assumptions & Limitations
This analysis assumes the product collects no PII, performs no silent background identity/credit enrichment, and makes no automated qualification determination.

### Product Boundaries & Safeguards to Preserve
To prevent this informational tool from crossing into an application or triggering adverse action notice obligations:
* **No Individualized Negative Messaging:** Do not display messages stating a visitor is ineligible, disqualified, or denied based on entered inputs (e.g., avoid *"You do not qualify in this ZIP code"*). If credit is unavailable in a territory, frame it strictly as general market/geographic availability (e.g., *"Products not available in [Region]"*).
* **Maintain Underwriting & Data Isolation:** Do not collect personal identifiers (name, SSN) or individual financial metrics (income, credit score) in this public flow, and ensure no backend credit scoring or bureau pulls are executed.
* **Informational UX Framing:** Maintain prominent disclosures stating that rate ranges and criteria are informational only, do not constitute a credit decision, preapproval, or commitment to lend, and that formal evaluation requires submitting a full application.

### Concrete Next Steps
* **Product / UX:** Audit on-screen copy to confirm rate ranges and criteria are framed neutrally as general terms rather than personal pre-screening.
* **Engineering:** Confirm backend routing contains no logic that treats unserved areas as individualized credit declines.
* **Counsel Review:** Review the boundary where visitors transition from browsing general terms to initiating a formal application under § 1002.2(f).

*(Note: Prepared for internal product counsel evaluation; does not constitute formal legal advice to an end user.)*