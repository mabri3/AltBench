**Short Answer:**
**No.** You are not required to send an adverse action notice on the original $28,000 request. Under Regulation B, offering a lower amount is a counteroffer; because the applicant both expressly accepted (by e-signing loan documents) and used the credit (by drawing $500), the refusal of the original terms does not constitute an adverse action.

---

### 1. Legal Analysis & Applicable Rules

* **Definition of Adverse Action & Counteroffer Exception (12 C.F.R. § 1002.2(c)(1)(i)):**
  Adverse action includes a refusal to grant credit in substantially the amount or terms requested *unless* the creditor makes a counteroffer and the applicant **uses or expressly accepts** the credit offered.

* **Acceptance & Use Rules:**
  * **Express Acceptance:** Regulation B does not mandate a specific UI mechanism (such as clicking an “Accept” button). Executing binding credit agreements—including via electronic signature under the E-SIGN Act (15 U.S.C. § 7001)—constitutes valid express acceptance.
  * **Use:** Drawing funds ($500) represents actual use of the credit facility (see 12 C.F.R. § 1002.2(a), (q)). Satisfying *either* express acceptance or use prevents the transaction from becoming an adverse action; here, the applicant satisfied both.

* **Timing Requirements (12 C.F.R. § 1002.9(a)(1)):**
  * **Initial Counteroffer Notice (§ 1002.9(a)(1)(i)):** A creditor must notify an applicant of action taken (including a counteroffer) within **30 days** of receiving a completed application. (Confirmed satisfied based on the facts provided).
  * **Unaccepted Counteroffers (§ 1002.9(a)(1)(iv)):** If an applicant does *not* expressly accept or use a counteroffer, the creditor must send an adverse action notice within **90 days** of notifying the applicant of the counteroffer. Because the applicant accepted and used the credit, the 90-day notice requirement is **not triggered**.

* **Internal System Labeling:**
  Regulatory compliance is governed by the substantive disposition of the credit request, not internal loan origination system (LOS) status tags. The internal "declined" label does not create an independent legal duty to send a denial notice.

---

### 2. Concrete Next Steps

1. **Product & Systems Logic:**
   * **Suppress Adverse Action Triggers:** Ensure automated notification systems do not queue or fire a 90-day adverse action notice based on the lingering "declined" tag.
   * **Workflow State Machine Alignment:** Update LOS state-machine logic so that e-signature completion and/or an initial draw event automatically transition the application from "Counteroffer / Underwriting" to "Accepted / Originated" rather than leaving the initial request state as "Declined."

2. **Notices & Disclosures:**
   * Verify that upfront counteroffer disclosures and any applicable Risk-Based Pricing (FCRA § 615(h) / 15 U.S.C. § 1681m) disclosures were appropriately delivered at the time the counteroffer was presented.

3. **Counsel Review:**
   * Audit the onboarding flow to confirm that the electronic signature and disclosure delivery process satisfy E-SIGN Act consumer consent requirements (15 U.S.C. § 7001(c)).
   * Review LOS reporting to ensure that accepted counteroffers are accurately categorized in compliance reporting (e.g., Fair Lending monitoring, HMDA/1071 data if applicable) and not misreported as denials.