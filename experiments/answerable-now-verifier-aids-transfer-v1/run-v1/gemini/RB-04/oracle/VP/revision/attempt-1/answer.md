### Legal Assessment

**No.** The creditor cannot close the file on August 15 under a 14-day abandonment rule, and it cannot delete the record.

1. **Application Classification:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation 2(f)-2, "procedures" refers to actual decision-making practices rather than UI labels. The August 1 submission is an application.
2. **Prohibition on Unilateral Abandonment Without Notice:** Inactivity is not an express withdrawal (Official Interpretation 9-2). Under 12 C.F.R. § 1002.9(c)(1), within 30 days of receiving an incomplete application regarding matters the applicant can complete (by **August 31, 2026**), the creditor must provide either a notice of action taken or a written notice of incompleteness.
3. **Record Retention Violation:** Deleting the record violates 12 C.F.R. § 1002.12(b)(1), which requires retaining application records, evaluated information, and notification copies for at least **25 months** from the date the creditor notifies the applicant of action taken or incompleteness.

---

### Required Actions by August 31, 2026

The creditor must select and execute one of two statutory notice paths under § 1002.9(c)(1):

- **Option A: Written Notice of Incompleteness (§ 1002.9(c)(2), Form C-6) [Recommended]**
  Send a written notice that:
  - Specifies the missing information (linking a bank account);
  - Designates a reasonable period of time for the applicant to provide it; and
  - Informs the applicant that failure to provide the information will result in no further consideration.
  *Note:* If the applicant does not respond within the designated period, the creditor has no further notice obligations and may close the application workflow.

- **Option B: Adverse Action Notice for Incompleteness (§ 1002.9(a)(1)(ii), (a)(2); Comment 9(a)(1)-3)**
  Deny the application for incompleteness and deliver a written adverse action notice containing the statement of action taken, creditor contact information, ECOA notice, administering agency disclosure, and either the specific reason ("incomplete application") or notice of the right to request reasons.

---

### Concrete Next Steps

1. **Product & Engineering:**
   - **Halt Deletion:** Immediately disable any automated 14-day deletion or purge routines.
   - **Automate NOI Flow:** Implement triggered delivery of compliant Notices of Incompleteness before Day 30 whenever an applicant drops out at the bank-link step.
   - **Align UI:** Align front-end submission button text and funnel stages with backend underwriting evaluation triggers.

2. **Recordkeeping Controls:**
   - Archive all intake data, funnel timestamps, and generated notices in accessible storage for at least 25 months pursuant to § 1002.12(b).

3. **In-House Counsel Review:**
   - Approve standard Notice of Incompleteness templates (conforming to Appendix C, Form C-6) and designated response timelines.
   - Conduct a lookback audit of stalled pipeline records to remediate any files improperly purged or closed without notice.

*(Prepared for internal in-house product counsel discussion; not legal advice to an end user.)*