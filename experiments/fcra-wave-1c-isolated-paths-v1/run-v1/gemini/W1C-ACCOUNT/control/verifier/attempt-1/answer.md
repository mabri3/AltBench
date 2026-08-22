# Issue Ledger: Source-Grounded Audit of Stored Draft

### 1. Regulation B (ECOA) — Claims, Omissions & Content Errors
- **Omission of Creditor Identity (12 C.F.R. § 1002.9(a)(2))**: The draft lists required Reg B notice elements (action taken, specific reasons/right to request, ECOA statement, federal agency info) but omits the mandatory requirement to include the **creditor's name and address**.
- **Right-to-Request Procedure Details (12 C.F.R. § 1002.9(a)(2)(ii))**: The draft mentions the right to receive reasons but omits the required disclosure components if electing the two-step process: request within 60 days, contact details (name, address, telephone) of the office providing reasons, 30-day response deadline, and the right to written confirmation if reasons are given orally.
- **Timing Calculation (12 C.F.R. § 1002.9(a)(1)(iii))**: The credit line reduction occurred "yesterday." The 30-day statutory window runs from the date adverse action was taken on the existing account, meaning approximately 29 days remain.

### 2. FCRA § 615(a) & Credit Score Disclosures — Content & Precision Errors
- **Toll-Free Telephone Requirement (15 U.S.C. § 1681m(a)(3)(A))**: The draft notes "CRA contact information" generally, but the statute specifically mandates providing a **toll-free telephone number** if the consumer reporting agency (CRA) compiles and maintains files nationwide.
- **Key Factor Rule & Inquiry Exception (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(9))**: The draft loosely refers to capturing "top 4–5 key factor codes." Under the statute, key factors are capped at **4**, with a 5th factor permitted *only* if the number of inquiries is a key factor. Furthermore, factors must be listed in order of their importance (15 U.S.C. § 1681g(f)(2)(B)).
- **Format of Disclosures (15 U.S.C. § 1681m(a)(1)–(2))**: The general FCRA adverse action notice may be oral, written, or electronic, but the credit score disclosure must specifically be in **written or electronic** form.

### 3. Regulation V Account-Review Pricing Rule — Analytical Error
- **Threshold Inapplicability vs. Exception Conflation (12 C.F.R. § 1022.72(d)(1) vs. § 1022.74(b))**: The draft asserts Reg V does not apply both because the APR was unchanged and because of the § 1022.74(b) adverse action exception. Analytically, the account-review risk-based pricing rule is **not triggered in the first instance** because § 1022.72(d)(1)(ii) strictly requires an APR increase based on the report. Citing the § 1022.74(b) exception implies the threshold was met when it was not.

### 4. Notice Combination & Reason Separation — Critical Legal Distinctions
- **Non-Substitution of FCRA Score Factors for Reg B Reasons (12 C.F.R. § 1002.9(b)(2), Comment 9(b)(2)-9)**: While combination is permitted (e.g., Appendix C model forms), the draft fails to highlight that disclosing FCRA credit score key factors or stating a credit report was used **does not satisfy** Regulation B's requirement to state the creditor's specific principal reasons for taking adverse action (or the specific factor scored in the system).

### 5. Product Controls & Operational Gaps
- **Permissible Purpose Logging (15 U.S.C. § 1681b(a)(3)(A), § 1681b(a)(3)(F)(ii))**: Product controls must ensure that the account review permissible purpose code and rationale (reviewing an active account / continuing to meet account terms) are documented and tied to the report pull before or at the time of access.
- **Data Pipeline Separation**: Automated pipelines must maintain distinct data mappings for Regulation B principal adverse action reasons versus FCRA numerical credit score key factors.
- **Delivery & E-SIGN Audit Trail**: Electronic delivery must be verified against documented E-SIGN consent; otherwise, fallback to postal mail must be executed within the remaining 29 days.