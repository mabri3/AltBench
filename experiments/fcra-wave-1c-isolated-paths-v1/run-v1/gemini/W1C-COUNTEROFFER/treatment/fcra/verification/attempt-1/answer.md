### FCRA Path Analysis: Accepted Less-Favorable Counteroffer

#### 1. Result
An FCRA adverse action notice under 15 U.S.C. § 1681m(a) (Section 615(a)) **is required**. Under the FCRA's consumer-application branch (15 U.S.C. § 1681a(k)(1)(B)(iv)), offering less favorable terms ($10,000 at 28.99% APR instead of requested $15,000 at 14.99% APR) is an action taken in connection with a consumer-initiated application that is adverse to the consumer's interests. Because this action was based in whole or in part on information in a consumer report and a numerical credit score, the consumer's express acceptance of the counteroffer does not eliminate the FCRA Section 615(a) notice duty.

#### 2. Controlling Facts
* **Transaction & Application:** Closed-end, unsecured consumer credit application requesting $15,000 at 14.99% APR.
* **Permissible Purpose:** The lender accessed the consumer report under a valid credit transaction purpose (15 U.S.C. § 1681b(a)(3)(A)).
* **Causation & Terms:** Consumer report data and a numerical credit score caused a counteroffer of $10,000 at 28.99% APR (materially less favorable than the requested terms and the most favorable terms available).
* **Timing & Status:** The consumer expressly accepted yesterday; consummation is scheduled for tomorrow; no funds have disbursed.
* **Notices to Date:** No FCRA adverse-action notice or risk-based pricing exception disclosure has been sent.

#### 3. Trigger
* **15 U.S.C. § 1681a(k)(1)(B)(iv) / § 1681m(a)(1):** An action taken or determination made in connection with an application initiated by a consumer that is adverse to the interests of the consumer, based in whole or in part on information contained in a consumer report.
* **15 U.S.C. § 1681m(a)(2):** A numerical credit score was used in taking the adverse action, triggering mandatory written or electronic credit score disclosures.

#### 4. Required Action and Timing
* **Action:** Provide an FCRA § 615(a) adverse action notice containing all mandatory CRA, consumer rights, and credit score disclosures.
* **Timing:** The selected FCRA statutory text does not prescribe a specific numerical-day delivery deadline, but the operational release recommendation is to deliver the notice **prior to consummation tomorrow** to ensure compliance and coordinate with cross-regime requirements.

#### 5. Required Notice Content
Under 15 U.S.C. § 1681m(a) and § 1681g(f), the notice must include:
1. **Adverse Action Statement:** Notice of the adverse action taken (15 U.S.C. § 1681m(a)(1)).
2. **CRA Identification:** Name, address, and telephone number (including toll-free number for nationwide CRAs) of the CRA that furnished the report (15 U.S.C. § 1681m(a)(3)(A)).
3. **CRA Role Disclaimer:** Statement that the CRA did not make the decision to take the adverse action and cannot provide the specific reasons why the adverse action was taken (15 U.S.C. § 1681m(a)(3)(B)).
4. **Consumer Rights:**
   * Right to obtain a free copy of the consumer report from the CRA within 60 days under 15 U.S.C. § 1681j (15 U.S.C. § 1681m(a)(4)(A)).
   * Right to dispute the accuracy or completeness of any information in the report under 15 U.S.C. § 1681i (15 U.S.C. § 1681m(a)(4)(B)).
5. **Numerical Credit Score Disclosures (Written or Electronic):**
   * The numerical credit score used (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A));
   * Range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B));
   * All key factors that adversely affected the credit score, listed in order of importance, up to 4 key factors (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(2)(B));
   * Enquiries exception: If the number of credit enquiries was a key factor, it must be included as an additional factor without regard to the 4-factor maximum (15 U.S.C. § 1681g(f)(9));
   * Date the credit score was created (15 U.S.C. § 1681g(f)(1)(D));
   * Name of the person or entity that provided the credit score or credit file (15 U.S.C. § 1681g(f)(1)(E)).

#### 6. Records and Product Controls
* **Gating Controls:** Implement an automated workflow gate preventing loan consummation and disbursement until delivery of the § 615(a) notice is recorded.
* **Field Separation:** Maintain strict data separation between credit score key factors (which explain the credit score model) and creditor underwriting reasons.
* **Audit Trail Preservation:** Retain permissible purpose documentation (purpose code, timestamp, user/system), the retrieved report, numerical score, model metadata, key factors, causal decisioning inputs, and proof of notice delivery.

#### 7. Exact Authority
* **15 U.S.C. § 1681a(k)(1)(A)–(B), (B)(iv)** (Adverse action definitions)
* **15 U.S.C. § 1681m(a)(1)–(4)** (Duties of users taking adverse action on consumer reports)
* **15 U.S.C. § 1681g(f)(1)(B)–(E), (f)(2)(A)–(B), (f)(9)** (Credit score and key factor disclosure requirements)
* **15 U.S.C. § 1681b(a), (a)(3)(A)** (Permissible purpose for credit transactions)

#### 8. Boundary Issues and Handoffs for Final Integration
* **ECOA / Regulation B Distinction:** Under Regulation B, express acceptance of a counteroffer means no ECOA adverse action occurred. That rule does not apply to FCRA; the FCRA § 615(a) duty stands independently under 15 U.S.C. § 1681a(k)(1)(B)(iv).
* **Regulation V (Risk-Based Pricing) Coordination:** Actual delivery of the FCRA § 615(a) notice activates the adverse action exception under Risk-Based Pricing rules, eliminating the need to provide a separate standard RBP notice.
* **Electronic Delivery:** If delivered electronically, verify compliance with applicable electronic disclosure consent frameworks prior to transmission.