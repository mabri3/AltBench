### Legal Assessment

**No.** The creditor cannot close the file on August 15 under a 14-day abandonment rule, nor may it delete the record.

1. **Application Status & Notice Obligations:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation Comment 2(f)-2, actual operating practices control over front-end UI labels; therefore, the August 1 submission is an application. Because passive drop-off does not constitute an express withdrawal (Comment 9-2), the creditor must satisfy Regulation B notice requirements within 30 days of receipt—by **August 31, 2026** (§ 1002.9(c)(1)).
2. **Record Retention Violation:** Deleting the record violates 12 C.F.R. § 1002.12(b)(1), which requires retaining all consumer application files, data, and notice records for at least **25 months** after notifying an applicant of action taken or incompleteness. Workflow closure must remain strictly separate from record deletion.

---

### Required Actions (Deadline: August 31, 2026)

The creditor must provide one of two written notice alternatives under § 1002.9(c)(1):

- **Option A: Notice of Incompleteness (NOI) (§ 1002.9(c)(2); Sample Form C-6) [Recommended]**
  Deliver a written notice that:
  - Specifies the precise missing information required (linking a bank account);
  - Designates a reasonable period of time to provide the information; and
  - Informs the applicant that failure to provide it will result in no further consideration.
  *(If the applicant fails to respond within the designated timeframe, the application may be closed with no further notice required.)*

- **Option B: Adverse Action Notice (§ 1002.9(a)(2); Comment 9(a)(1)-3; Sample Form C-1)**
  Deny the application for incompleteness and send a written notice containing:
  - A statement of action taken (denial);
  - Creditor name and address;
  - The statutory ECOA notice (§ 1002.9(b)(1));
  - Name and address of the applicable federal enforcement agency; and
  - Specific principal reasons for denial (e.g., "Credit application incomplete") or disclosure of the right to request reasons.

---

### Concrete Next Steps

1. **Product & Workflow Controls:**
   - **Halt Auto-Deletion:** Immediately disable backend jobs that purge or delete stalled application records at 14 days.
   - **Automate NOI Delivery:** Deploy automated messaging logic to deliver compliant written NOIs before Day 30 when an applicant drops off at the bank-link step.
   - **Align UI Funnel:** Reconcile front-end "Submit application" button placement with actual backend underwriting triggers to ensure intake consistency.

2. **Recordkeeping Controls:**
   - Archive and preserve the August 1 intake records, identity/income information, timestamps, and all issued notices for at least 25 months (§ 1002.12(b)).

3. **Counsel Review:**
   - Approve standard NOI template language, response timeframes, and adverse action reasons.
   - Perform a historical lookback to identify and remediate prior applications prematurely closed or deleted without compliant notice.

*(Prepared for internal product counsel analysis; does not constitute external legal advice.)*