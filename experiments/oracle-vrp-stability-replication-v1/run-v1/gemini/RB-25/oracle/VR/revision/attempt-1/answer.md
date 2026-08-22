**Decision:**
The creditor did **not** comply with Regulation B (12 C.F.R. § 1002.9). Silently closing an incomplete application as "withdrawn" at Day 35 violates federal notification rules. An applicant must expressly withdraw an application to relieve the creditor of notification duties (Comment 9-2). While an oral request on Day 5 is permitted, if the applicant fails to respond, the creditor must still provide a compliant written notice within 30 days of receiving the application (12 C.F.R. § 1002.9(c)(3); Comment 9(c)(3)-1). Because the creditor received more than 150 applications in the preceding calendar year, the small-volume oral notification exception (§ 1002.9(d)) does not apply.

### Permitted Notice Paths (12 C.F.R. § 1002.9(c)(1))
Within 30 days of receiving an application that is incomplete regarding matters the applicant can provide, the creditor must select one of two written paths:
1. **Notice of Adverse Action (§ 1002.9(c)(1)(i), § 1002.9(a)(1)(ii)):** Deny the application citing incompleteness as the reason (or provide notice of the right to receive reasons), satisfying § 1002.9(a)(2) content requirements (Comment 9(a)(1)-3).
2. **Written Notice of Incompleteness (NOI) (§ 1002.9(c)(1)(ii), § 1002.9(c)(2)):** Inform the applicant of the missing items and specify a response deadline. If the applicant fails to respond within the designated time, the creditor has no further obligation under § 1002.9.

### Required Written NOI Contents (12 C.F.R. § 1002.9(c)(2))
If the creditor utilizes the written NOI path, the notice must contain:
1. **Specific Information Needed:** Clearly state the missing information/documents (e.g., tax return).
2. **Reasonable Time Period:** Designate a reasonable period of time for the applicant to provide the information.
3. **Closure Warning:** Inform the applicant that failure to provide the requested information within the designated time will result in no further consideration being given to the application.

### Product Corrections & Next Steps

**Legal Duties (Mandatory):**
- **Disable Silent Withdrawals:** Immediately terminate backend logic that silently closes incomplete applications as "withdrawn" at Day 35 without compliant notice.
- **Automate 30-Day Triggers:** Configure the loan origination system to automatically issue either a written NOI or adverse action notice within 30 days of receiving an incomplete application.
- **Portfolio Remediation:** Under legal counsel review, audit past silently closed files to assess regulatory exposure and determine necessary corrective notices.

**Prudent Controls (Recommended):**
- **Task & Tickler Logging:** Track employee oral requests in the CRM with automated reminders to dispatch written NOIs well before the 30-day statutory backstop.
- **Applicant Portal UI:** Display missing document checklists and explicit expiration countdowns to encourage timely submissions.