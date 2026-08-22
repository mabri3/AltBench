### 1. Legal Classification: Completed Application (Adverse Action)
Under Regulation B, this transaction is a **completed application** that resulted in an **adverse action**, not an inquiry or prequalification.

- **Actual Procedures Govern:** An application is determined by the creditor's actual decision-making practices rather than front-end marketing labels (§ 1002.2(f); Supp. I, Comment 2(f)-2). Because the consumer submitted all information the creditor regularly obtains and considers for the tool, the application is complete (§ 1002.2(f)).
- **Evaluation and Communication of Denial:** Under Comments 2(f)-3 and 9-5, when a creditor evaluates consumer-specific data, decides to decline credit, and communicates that refusal to the consumer ("No offers available—we cannot approve your request"), the creditor has treated the request as an application. Refusing to extend credit is an adverse action (§ 1002.2(c)(1)(i)).

### 2. Required Notice Changes
The creditor must provide a written notice of adverse action within **30 days** of receiving the completed application (§ 1002.9(a)(1)(i), (a)(2)). The notice must include:
- **Statement of Action Taken:** Clear statement that credit was denied.
- **Creditor & Agency Identifiers:** The creditor's name and address, along with the name and address of the applicable federal regulatory enforcement agency (§ 1002.9(a)(2)).
- **ECOA Statement:** The required Equal Credit Opportunity Act nondiscrimination notice (§ 1002.9(b)(1)).
- **Statement of Specific Reasons:** Either directly provide the principal reasons for the denial (§ 1002.9(a)(2)(i)) or provide a disclosure of the applicant's right to request them within 60 days (§ 1002.9(a)(2)(ii)). The stated reasons must accurately describe the factor actually considered—here, excessive debt relative to income (e.g., "Excessive obligations in relation to income" per Appendix C, Forms C-1/C-2). Generic statements like "No offers available" are legally insufficient (§ 1002.9(b)(2)).

### 3. Required Product Changes
- **Workflow & UI Remediation:** Replace the dead-end "No offers available" message with an automated delivery mechanism for compliant written adverse action notices upon denial.
- **Underwriting Reason Mapping:** Ensure the decision engine logs the specific ratio threshold failure (recurring debt relative to income) and maps it to a compliant ECOA reason disclosure.

### 4. Required Record Retention
Under § 1002.12(b)(1), retain for at least **25 months** from the date the applicant is notified of action taken:
- The application and all recorded information used in the evaluation;
- A copy of the notification of action taken and the statement of specific reasons.

### 5. Counsel Action Items
- **Remediation Audit:** Review historical logs of "Check Your Rate" declines to identify applicants who were turned down without compliant adverse action notices.
- **Template & Taxonomy Approval:** Review and sign off on adverse action notice templates and reason-code taxonomies against § 1002.9 and Appendix C model forms.