# Regulation B (§ 1002.9) Incomplete Application Review & Claim-Check Ledger

## 1. Executive Summary & Legal Determination

* **Compliance Status:** **Non-Compliant.** The creditor violated 12 CFR § 1002.9(c) by silently closing the application as “withdrawn” on day 35.
* **Volume Threshold (§ 1002.9(d)):** Because the creditor received more than 150 applications in the preceding calendar year, it does not qualify for the small-volume oral notification exception; written notification was legally required.
* **Oral Outreach (§ 1002.9(c)(3), Comment 9(c)(3)-1):** An oral inquiry for missing information is optional and permitted, but when an applicant does not respond, the creditor is still required to send a written notice within **30 days** of receiving the application.
* **Express Withdrawal Rule (Comment 9-2):** An unfulfilled oral request or applicant silence cannot be treated as an express withdrawal. An application may only be closed without notice if the applicant expressly withdraws it or if a compliant written Notice of Incompleteness was previously issued and expired without response.

---

## 2. Permitted Notice Paths & Required Contents

Under 12 CFR § 1002.9(c)(1), within **30 days** after receiving an incomplete application regarding matters the applicant can complete, the creditor must pursue one of two formal written paths:

### Path 1: Written Notice of Incompleteness (§ 1002.9(c)(2))
The creditor sends a written notice containing exactly three statutory elements:
1. **Specific Information Needed:** Specifying the missing information required to make a credit decision (e.g., the applicant's tax return).
2. **Reasonable Time Period:** Designating a reasonable period of time for the applicant to provide the specified information.
3. **No-Further-Consideration Warning:** Informing the applicant that failure to provide the requested information within the designated time period will result in no further consideration being given to the application.

*Legal Consequence:* If the applicant fails to respond within the designated time, the creditor has **no further obligation** under § 1002.9. If the applicant supplies the information within the deadline, the creditor must evaluate the complete application and notify the applicant within 30 days under § 1002.9(a).

### Path 2: Notice of Adverse Action (§ 1002.9(c)(1)(i), § 1002.9(a)(1)(ii), Comment 9(a)(1)-3)
The creditor denies the application for incompleteness within 30 days of receiving the incomplete application.
* **Required Contents (§ 1002.9(a)(2)):** Written notice containing a statement of action taken (denial for incompleteness), creditor name/address, ECOA notice (§ 701(a)), federal enforcement agency name/address, and either specific reasons or disclosure of the right to request reasons within 60 days.

---

## 3. Source-Grounded Claim Check Ledger (Verification of Shared Draft)

| Claim / Topic | Official Authority Identifier & Passage | Status | Required Correction |
| :--- | :--- | :--- | :--- |
| **1. Compliance Determination**<br>Creditor failed to comply with § 1002.9(c) by closing as "withdrawn" on day 35. | **12 CFR § 1002.9(c)(1), Comment 9(c)(3)-1**<br>*"Within 30 days after receiving an application that is incomplete... creditor shall notify..."* / *"If an applicant fails to provide the information in response to an oral request, a creditor must send a written notice... within the 30-day period..."* | **Supported** | None. Statement is accurate. |
| **2. Volume Exception Threshold**<br>Oral notification exception (§ 1002.9(d)) does not apply to creditors with >150 applications in prior year. | **12 CFR § 1002.9(d)**<br>*"In the case of a creditor that did not receive more than 150 applications during the preceding calendar year, the requirements of this section... are satisfied by oral notifications."* | **Supported** | None. Fact pattern (>150 applications) precludes oral notification exemption. |
| **3. Oral Outreach & Deadlines**<br>Oral inquiry allowed, but if unanswered, written notice is required within 30 days of receipt. | **12 CFR § 1002.9(c)(3), Comment 9(c)(3)-1**<br>*"If an applicant fails to provide the information in response to an oral request, a creditor must send a written notice to the applicant within the 30-day period specified in §§ 1002.9(c)(1) and (2)."* | **Supported** | None. Accurately reflects timing rule. |
| **4. Express Withdrawal**<br>Applicant silence cannot be converted into an express withdrawal. | **12 CFR § 1002.9 Official Interpretation 9-2**<br>*"When an applicant expressly withdraws a credit application, the creditor is not required to comply with the notification requirements under § 1002.9."* | **Supported** | None. Express action is required; passive silence does not relieve notification duty. |
| **5. Notice of Incompleteness Contents**<br>Must specify missing info, designate reasonable time, and include no-further-consideration warning. | **12 CFR § 1002.9(c)(2)**<br>*"...send a written notice to the applicant specifying the information needed, designating a reasonable period of time... and informing the applicant that failure to provide the information... will result in no further consideration..."* | **Supported** | None. Matches statutory three-part requirement. |
| **6. ECOA Disclosure in Incompleteness Notice**<br>Draft claimed Notice of Incompleteness must include standard ECOA disclosures under § 1002.9(b). | **12 CFR § 1002.9(c)(2) vs. § 1002.9(a)(2)**<br>§ 1002.9(c)(2) sets forth the exclusive requirements for a Notice of Incompleteness. General ECOA / agency disclosures under § 1002.9(a)(2) apply to adverse action notices. | **Contradicted / Unsupported** | **Correct:** Clarify that § 1002.9(c)(2) does not mandate the § 1002.9(a)(2) adverse action disclosures. The Notice of Incompleteness requires only the 3 specific elements in § 1002.9(c)(2). |
| **7. Consequence of Non-Response**<br>Creditor has no further obligation under § 1002.9 if applicant fails to respond within designated time. | **12 CFR § 1002.9(c)(2)**<br>*"The creditor shall have no further obligation under this section if the applicant fails to respond within the designated time period."* | **Supported** | None. Accurate citation of safe closure mechanism. |

---

## 4. Legal Duties vs. Prudent Controls

* **Mandatory Legal Duties:**
  * Deliver written notification (Notice of Incompleteness under § 1002.9(c)(2) or Adverse Action under § 1002.9(a)(1)(ii)) within 30 days of application receipt.
  * Include the three mandatory § 1002.9(c)(2) elements if utilizing the incompleteness notice path.
  * Maintain file retention under § 1002.12(b)(3).
* **Prudent Recommendations (Controls):**
  * Automated pipeline alert at Day 10–15 if required verification documents are missing.
  * System-enforced validation preventing file closure under "Withdrawn" status unless an express withdrawal flag or expired written § 1002.9(c)(2) notice is logged.
  * Configurable standard response windows (e.g., 14 or 21 days) for written notices of incompleteness.

---

## 5. Immediate Product Corrections & Next Steps

1. **System Logic Fix (Immediate):** Disable the automated rule that silently reclassifies unfulfilled oral inquiries to "withdrawn" at Day 35. 
2. **Workflow Configuration:** Program the loan origination system to trigger and generate a written § 1002.9(c)(2) Notice of Incompleteness by default on Day 10–14 if documentation remains uncollected after initial outreach.
3. **Remediation for Affected File:** Re-open the improperly closed application immediately and issue a compliant written Notice of Incompleteness specifying the tax return requirement with a new reasonable response period (or issue a formal adverse action notice for incompleteness).
4. **Legal / Template Review:** Counsel should review and sign off on the standardized § 1002.9(c)(2) Notice of Incompleteness template to ensure strict alignment with the three statutory elements.