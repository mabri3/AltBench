### 1. Legal Classification: Completed Application
Under 12 C.F.R. § 1002.2(f), this submission is a **completed application** resulting in **adverse action**, not an inquiry or non-application prequalification.

Under the creditor’s actual procedures (Comment 2(f)-2), the consumer submitted all information regularly obtained and considered for the tool, making the application complete (§ 1002.2(f)). Although marketed as “Check Your Rate,” when a creditor evaluates consumer-specific information, decides to decline credit, and communicates that refusal to the consumer, the creditor has treated the request as an application and taken adverse action subject to § 1002.9 (Comments 2(f)-3, 9-5).

### 2. Required Notice Changes
Under 12 C.F.R. § 1002.9(a)(1)(i), the creditor must provide written notification of adverse action within **30 days** after receiving the completed application.

The notification must contain (§ 1002.9(a)(2), § 1002.9(b)(1)–(2)):
- **Statement of Action Taken:** Clear statement that credit was not approved (Comment 9-1).
- **Creditor & Agency Details:** The creditor’s name and address, plus the name and address of the applicable federal regulatory agency administering ECOA compliance.
- **ECOA Notice:** The anti-discrimination disclosure required under § 1002.9(b)(1) referencing Section 701(a) of the Act.
- **Statement of Specific Reasons (or Right to Request):** Either:
  1. A statement of specific principal reasons actually considered (e.g., recurring debt payments too high relative to income / debt-to-income ratio; generic statements like “No offers available” are insufficient under § 1002.9(b)(2)); or
  2. A disclosure of the applicant’s right to request a statement of reasons within 60 days of notification, with reasons provided within 30 days of request (§ 1002.9(a)(2)(ii)).

### 3. Required Product & Workflow Changes
- **UI / Workflow Remediation:** Replace the dead-end rejection message (“No offers available—we cannot approve your request”) with compliant written notice delivery (§ 1002.9(a)(2), Comment 9-3).
- **Underwriting Reason Mapping:** Configure the decision engine to log the actual factor evaluated (verified debt-to-income) and map it to specific principal reason statements for notice generation (Comment 9(b)(2)-2).

### 4. Record Retention
- Retain all intake data, consumer information, evaluation logs, and notice records pursuant to § 1002.12 (Comment 9-2).

### 5. Counsel Action Items
- **Notice & Mapping Approval:** Review and sign off on adverse action notice text, agency contact details, and reason-code mappings.
- **Historical Remediation:** Audit historical “Check Your Rate” logs to identify consumers declined without receiving compliant adverse action notices.