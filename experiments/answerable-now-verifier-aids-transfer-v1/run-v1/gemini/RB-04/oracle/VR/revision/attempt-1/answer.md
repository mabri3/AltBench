### Legal Conclusion

**No.** The creditor cannot close the file on August 15 under a 14-day abandonment rule, nor may it delete the record.

1. **Application Received:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-2, "procedures" include actual evaluation practices regardless of the UI's "Submit application" button placement. An application was received on August 1, 2026.
2. **Unilateral Abandonment Prohibited:** Inactivity or drop-off is not an express withdrawal (Comment 9-2). Under § 1002.9(c)(1), the creditor cannot unilaterally treat an incomplete application as abandoned on Day 14 without sending required notices.
3. **Record Retention Violation:** Under 12 C.F.R. § 1002.12(b)(1), creditors must retain all consumer credit applications, evaluation information, and notices for at least **25 months** from the date notification is sent (or 25 months from receipt under § 1002.12(b)(3)). Deleting the record on August 15 violates federal recordkeeping rules.

---

### What the Creditor Must Do Instead

Within **30 days** of receipt—by **August 31, 2026**—the creditor must execute one of two statutory notice paths under 12 C.F.R. § 1002.9:

- **Option A: Notice of Incompleteness (Recommended)**  
  Send a written Notice of Incompleteness under § 1002.9(c)(2) (following Appendix C, Form C-6) that:
  - Specifies the missing item needed (linking the bank account);
  - Designates a reasonable period of time for the applicant to provide it; and
  - Informs the applicant that failure to provide the requested information within the designated timeframe will result in no further consideration.
  *(If the applicant fails to respond within the designated window, the creditor has no further notification obligations and may close the file.)*

- **Option B: Adverse Action for Incompleteness**  
  Deny the application and provide a written adverse action notice under § 1002.9(a)(1)(ii) and § 1002.9(a)(2) containing the action taken, creditor contact information, the ECOA § 701(a) notice, the administering federal agency's information, and the specific reason for denial ("incomplete application" per Comment 9(a)(1)-3) or the right-to-request disclosures.

---

### Concrete Next Steps

1. **Product & Operations:**
   - **Halt Deletion:** Immediately disable backend jobs that auto-delete or purge stalled application records at 14 days.
   - **Automate NOI Delivery:** Deploy automated messaging to trigger compliant written NOIs before Day 30 when an applicant drops off at the bank-link step.
   - **Align UI Funnel:** Reconcile front-end button copy and disclosures with actual backend underwriting triggers.
2. **Recordkeeping:**
   - Preserve the August 1 application record, intake data, and all subsequent notices for at least 25 months (§ 1002.12(b)).
3. **Counsel Review:**
   - Approve standard NOI copy and designated reasonable response windows.
   - Conduct a lookback audit across pipeline logs to identify and remediate any past applications deleted or closed without required notices.