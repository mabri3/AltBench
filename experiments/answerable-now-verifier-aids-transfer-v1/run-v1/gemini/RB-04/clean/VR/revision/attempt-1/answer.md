### Legal Assessment

**No.** On August 15, the creditor cannot unilaterally close the file under a 14-day abandonment rule, nor may it delete the record.

1. **Application Status & Notice Obligation:** Under 12 C.F.R. § 1002.2(f) and Comment 2(f)-2, "procedures" include actual practices; because the creditor evaluates requests at the identity-and-income stage, an application was received on August 1, 2026. Silence or inactivity is not an express withdrawal (Comment 9-2). Under 12 C.F.R. § 1002.9(c)(1), the creditor has 30 days from receipt—until **August 31, 2026**—to notify the applicant.
2. **Record Retention Violation:** Deleting the record violates 12 C.F.R. § 1002.12(b)(1), which mandates retaining consumer credit applications, evaluation records, and notices for at least **25 months** from the date notice of action or incompleteness is sent (or 25 months from receipt under § 1002.12(b)(3)).

---

### What the Creditor Must Do Instead

By **August 31, 2026**, the creditor must execute one of two statutory notice pathways:

- **Option A: Written Notice of Incompleteness (Recommended — 12 C.F.R. § 1002.9(c)(2); Form C-6)**
  Send a written notice that:
  1. Specifies the information needed (linking the bank account);
  2. Designates a reasonable period of time to provide it; and
  3. Expressly states that failure to provide the information within that period will result in no further consideration of the application.
  *Effect:* If the applicant does not respond within the designated time, the creditor has no further notification obligation under § 1002.9 and may close the file without additional notice.

- **Option B: Adverse Action Notice for Incompleteness (12 C.F.R. § 1002.9(a)(1)(ii), (a)(2); Comment 9(a)(1)-3)**
  Deny the application for incompleteness within 30 days, providing a written adverse action notice that includes the specific reason ("credit application incomplete"), creditor information, the ECOA nondiscrimination disclosure (§ 1002.9(b)(1)), and the relevant federal enforcement agency.

---

### Concrete Next Steps

1. **Product & Engineering:**
   - **Disable Purge Routines:** Immediately stop any automated backend job deleting stalled applications at 14 days.
   - **Automate NOI Delivery:** Implement an automated Notice of Incompleteness triggered when an applicant halts at the bank-link step, ensuring delivery well before Day 30.
   - **Align Intake UI:** Align front-end button labeling ("Submit application") with actual underwriting evaluation triggers.
2. **Recordkeeping:**
   - Archive the August 1 data, timestamps, and copy of the notice (NOI or Adverse Action) in retrievable storage for a minimum of 25 months.
3. **Counsel Review:**
   - Review and approve the written NOI template (using Form C-6) and reasonable response timeframe logic (e.g., 10–14 days).
   - Audit past stalled applications to verify whether any were deleted or closed without compliant § 1002.9 notices.

*(Analysis prepared for internal product counsel; does not constitute external legal advice.)*