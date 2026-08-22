### Legal Assessment

**No.** The creditor cannot close the file on August 15 under a 14-day abandonment rule, nor may it delete the record.

1. **Unilateral Closure Barred:** Because the creditor’s actual practice is to evaluate requests after the identity-and-income step, the August 1 submission is an application under Regulation B (12 CFR § 1002.2(f); Comment 2(f)-2). Because the applicant did not expressly withdraw (Comment 9-2), the creditor cannot treat the file as abandoned on Day 14 without notice. Under 12 CFR § 1002.9(c)(1), the creditor has 30 days from receipt—until **August 31, 2026**—to send either a notice of action taken or a notice of incompleteness.
2. **Record Deletion Barred:** Purging the record violates 12 CFR § 1002.12(b)(1), which requires retaining all consumer application records, applicant-provided information, and copies of notices for at least **25 months** after notifying the applicant of action taken or incompleteness.

---

### Required Next Steps

#### 1. Required Notice (Must Send by August 31, 2026)
The creditor must execute one of two statutory options under 12 CFR § 1002.9(c)(1):
- **Option A: Written Notice of Incompleteness (NOI) (§ 1002.9(c)(2); Form C-6)**
  Send a written notice that:
  - Specifies the missing information needed (linking the bank account);
  - Designates a reasonable period of time for the applicant to complete the link; and
  - Informs the applicant that failure to provide the information within that period will result in no further consideration being given to the application.
  *If the applicant does not respond within the designated time, the creditor has no further notice obligations and may close the file.*
- **Option B: Denial for Incompleteness (§ 1002.9(a)(1)(ii), (a)(2), (b)(1)–(2); Comment 9(a)(1)-3)**
  Deny the application for incompleteness and deliver a written adverse action notice containing the ECOA notice, creditor information, the appropriate federal enforcement agency disclosure, and either the specific principal reason ("credit application incomplete") or disclosure of the right to request reasons.

#### 2. Product & Workflow Actions
- **Halt Premature Deletions:** Immediately disable any backend cron jobs or logic that purge or abandon incomplete application records at 14 days.
- **Automate NOI Triggers:** Implement an automated workflow to trigger compliant written NOIs before Day 30 whenever an applicant stalls at the bank-link step.
- **Align UI with Intake Practices:** Re-align the front-end "Submit application" button with underwriting ingestion points so stated procedures match actual practices (Comment 2(f)-2).

#### 3. Record Retention
- Retain all submitted application data (identity, income, loan amount), system audit logs, and sent notices in an accessible format for at least 25 months (12 CFR § 1002.12(b)(1)).

#### 4. Counsel Review
- Review and approve standard NOI template language and designated response timeframes.
- Perform a lookback review across pipeline data to identify and remediate past applications improperly closed or deleted without compliant notice.

*(Prepared for internal in-house product counsel analysis; not formal legal advice to an end user.)*