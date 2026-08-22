### 1. Legal Characterization & Notice Requirements
Reducing a current cardholder’s credit limit from $5,000 to $500 based on an external credit score constitutes an **adverse action** under both:
- **Regulation B (ECOA)**: An unfavorable change in account terms that does not affect substantially all of a class (12 C.F.R. § 1002.2(c)(1)(ii)). Statutory exclusions for current delinquency/default (§ 1002.2(c)(2)(ii)) and class-wide changes do not apply.
- **FCRA**: An adverse action taken in connection with an account review based in whole or in part on information in a consumer report (15 U.S.C. §§ 1681a(k)(1)(A), 1681a(k)(1)(B)(iv)).

A written adverse action notice must be provided within **30 days** of taking the action (12 C.F.R. § 1002.9(a)(1)(iii); 15 U.S.C. § 1681m(a)). Providing this adverse action notice satisfies user duties and eliminates the need for a separate risk-based pricing notice (15 U.S.C. § 1681m(h)(3)(B)).

### 2. Mandatory Notice Content
The combined notice must contain:
- **Action & Creditor Identity**: A statement of the credit line reduction and the creditor’s name and address (12 C.F.R. § 1002.9(a)(2)).
- **ECOA Notice & Enforcement Agency**: The prescribed ECOA anti-discrimination statement (12 C.F.R. § 1002.9(b)(1)) and the name/address of the creditor’s primary federal enforcement agency.
- **ECOA Specific Principal Reasons**: The specific principal reasons for the reduction (or written notice of the right to request them within 60 days) (12 C.F.R. § 1002.9(a)(2)). *Critical*: Stating merely that the credit score fell below 580 or failed internal thresholds is legally insufficient under § 1002.9(b)(2); the notice must disclose the actual underlying factors scored (Comment 9(b)(2)-4, 9(b)(2)-9).
- **FCRA Credit Score Disclosures**: The numerical score (579), score range, score date, score provider (Experian), and up to 4 key factors adversely affecting the score (or 5 if inquiries was a factor) (15 U.S.C. §§ 1681m(a)(2), 1681g(f)(1)(B)–(E), 1681g(f)(9)). Disclosing FCRA key factors does not satisfy the independent ECOA principal reasons requirement (Comment 9(b)(2)-9).
- **FCRA CRA & Dispute Rights**: Experian’s name, address, and toll-free telephone number (15 U.S.C. §§ 1681m(a)(3)(A), 1681a(p)); a statement that Experian did not make the credit decision and cannot explain why it was made (§ 1681m(a)(3)(B)); and notice of the consumer’s rights to obtain a free report within 60 days (15 U.S.C. § 1681j) and dispute inaccuracies (15 U.S.C. § 1681i).

### 3. Practical Controls & Next Steps
- **Product / Engineering**:
  - Automate notice generation upon line decrease to ensure dispatch within the 30-day window.
  - Implement distinct reason-mapping logic for ECOA principal reasons and FCRA score key factors to prevent conflation (referencing CFPB Regulation B Appendix C model forms).
- **Counsel / Compliance Review**:
  - Confirm the appropriate federal supervisory agency designation based on the institution's charter.
  - Verify that electronic delivery channels satisfy E-SIGN consent requirements where applicable.

*Assumptions & Disclaimer*: Assumes consumer credit. This guidance supports internal legal review and does not constitute formal legal advice or substitute for counsel's independent evaluation.