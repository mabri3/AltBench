### 1. Legal Classification: Completed Application Resulting in Adverse Action
Under Regulation B, this transaction is a **completed application** that resulted in **adverse action**, not an inquiry or prequalification.

- **Application & Actual Procedures:** An application is a request for credit made under the creditor's procedures, which include actual operational practices rather than front-end interface labels (12 C.F.R. § 1002.2(f); Comment 2(f)-2).
- **Inquiry Treated as Application:** Even if styled as a rate check or prequalification, when a creditor evaluates consumer-specific information, decides not to approve the request, and communicates that decline, it has treated the request as an application subject to § 1002.9 notification rules (Comments 2(f)-3, 9-5).
- **Completed Status:** Because the creditor received all information it regularly obtains and considers for the tool, the application is complete (§ 1002.2(f)). Communicating “No offers available—we cannot approve your request” is an adverse action (Comment 9-1).

---

### 2. Required Notice Changes
Under 12 C.F.R. § 1002.9(a)(1)(i) and Comment 9(a)(1)-1, the creditor must provide written notification within **30 days** of receiving the completed application.

The written notice must contain (§ 1002.9(a)(2), § 1002.9(b)(1)):
1. **Statement of Action Taken:** A statement of the credit decision (Comment 9-1).
2. **Creditor & Agency Information:** The creditor’s name and address, plus the name and address of its federal administrative oversight agency.
3. **ECOA Nondiscrimination Statement:** The standard disclosure prescribed in § 1002.9(b)(1).
4. **Reasons or Right to Request:** Either:
   - **Specific Principal Reasons:** Accurately describing the factors actually considered (§ 1002.9(a)(2)(i), § 1002.9(b)(2); Comment 9(b)(2)-2)—here, debt payments too high relative to income. Stating “No offers available” or citing internal policy is legally insufficient (§ 1002.9(b)(2)); or
   - **Right-to-Request Notice:** Disclosing the applicant's right to receive specific reasons within 30 days if requested within 60 days, including contact details and oral confirmation rights (§ 1002.9(a)(2)(ii)).

---

### 3. Required Product & Operational Changes
- **Reason Mapping:** Configure the decision engine to map the actual underwriting decline factor (debt-to-income threshold failure) to compliant, specific adverse action reason wording (§ 1002.9(b)(2); Comment 9(b)(2)-2).
- **Workflow Remediation:** Replace the generic dead-end UI message with a workflow that generates and delivers the compliant written notice (§ 1002.9(a)(2)).
- **Intake Controls:** Ensure intake captures sufficient contact information to effectuate delivery of written notice.

---

### 4. Counsel Review & Scope Notes
- **Lookback Audit:** Review historical tool logs to identify applicants rejected without § 1002.9 adverse action notices for appropriate remediation.
- **Template Approval:** Review and approve notice copy, regulatory agency contacts, and reason-code taxonomies.
- **Unsupplied Authority:** Specific electronic delivery (E-SIGN) rules and comprehensive record retention schedules under 12 C.F.R. § 1002.12 (referenced in passing in Comment 9-2) fall outside the supplied excerpts and require review under full external rules.