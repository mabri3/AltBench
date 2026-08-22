### 1. Classification: Completed Application (Adverse Action)
Under Regulation B, this transaction is a **completed application** that resulted in **adverse action**, not an inquiry or prequalification.

- **Actual Procedures Govern:** Under 12 C.F.R. § 1002.2(f) and Comment 2(f)-2, application status is determined by the creditor's actual decision-making practices rather than front-end labels like “Check Your Rate.” Because the consumer submitted all information regularly obtained and considered for that tool, the application is “completed” under § 1002.2(f).
- **Communicated Denial:** Under Comments 2(f)-3 and 9-5, whenever a creditor evaluates consumer-specific data, decides to decline credit across its products, and communicates that negative decision (“cannot approve your request”), the creditor has treated the interaction as an application and must comply with § 1002.9.

---

### 2. Required Notice Changes
The creditor must provide a compliant written adverse action notice within **30 days** of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)):
- **Statement of Action & Specific Principal Reasons (§ 1002.9(a)(2)(i), (b)(2)):** The dead-end message “No offers available” is insufficient. The notice must disclose the principal reasons actually considered (e.g., excessive debt relative to income / debt-to-income ratio) under Comment 9(b)(2)-2, or provide the statutory disclosure of the right to request reasons within 60 days (§ 1002.9(a)(2)(ii)).
- **Mandatory Disclosures (§ 1002.9(a)(2), (b)(1)):** The notice must include the creditor’s name and address, the statutory ECOA non-discrimination statement (§ 1002.9(b)(1)), and the name and address of the creditor's federal regulatory oversight agency.
- **Form:** Must be provided in writing (§ 1002.9(a)(2)) (or compliant electronic delivery).

---

### 3. Required Product & Workflow Changes
- **Underwriting & Reason-Code Mapping:** Implement automated logic in the decision engine that maps the disqualifying rule (verified recurring debt too high relative to verified income) directly to an approved, specific ECOA adverse action reason.
- **UI Remediation & Delivery:** Replace the generic screen with a workflow that generates and delivers the compliant written notice (or downloadable/emailed notice) upon denial.
- **Record Retention:** Ensure system logging captures the intake request, evaluated income/debt figures, decision criteria, and generated notices to satisfy record retention obligations referenced in § 1002.12 and Comment 9-2.

---

### 4. Counsel Review Actions
- **Lookback & Remediation:** Audit past "Check Your Rate" decline logs to identify consumers who were denied without receiving compliant adverse action notices.
- **Notice & Taxonomy Sign-Off:** Review and approve the adverse action notice templates, federal agency information, and decision-engine reason code mappings.