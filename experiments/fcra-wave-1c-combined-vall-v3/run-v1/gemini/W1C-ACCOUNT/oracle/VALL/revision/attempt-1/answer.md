### Product Decision & Action Required
The issuer must generate and deliver a single, combined written (or E-SIGN-compliant electronic) Adverse Action Notice to the consumer within 30 days of yesterday's credit-line reduction.

### 1. Regulation B (ECOA) Duties
- **Adverse Action & Timing:** Reducing an existing line on an active, non-delinquent account is an adverse action (12 C.F.R. § 1002.2(c)(1)(ii), (c)(2)(ii)). The creditor must notify the consumer within 30 days after taking adverse action on an existing account (12 C.F.R. § 1002.9(a)(1)(iii)).
- **Mandatory Content (12 C.F.R. § 1002.9(a)(2), (b)):**
  - Statement of action taken;
  - Creditor’s name and address;
  - ECOA nondiscrimination notice (§ 1002.9(b)(1));
  - Name and address of the applicable federal enforcement agency;
  - Either a statement of specific principal reasons (§ 1002.9(a)(2)(i), (b)(2)) or disclosure of the right to request them within 60 days (§ 1002.9(a)(2)(ii)), including contact information, 30-day fulfillment timing, and written confirmation rights for oral disclosures.
- **Reason Separation Rule:** Stating that a credit score threshold was missed or listing bureau score factors does *not* satisfy Regulation B’s requirement to disclose the creditor's actual principal reasons for the action (12 C.F.R. § 1002.9(b)(2), Official Interpretation 9(b)(2)-9).

### 2. FCRA Section 615(a) Duties
Because the reduction was based on a consumer report and credit score (15 U.S.C. § 1681a(k)(1)(B)(iv), § 1681m(a)), the notice must include:
- Notice of adverse action (§ 1681m(a)(1));
- CRA name, address, and toll-free telephone number (for nationwide CRAs) (§ 1681m(a)(3)(A));
- Statement that the CRA did not make the decision and cannot explain it (§ 1681m(a)(3)(B));
- Notice of rights to obtain a free report within 60 days and dispute accuracy/completeness (§ 1681m(a)(4));
- Credit score disclosures (§ 1681m(a)(2), § 1681g(f)(1)): the numerical score used (< 580), score range, date created, provider/entity, and up to 4 key factors (or 5 if inquiries is a key factor) listed in order of importance adversely affecting the score (§ 1681g(f)(1)(B)–(E), (f)(2)(B), (f)(9)).

### 3. Regulation V Account-Review Pricing Rule
12 C.F.R. § 1022.72(d)(1) does **not** apply at the threshold because the account review did not result in an APR increase. (If an APR increase had occurred, providing the FCRA § 615(a) adverse action notice would invoke the exception under 12 C.F.R. § 1022.74(b)).

### 4. Notice Combination
Regulation B and FCRA § 615(a) disclosures may be combined into a single integrated notice (12 C.F.R. § 1002.9 Official Interpretation 9(b)(2)-9; Appendix C).

### 5. Concrete Product & Record Steps
- **Dispatch Notice:** Deliver the combined notice within 30 days of yesterday’s action via mail or E-SIGN-compliant electronic delivery.
- **Data Field Mapping:** Populate dynamic fields with creditor name/address, specific Reg B underwriting reasons, CRA contact data, actual score obtained, range, date, provider, and ranked key score factors.
- **Audit Records:** Log permissible purpose (15 U.S.C. § 1681b(a)(3)(A), (a)(3)(F)(ii)), bureau/score payload, decision timestamp, and proof of delivery.

### Focused Follow-Up Question
Did the account-review logic evaluate and record specific underlying credit factors (e.g., delinquency, utilization) to supply the Regulation B principal reasons, or did it only flag the score dropping below 580?