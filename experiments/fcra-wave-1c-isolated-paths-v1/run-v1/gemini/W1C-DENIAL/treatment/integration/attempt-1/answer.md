### Product Counsel Summary: Integrated Adverse Action Notice

**1. Required Notices & Single-Document Integration**
* **Combined Document Permitted:** Under Regulation B Official Interpretation 12 C.F.R. Part 1002, Supp. I, Comment 9(b)(2)-9 and Appendix C (Sample Forms C-1–C-5), the creditor may combine the required Equal Credit Opportunity Act (ECOA/Regulation B) and Fair Credit Reporting Act (FCRA) adverse action disclosures into a single integrated written notice.
* **Timing & Deadline:** Under 12 C.F.R. § 1002.9(a)(1)(i), notice must be provided within 30 days of receiving the completed application (received July 1). The absolute deadline for dispatch is **July 31**. The internal July 10 denial date does not shorten or extend this 30-day requirement.

**2. Mandatory Content**
* **Regulation B Components (12 C.F.R. § 1002.9(a)(2), (b)(1)–(2)):**
  * Statement of action taken (denial of credit application).
  * Creditor name and address.
  * ECOA nondiscrimination notice and name/address of the creditor's federal regulatory enforcement agency.
  * Statement of the actual principal reasons for denial: internal deposit account history (4 overdrafts in 6 months) and excessive debt-to-income ratio (48%) (or right-to-request disclosure under § 1002.9(a)(2)(ii)).
* **FCRA Components (15 U.S.C. § 1681m(a), § 1681g(f)):**
  * Statement that adverse action was based in whole or in part on an Experian consumer report.
  * Experian contact details (name, address, toll-free telephone number).
  * Disclaimers that Experian did not make the decision and cannot provide reasons for the denial.
  * Notice of consumer rights to obtain a free report within 60 days (§ 1681j) and dispute report accuracy/completeness (§ 1681i).
  * **Credit Score Block (Written/Electronic):** Numerical credit score used, score range, score creation date, score provider name (Experian), and **all five key factors** in order of importance. Under 15 U.S.C. § 1681g(f)(9), because inquiries was the 5th factor, it must be disclosed alongside the top 4 factors without regard to the normal 4-factor limit.

**3. Separation of Denial Reasons vs. Score Factors**
* Under Comment 9(b)(2)-9, credit score key factors only explain what adversely affected the numerical score and do *not* satisfy the ECOA requirement to disclose principal denial reasons.
* The notice must present the creditor's actual underwriting reasons (overdrafts and DTI) and the Experian credit score key factors in distinct, clearly labeled sections.

**4. Product Pre-Release & Recordkeeping Checklist**
Before releasing the notice pipeline, the product team should record and verify:
1. **Permissible Purpose & Decision Timestamps:** Log permissible purpose (15 U.S.C. § 1681b(a)(3)(A)), application completion timestamp (July 1), and decision timestamp (July 10).
2. **Payload Archival & Field Separation:** Retain the raw Experian bureau response and enforce schema isolation so credit score key factors never overwrite actual underwriting denial reasons.
3. **Delivery Audit Trail:** Log notice generation, delivery method/address, and proof of dispatch on or before July 31.

*(Note: Prepared for internal counsel review; not formal legal advice to an end user.)*