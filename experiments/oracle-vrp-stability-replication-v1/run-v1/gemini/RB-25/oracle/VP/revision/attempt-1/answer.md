**Decision:**
The creditor did **not** comply with Regulation B (12 C.F.R. § 1002.9). Silently closing the application as "withdrawn" on Day 35 violates federal notification requirements.

- **Untimely Notification (§ 1002.9(c)(1), Comment 9(c)(3)-1):** An oral inquiry on Day 5 does not satisfy or toll the creditor's duty to provide written notification within 30 days of receiving an application that is incomplete regarding matters the applicant can provide.
- **No Express Withdrawal (Comment 9-2):** An applicant's non-response is not an express withdrawal. A creditor cannot unilaterally deem an uncompleted file "withdrawn" to avoid notification duties.
- **Small-Volume Exception Inapplicable (§ 1002.9(d)):** Because the creditor received more than 150 applications in the preceding calendar year, it cannot satisfy notification requirements orally.

---

### Permitted Notice Paths (12 C.F.R. § 1002.9(c)(1))
Within 30 days of receiving an incomplete application, the creditor must provide one of two formal written notices:
1. **Written Notice of Incompleteness (NOI) (§ 1002.9(c)(1)(ii), § 1002.9(c)(2)):** Send a written notice requesting the missing item and setting a response deadline. If the applicant fails to provide the information within that timeframe, the creditor has no further obligation under § 1002.9.
2. **Written Notice of Adverse Action (§ 1002.9(c)(1)(i), § 1002.9(a)(1)(ii), Comment 9(a)(1)-3):** Deny the application within 30 days, specifying incompleteness as the reason for denial.

---

### Required Written NOI Contents (12 C.F.R. § 1002.9(c)(2))
When utilizing the Notice of Incompleteness path, the written notice must contain:
1. **Specification of Information Needed:** Specific identification of the required missing information (e.g., tax return);
2. **Reasonable Time Period:** A designated, reasonable period of time for the applicant to provide the information; and
3. **Warning of File Closure:** An explicit statement that failure to provide the requested information within the designated time will result in no further consideration being given to the application.

---

### Concrete Next Steps & Product Corrections

#### Legal Duties (Mandatory)
- **Disable Silent Auto-Withdrawals:** Immediately disable backend logic that auto-closes incomplete files as "withdrawn" on Day 35.
- **Automate 30-Day Notice Triggers:** Program the loan origination system to automatically generate and dispatch either a compliant written NOI (§ 1002.9(c)(2)) or adverse action notice (§ 1002.9(a)(1)(ii)) within 30 days of application receipt.
- **Lawyer Remediation Review:** In-house counsel should review previously affected consumer files closed under the silent Day 35 logic to quantify exposure and assess corrective notice obligations.

#### Prudent Controls (Recommended)
- **Outreach Ticklers:** Implement automated CRM reminders when oral requests occur to ensure written NOIs are dispatched well before Day 30 if unfulfilled.
- **Applicant Portal Tracking:** Display dynamic missing-document checklists, submission deadlines, and status updates directly within the user portal.