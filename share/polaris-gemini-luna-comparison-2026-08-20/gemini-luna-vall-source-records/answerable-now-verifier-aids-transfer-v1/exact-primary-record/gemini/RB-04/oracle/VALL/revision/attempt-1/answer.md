### Legal Assessment

**No.** The creditor cannot close the file on August 15 under an internal 14-day abandonment rule, nor may it delete the record.

1. **Application Status:** Under 12 C.F.R. § 1002.2(f) and Comment 2(f)-2, "procedures" include actual decision-making practices, not merely UI labels. Because the creditor evaluates requests after the income step, the August 1 submission is a legally recognized application.
2. **Prohibition on Silent Abandonment:** Inactivity or failure to link a bank account is not an express withdrawal (12 C.F.R. § 1002.9, Comment 9-2). The creditor cannot unilaterally close the file without providing required statutory notices.
3. **Record Retention Violation:** Deleting the file violates 12 C.F.R. § 1002.12(b)(1), which requires creditors to preserve consumer credit applications, evaluation materials, and notices for at least **25 months** after notifying the applicant of action taken or incompleteness (or 25 months from receipt under § 1002.12(b)(3)). Operational closure and record deletion must remain separate.

---

### What the Creditor Must Do Instead

Because the missing bank link is an applicant-completable item and the creditor lacks sufficient data for a credit decision, the creditor must take one of two actions within **30 days of receipt (by August 31, 2026)** pursuant to 12 C.F.R. § 1002.9(c)(1):

- **Option A: Written Notice of Incompleteness (Recommended)**
  Under 12 C.F.R. § 1002.9(c)(2) (and Appendix C, Form C-6), send a written notice that:
  - Specifies the missing item needed (linking the bank account);
  - Designates a reasonable period of time to supply it; and
  - Expressly states that failure to provide the information within that timeframe will result in no further consideration.
  *(If the applicant fails to respond within the designated window, the creditor has no further notification duty under § 1002.9 and may operationally close the file.)*

- **Option B: Denial for Incompleteness**
  Under 12 C.F.R. § 1002.9(a)(1)(ii), § 1002.9(a)(2), and Comment 9(a)(1)-3, deny the application for incompleteness and send a written adverse action notice containing the action taken, creditor identity, ECOA statement, federal regulator, and either the specific reason ("incomplete application") or the complete right-to-request disclosure.

---

### Recommended Next Steps

1. **Product & Engineering:**
   - Immediately halt and disable any automated database purging routines that delete unsubmitted or stalled requests at 14 days.
   - Build an automated written Notice of Incompleteness (NOI) workflow triggered when an applicant stops at the bank-link step, ensuring delivery well before Day 30.
   - Reconcile front-end UI copy/buttons with back-end underwriting intake triggers to align application timing.
2. **Recordkeeping:**
   - Archive the August 1 intake data, timestamps, communications, and subsequent notices in an accessible system for at least 25 months (§ 1002.12(b)).
3. **Counsel Review:**
   - Approve standard Form C-6 NOI copy, delivery mechanisms, and response window definitions.
   - Conduct a lookback review of pipeline records to assess exposure from past premature closures or deletions.

*(Prepared for internal in-house product counsel analysis; does not constitute external legal advice.)*