**Product Decision:** Issue a combined written (or compliant electronic) Adverse Action Notice to the applicant no later than **July 31**.

### 1. Required Notice Contents
The integrated notice must satisfy both statutory regimes:
* **Regulation B (12 C.F.R. § 1002.9(a)(2), (b)(1)–(2)):**
  * Statement of action taken (denial of credit application);
  * Creditor’s name and address;
  * ECOA nondiscrimination statement;
  * Name and address of the creditor's administering federal compliance agency;
  * The specific principal denial reasons (or the § 1002.9(a)(2)(ii) disclosure of the right to request them within 60 days).
* **FCRA § 615(a) (15 U.S.C. § 1681m(a)) & § 609(f) (15 U.S.C. § 1681g(f)):**
  * Experian contact info (name, address, toll-free telephone number);
  * Statements that Experian did not make the credit decision and is unable to provide the specific reasons for adverse action;
  * Notice of rights to obtain a free consumer report within 60 days and to dispute the accuracy or completeness of any report information;
  * Numerical credit score, score creation date, score range under the model used, and entity that provided the score/file (Experian);
  * Key score factors.

### 2. Timing Triggers
* **Regulation B (12 C.F.R. § 1002.9(a)(1)(i)):** Mandatory deadline is 30 days after receiving the completed application (completed July 1 -> due **July 31**).
* **FCRA (15 U.S.C. § 1681m(a)):** Notice is triggered by taking adverse action based on the consumer report; statutory text specifies no independent numeric grace period. Send promptly.

### 3. Separation of Denial Reasons vs. Score Factors
Do not combine, conflate, or substitute score factors for actual denial reasons:
* **Regulation B Principal Reasons:** Must state the actual factors considered—here, (1) deposit account overdraft history (4 overdrafts in 6 months) and (2) verified debt-to-income ratio (48%).
* **FCRA Key Score Factors:** Must list the top 4 factors returned by Experian plus the 5th factor (number of enquiries) pursuant to 15 U.S.C. § 1681g(f)(9) and Comment 9(b)(2)-9 (5 factors total).

### 4. Single Document Integration
**Permitted.** Regulation B Appendix C (e.g., sample forms C-1 through C-5) expressly permits combining ECOA and FCRA disclosures into one document (Comment 9(b)(2)-9).

### 5. Pre-Release Product & Record Controls
Before release, confirm and preserve in the audit trail:
1. **Permissible Purpose:** Log credit transaction extension purpose prior to report retrieval (15 U.S.C. § 1681b(a)(3)(A)).
2. **Decision & Notice Snapshot:** Immutable copy of the final notice, delivery timestamp/method, deposit overdraft data, and verified DTI calculation.
3. **Bureau Payload:** The raw Experian report, numerical score, creation date, range, and 5 ranked factors.
*(Note: Specific record retention periods are outside the supplied authority packet and require separate counsel verification.)*

*This guidance is for internal product counsel use and does not constitute formal legal advice.*