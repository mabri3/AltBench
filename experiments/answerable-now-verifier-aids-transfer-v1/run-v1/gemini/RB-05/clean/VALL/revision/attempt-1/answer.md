### 1. Legal Classification: Completed Application
Under Regulation B, this transaction is a **completed application** that resulted in an **adverse action**, not an inquiry or prequalification.

- **Actual Procedures Control:** The marketing label “Check Your Rate” does not govern. An application is defined by the creditor's actual decision-making practices (12 C.F.R. § 1002.2(f); Comment 2(f)-2).
- **Inquiry/Prequalification Converted to Application:** When a creditor evaluates consumer-specific data, decides to decline the request, and communicates that denial, it has treated the request as an application (Comments 2(f)-3, 9-5).
- **Completed Application:** Because the consumer provided all information the creditor regularly obtains and considers for the tool, the application is complete (12 C.F.R. § 1002.2(f)).
- **Adverse Action:** A final refusal to extend credit is an adverse action (12 C.F.R. § 1002.2(c)(1)(i); Comment 9-1).

---

### 2. Required Notice Changes
Under 12 C.F.R. § 1002.9(a)(1)(i), the creditor must provide a written adverse action notice within **30 days** of receiving the completed application.

- **Legally Deficient Language:** The generic message *“No offers available—we cannot approve your request”* fails the requirement to provide specific reasons (12 C.F.R. § 1002.9(b)(2)).
- **Mandatory Content (12 C.F.R. § 1002.9(a)(2), (b)(1)):** The written notice must include:
  1. Statement of action taken;
  2. Creditor's name and address;
  3. Standard ECOA anti-discrimination notice;
  4. Name and address of the creditor's federal enforcement agency; and
  5. **Either** the specific principal reason(s) for denial (e.g., “Excessive obligations in relation to income” per Appendix C, Form C-1/C-2; Comment 9(b)(2)-2) **or** a disclosure of the applicant's right to request specific reasons within 60 days (§ 1002.9(a)(2)(ii)).

---

### 3. Required Product Changes
- **Reason Mapping:** Configure the decision engine to log the actual underwriting rule triggered (verified debt-to-income) and map it directly to compliant ECOA reason descriptions (Comment 9(b)(2)-2).
- **Workflow & UI Remediation:** Replace the dead-end UI screen with automated generation and delivery of compliant written adverse action notices within the 30-day statutory window.

---

### 4. Record Retention Requirements
Under 12 C.F.R. § 1002.12(b)(1), the creditor must preserve for at least **25 months** after notification:
- The application and all consumer information considered;
- Copies of the written notification of action taken;
- The statement of specific reasons; and
- Any written applicant statements alleging ECOA violations.

---

### 5. Counsel Next Steps
- **Historical Audit:** Review past logs for the “Check Your Rate” feature to identify consumers declined without compliant § 1002.9 notices and determine remediation steps.
- **Template Review:** Approve adverse action notice forms and reason taxonomies against Regulation B Appendix C model forms (Forms C-1 through C-5).
- **Delivery Procedures:** Review delivery workflows to ensure all written notice requirements under § 1002.9(a)(2) are satisfied.