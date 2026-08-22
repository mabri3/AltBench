### 1. Required Regulation B and FCRA Notices
The creditor must send a combined **Adverse Action Notice and Credit Score Disclosure** covering:

* **Regulation B (ECOA — 12 C.F.R. § 1002.9):**
  * Statement of action taken (denial of the application).
  * Creditor's name and address.
  * Statement of the specific, actual principal reason(s) for the denial.
  * Required ECOA notice statement and the name/address of the creditor's primary federal regulator.

* **FCRA (§ 615(a), 15 U.S.C. § 1681m(a)):**
  * Notice that adverse action was based in whole or in part on information in a consumer report.
  * Name, address, and toll-free telephone number of the consumer reporting agency (Experian).
  * Statement that Experian did not make the credit decision and cannot explain the reasons for the denial.
  * Notice of the consumer's right to obtain a free copy of the Experian report within 60 days and the right to dispute inaccurate/incomplete information.

* **FCRA Credit Score Disclosure (§ 615(a)(2)):**
  * The numerical credit score used in the decision.
  * Date the score was created/pulled.
  * Range of possible credit scores under the Experian model.
  * All key factors adversely affecting the score: the top 4 score factors **plus** the number of inquiries as the 5th factor (because inquiries was a factor and not among the top 4, FCRA requires disclosing it as the additional factor).
  * Name of the score creator/model.

---

### 2. Notice Due Date
* **Deadline: July 31.**
* Under Regulation B (§ 1002.9(a)(1)(i)), the adverse action notice must be sent within **30 days of receiving a completed application** (July 1). The internal denial decision on July 10 does not extend or shorten the statutory 30-day deadline from application completion.

---

### 3. Separation of Denial Reasons vs. Score Factors
* **Must Remain Distinct and Separately Labeled:**
  * **Actual Denial Reasons (Reg B):** Must disclose the creditor's true principal reasons for the adverse action:
    1. Deposit account history (four overdrafts in six months).
    2. Debt-to-income ratio (48% verified DTI).
  * **Credit Score Key Factors (FCRA):** Must list the 5 Experian credit score factors (top 4 factors + number of inquiries).
  * **Rule:** The creditor must not substitute the FCRA credit score factors for the actual Reg B denial reasons, nor conflate the two sections. The notice must clearly distinguish the reasons the *loan was denied* from the factors that *affected the credit score*.

---

### 4. Permissibility of a Single Combined Document
* **Yes.** Regulation B (CFPB Model Forms, e.g., Form C-1 / C-3) and the FCRA expressly permit combining the ECOA adverse action notice and the FCRA § 615(a) adverse action/credit score disclosure into a single integrated written or electronic notice.

---

### 5. What the Product Team Must Record / Log Prior to Release
1. **Reg B Record Retention (12 C.F.R. § 1002.12(b)):**
   * Maintain the full application, credit report, internal account records (overdraft data), DTI calculation, and a copy of the exact adverse action notice sent for at least **25 months** from the date of notification.
2. **Delivery & Timestamp Logs:**
   * Log date/time of transmission, recipient identifier, delivery channel, and E-SIGN consent metadata (if sent electronically).
3. **Credit Score & Decision Traceability:**
   * Store the snapshot of the Experian credit pull, exact score, score range, model name/version, and the 5 key factors provided by Experian at time of decision.

---

### 6. Recommended Next Steps
* **Notice Template Review:** Validate that the template aligns with CFPB Model Form C-1/C-3 with clearly partitioned "Reasons for Denial" and "Credit Score Information" sections.
* **Inquiry Logic Verification:** Verify in automated tests that the rule engine correctly appends inquiries as a 5th factor whenever inquiries adversely affect the score but rank outside the top 4 factors.