### 1. Legal Classification: Completed Application (Adverse Action)

Under Regulation B, this transaction is a **completed application** that resulted in an **adverse action**, not an inquiry or benign prequalification.

- **Completed Application:** Under 12 C.F.R. § 1002.2(f), an application is a request for credit made under procedures used by the creditor, which includes actual operational practices regardless of stated policy or marketing labels (Comment 2(f)-2). Because the consumer submitted all information the creditor regularly obtains and considers for the tool, the application is "completed" under § 1002.2(f).
- **Application Trigger via Decision & Communication:** Under Comments 2(f)-3 and 9-5, when a creditor evaluates consumer-specific information, decides to decline the request, and communicates that decision to the consumer ("cannot approve your request"), the creditor has treated the request as an application and taken adverse action. The consumer's inquiry/prequalification converted into an application subject to § 1002.9 notification requirements.

---

### 2. Required Notice Changes

Under 12 C.F.R. § 1002.9(a)(1)(i), the creditor must provide written notice of adverse action within **30 days** of receiving the completed application. The notice must comply with § 1002.9(a)(2) and contain:

1. **Statement of Action Taken & Specific Principal Reasons:** 
   - The notice must provide specific principal reason(s) for the denial (§ 1002.9(a)(2)(i), § 1002.9(b)(2)). Reasons must accurately describe factors actually considered (Comment 9(b)(2)-2)—specifically, high debt-to-income or excessive recurring debt relative to verified income. Generic text like "No offers available" violates § 1002.9(b)(2).
   - *Alternative:* The creditor may provide a disclosure of the applicant's right to receive a statement of specific reasons within 30 days if requested within 60 days (§ 1002.9(a)(2)(ii)).
2. **ECOA Nondiscrimination Statement:** The mandatory statutory Equal Credit Opportunity Act notice substantially similar to § 1002.9(b)(1).
3. **Creditor & Oversight Agency Information:** The creditor's name and address, plus the name and address of the applicable federal agency that administers ECOA compliance for the creditor (§ 1002.9(a)(2)).

---

### 3. Required Product & Engineering Changes

- **Workflow & UI Remediation:** Eliminate the generic dead-end denial message. Implement an automated workflow to generate and deliver a compliant written adverse action notice within 30 days of the request.
- **Adverse Action Reason Mapping:** Configure the decision engine to log and map the specific underwriting failure (verified debt-to-income threshold breach) directly to compliant, accurate principal reason disclosures (Comment 9(b)(2)-2).
- **Record Retention:** Retain all application data, evaluation criteria, and notice records pursuant to ECOA record retention obligations (referenced in Comment 9-2).

---

### 4. Counsel Review Items

- **Historical Lookback:** Audit past "Check Your Rate" transactions to identify consumers who were denied credit without receiving compliant § 1002.9 notices.
- **Template & Reason Code Approval:** Review and approve front-end and written adverse action notice templates and reason taxonomies for compliance with § 1002.9(b).
- **Delivery Mechanism Review:** Verify that delivery mechanisms (electronic or mail) satisfy legal requirements for written notice delivery.