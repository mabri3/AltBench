### Legal Assessment

**No.** The creditor cannot unilaterally close the file on August 15 under a 14-day abandonment rule, nor may it delete the record.

1. **Application Status Controls:** Under 12 C.F.R. § 1002.2(f) and Comment 2(f)-2, a creditor’s actual practices define an application regardless of front-end UI labels (e.g., placing "Submit application" after bank-linking). The August 1 submission is a valid, incomplete application.
2. **No Unilateral Abandonment Closure:** Inactivity is not an express withdrawal (Comment 9-2). Under § 1002.9(c)(1), the creditor must take formal action within 30 days of receipt—by **August 31, 2026**.
3. **Prohibition on Record Deletion:** Under § 1002.12(b)(1) and (b)(3), consumer credit applications, evaluation records, and related notices must be retained for at least **25 months** from the date notification is given or from application receipt. Premature deletion violates ECOA/Regulation B.

---

### What the Creditor Must Do Instead

By **August 31, 2026** (within 30 days of receipt), the creditor must issue one of two written notices under § 1002.9(c)(1):

* **Option 1: Notice of Incompleteness (NOI) under § 1002.9(c)(2) (Recommended)**
  * Send a written notice (e.g., using Appendix C, Form C-6) specifying that bank account linking is required, designating a reasonable deadline to complete it, and explicitly warning that failure to respond will terminate further consideration with no additional notice.
  * If the applicant fails to provide the information within the designated period, the creditor has no further notice obligations and may close the file.
* **Option 2: Adverse Action Notice for Incompleteness under § 1002.9(a)(1)(ii) & (a)(2)**
  * Deny the application due to incompleteness (Comment 9(a)(1)-3).
  * Provide written notice containing: statement of action taken; creditor name and address; ECOA notice (§ 701(a)); administering federal agency name/address; and specific reasons for denial ("application incomplete") or disclosure of the right to request reasons.

---

### Concrete Next Steps

1. **Product & Systems Remediations:**
   * **Halt Purge Scripts:** Immediately disable backend deletion routines that purge uncompleted applications at 14 days.
   * **Automate NOI Delivery:** Implement automated triggers to issue compliant Form C-6 NOIs well before Day 30 when applicants stall at the bank-link stage.
   * **Align UI with Underwriting:** Update the front-end application funnel so "Submit" triggers match the actual underwriting intake point.
2. **Record Retention:** Ensure data architecture retains all incomplete application records, telemetry, and issued notices for at least 25 months (§ 1002.12(b)).
3. **Counsel Review:** Counsel should approve the NOI template/timing logic and conduct a lookback audit across pipeline records to remediate past applications improperly closed or deleted.