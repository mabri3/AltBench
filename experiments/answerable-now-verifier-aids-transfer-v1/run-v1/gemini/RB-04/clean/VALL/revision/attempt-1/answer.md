### Legal Assessment

**No.** The creditor cannot close the file on August 15 under a 14-day abandonment rule, nor may it delete the record.

1. **Application Status & Notice Timing:** Because the creditor’s actual operating practices evaluate and decide credit requests at the identity-and-income stage, the August 1 request constitutes an application under **12 C.F.R. § 1002.2(f)** and **Comment 2(f)-2**, regardless of front-end UI button labels. Applicant inactivity or failure to complete the bank link is not an express withdrawal (**Comment 9-2**). Under **12 C.F.R. § 1002.9(c)(1)**, the creditor has a 30-day window from receipt—until **August 31, 2026**—to issue required notices.
2. **Record Retention Violation:** Deleting the record on August 15 violates **12 C.F.R. § 1002.12(b)(1)** and **§ 1002.12(b)(3)**, which mandate retaining consumer credit applications, evaluation information, and any notices for at least **25 months** from notification (or receipt). Operational workflow closure must be strictly separated from record preservation.

---

### Required Next Steps

#### 1. Notice Obligations (Action Required by August 31, 2026)
Because the application is missing applicant-completable information necessary to reach a credit decision, the creditor must choose one of two paths under **12 C.F.R. § 1002.9(c)(1)**:

- **Option A: Notice of Incompleteness (Recommended)**
  Under **12 C.F.R. § 1002.9(c)(2)** (see Appendix C, Form C-6), send a written notice that:
  - Specifies the missing information needed (linking the bank account);
  - Designates a reasonable period of time for the applicant to provide it; and
  - Informs the applicant that failure to provide the information will result in no further consideration.
  *If the applicant does not respond within the designated time period, the creditor has no further notification obligations under § 1002.9.*
- **Option B: Adverse Action Notice for Incompleteness**
  Under **12 C.F.R. § 1002.9(a)(1)(ii)**, **§ 1002.9(a)(2)**, and **Comment 9(a)(1)-3**, deny the application for incompleteness within 30 days and provide a written adverse action notice containing the action taken, creditor identity, ECOA notice (§ 1002.9(b)(1)), federal enforcement agency, and the specific reason ("application incomplete") or right-to-request disclosure.

#### 2. Product & Workflow Controls
- **Disable Auto-Purge:** Immediately stop backend routines from deleting or purging incomplete records at 14 days.
- **Automate Written NOIs:** Implement automated triggers to deliver compliant written Notices of Incompleteness before Day 30 when an applicant drops off at the bank-link step.
- **Align UI with Actual Intake:** Reconcile the front-end placement of the "Submit application" button with the actual intake point to eliminate regulatory ambiguity.

#### 3. Recordkeeping & Counsel Review
- Retain all intake data, timestamps, and notice records for 25 months under **12 C.F.R. § 1002.12(b)**.
- In-house counsel should review NOI templates, response deadline logic, and conduct a lookback audit for any past files prematurely closed or purged without compliant notice.