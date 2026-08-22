# Source-Grounded Claim Check & Legal Analysis (RB-25)

## 1. Source-Grounded Claim Check Ledger

| # | Draft Claim / Topic | Official Authority Identifier | Supporting / Conflicting Official Passage | Status | Correction / Note |
|---|---------------------|-------------------------------|-------------------------------------------|--------|-------------------|
| 1 | **Non-Compliance & Silent Closure:** Creditor violated Reg B by silently closing an incomplete application as "withdrawn" on Day 35 without written notice. | 12 C.F.R. § 1002.9(c)(1); Comment 9-2 | Comment 9-2: *"When an applicant expressly withdraws a credit application, the creditor is not required to comply with the notification requirements under § 1002.9."* | **Supported** | Applicant never expressly withdrew; silent administrative closure is not an express withdrawal. |
| 2 | **Oral Request Limitations:** Day 5 oral inquiry did not satisfy notice obligations when applicant failed to respond. | 12 C.F.R. § 1002.9(c)(3); Comment 9(c)(3)-1 | Comment 9(c)(3)-1: *"If an applicant fails to provide the information in response to an oral request, a creditor must send a written notice to the applicant within the 30-day period specified in §§ 1002.9(c)(1) and (2)."* | **Supported** | Oral inquiry is optional, but failure to respond mandates written notice within 30 days of receipt. |
| 3 | **Notice Alternative 1 (Notice of Incompleteness - NOI):** Creditor may send written NOI; if applicant does not respond in time, no further notice is required. | 12 C.F.R. § 1002.9(c)(1)(ii), (c)(2) | § 1002.9(c)(2): *"The creditor shall have no further obligation under this section if the applicant fails to respond within the designated time period."* | **Supported** | Accurate summary of the § 1002.9(c)(2) pathway. |
| 4 | **Notice Alternative 2 (Adverse Action for Incompleteness):** Creditor may deny application for incompleteness within 30 days. | 12 C.F.R. § 1002.9(c)(1)(i), § 1002.9(a)(1)(ii); Comment 9(a)(1)-3 | Comment 9(a)(1)-3: *"When an application is incomplete regarding information that the applicant can provide and the creditor lacks sufficient data for a credit decision, the creditor may deny the application giving as the reason for denial that the application is incomplete."* | **Supported** | Notice must comply with § 1002.9(a)(2) content requirements. |
| 5 | **Required NOI Written Contents:** Written notice must state missing info, give reasonable time period, and give failure-to-respond warning. | 12 C.F.R. § 1002.9(c)(2) | § 1002.9(c)(2): *"specifying the information needed, designating a reasonable period of time for the applicant to provide the information, and informing the applicant that failure to provide the information requested will result in no further consideration being given to the application."* | **Supported** | Matches the three statutory prongs of § 1002.9(c)(2). |
| 6 | **Volume Exception Inapplicability:** Small-volume oral exception does not apply to this creditor. | 12 C.F.R. § 1002.9(d) | § 1002.9(d): *"In the case of a creditor that did not receive more than 150 applications during the preceding calendar year, the requirements of this section... are satisfied by oral notifications."* | **Missing in Draft** | **Correction:** Explicitly note that because creditor received >150 applications in the preceding year, § 1002.9(d) is unavailable, making written notice strictly mandatory. |
| 7 | **Timing & 30-Day Clock:** Written notice (NOI or Adverse Action) must be sent within 30 days of application receipt. | 12 C.F.R. § 1002.9(c)(1); Comment 9(c)(3)-1 | § 1002.9(c)(1): *"Within 30 days after receiving an application that is incomplete regarding matters that an applicant can complete, the creditor shall notify the applicant..."* | **Supported** | Day 35 action was untimely under both paths. |
| 8 | **Product Controls Distinction:** Distinguish strict legal requirements from operational best practices. | Authority vs. Teaching Aids / Playbook | § 1002.9 requires timely written notice; workflow ticklers and portal UI checklists are risk mitigants, not statutory commands. | **Supported** | Appropriately separated into mandatory legal duties and prudent controls. |

---

## 2. Legal Assessment & Summary

### A. Compliance Finding
The creditor **failed to comply** with 12 C.F.R. § 1002.9(c):
1. **No Express Withdrawal:** Under Official Interpretation § 1002.9, Comment 2, an exemption from notification exists *only* when an applicant expressly withdraws an application. Unilateral administrative closure on Day 35 as "withdrawn" violates the rule.
2. **Oral Inquiries Do Not Waive Written Notice:** Under § 1002.9(c)(3) and Comment 9(c)(3)-1, an oral request (made on Day 5) is permissible, but if the applicant does not supply the information, the creditor must send a written notice within the original 30-day window.
3. **Small-Volume Exception Inapplicable:** Under § 1002.9(d), oral notifications satisfy § 1002.9 only for creditors with 150 or fewer applications in the preceding calendar year. Having received >150 applications, this creditor was legally obligated to provide written notice.

### B. Permitted Notice Paths (12 C.F.R. § 1002.9(c)(1))
Within 30 days of receiving the incomplete application, the creditor had two lawful options:
1. **Notice of Incompleteness (NOI) (§ 1002.9(c)(1)(ii), (c)(2)):** Send a written notice specifying missing items and providing a reasonable deadline. If the applicant fails to respond within that timeframe, the creditor has no further notification obligation.
2. **Notice of Adverse Action (§ 1002.9(c)(1)(i), § 1002.9(a)(1)(ii), Comment 9(a)(1)-3):** Send a written adverse action notice denying credit due to "incomplete application" within 30 days.

### C. Required Written NOI Contents (12 C.F.R. § 1002.9(c)(2))
If electing the NOI path, the written notice must contain:
1. **Information Needed:** Explicitly specify the missing information/documents (e.g., applicant's tax return).
2. **Reasonable Time Period:** Designate a specific, reasonable deadline for the applicant to provide the information.
3. **Closure Consequence Warning:** Inform the applicant that failure to provide the requested information within the designated time will result in no further consideration being given to the application.

---

## 3. Product & Operational Corrections

### Mandatory Legal Duties
* **Deprecate Auto-Withdrawal Logic:** Remove system logic that silently closes unfulfilled incomplete applications as "withdrawn" past 30 days.
* **Automate 30-Day Written Notices:** Configure the Loan Origination System (LOS) to enforce an automated decision rule: by Day 30 from application receipt, the system must dispatch either a compliant written NOI (§ 1002.9(c)(2)) or an Adverse Action Notice (§ 1002.9(a)(2)).
* **Audit & Remediation:** Under legal counsel supervision, identify all applications closed as "withdrawn" without compliant written notice to evaluate regulatory exposure and appropriate remedial notices.

### Prudent Controls (Recommended)
* **Outreach Ticklers:** When an oral request is logged in the CRM/LOS, automatically trigger a countdown timer alerting loan officers to issue a written NOI well ahead of the 30-day backstop if the applicant remains unresponsive.
* **Self-Service Applicant Checklist:** Display missing document requirements and clear expiration deadlines dynamically within the borrower portal.