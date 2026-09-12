### Product Decision & Counsel Guidance

**Product Decision:** Dispatch a single integrated written Adverse Action Notice to the applicant on or before **July 31**.

---

### 1. Required Notices & Single-Document Integration
* **Combined Document:** Under Regulation B Official Interpretation 12 C.F.R. Part 1002, Supp. I, Comment 9(b)(2)-9 and Appendix C (Sample Forms C-1 through C-5), the creditor may combine its Equal Credit Opportunity Act (ECOA / Regulation B) and Fair Credit Reporting Act (FCRA) disclosures into one integrated document.
* **Timing & Deadline:** Under 12 C.F.R. § 1002.9(a)(1)(i) and Comment 9(a)(1)-1, notice is due within 30 days of receiving the completed application (July 1). The absolute dispatch deadline is **July 31**; the July 10 internal denial date does not modify this statutory window.

---

### 2. Mandatory Notice Content
* **Regulation B Content (12 C.F.R. § 1002.9(a)(2), (b)(1)–(2)):**
  * Statement of action taken (denial of credit application).
  * Creditor name and address.
  * ECOA nondiscrimination notice and contact information for the creditor's federal enforcement agency.
  * Actual principal denial reasons: (1) internal deposit-account history (four overdrafts in six months) and (2) verified debt-to-income ratio (48%) (or right-to-request disclosure under § 1002.9(a)(2)(ii)).
* **FCRA Content (15 U.S.C. §§ 1681m(a), 1681g(f)):**
  * Disclosure that the decision was based in whole or in part on an Experian consumer report.
  * Experian contact details (name, address, toll-free telephone number).
  * Statements that Experian did not make the adverse decision and cannot explain why it was made.
  * Notice of consumer rights to obtain a free consumer report within 60 days (15 U.S.C. § 1681j) and dispute report accuracy/completeness (15 U.S.C. § 1681i).
  * **Credit Score Block:** Numerical score used, score range, score creation date, score provider name (Experian), and **all five key factors** in order of importance. Under 15 U.S.C. § 1681g(f)(9), because inquiries was the fifth factor, it must be included without regard to the normal four-factor limit.

---

### 3. Separation of Denial Reasons vs. Score Factors
* Under Comment 9(b)(2)-9 and 15 U.S.C. § 1681g(f)(2)(B), credit score key factors only explain what adversely affected the bureau score and do not satisfy the ECOA requirement to disclose principal underwriting reasons.
* The notice must present the creditor's actual underwriting reasons (overdrafts and DTI) and the Experian score key factors in distinct, clearly labeled sections.

---

### 4. Product Pre-Release Controls & Records
Before releasing the notice pipeline, record and verify:
1. **Permissible Purpose & Timestamps:** Log the permissible purpose code (15 U.S.C. § 1681b(a)(3)(A)), application completion timestamp (July 1), and decision timestamp (July 10).
2. **Payload Archival & Field Isolation:** Store the raw Experian response; ensure schema separation prevents credit score factors from overwriting actual underwriting reasons.
3. **Audit Trail:** Maintain an immutable log showing notice generation, recipient address, delivery channel, and dispatch date on or before July 31.

*(Note: Prepared for internal counsel review; not formal legal advice to an end user.)*
