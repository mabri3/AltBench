## trigger
Under 15 U.S.C. § 1681a(k)(1)(B)(iv) and § 1681a(k)(1)(A)–(B) (A1, A2), an adverse action includes an action taken in connection with a review of an account under 15 U.S.C. § 1681b(a)(3)(F)(ii) (A26) that is adverse to the interests of the consumer. Here, the issuer obtained a consumer report and credit score during an account review conducted pursuant to a permissible purpose (15 U.S.C. § 1681b(a)(3)(A), (F)(ii); A25, A26) and reduced the consumer's active credit line from $5,000 to $500 based on the numerical credit score. Because this adverse action was based in whole or in part on information in a consumer report, notice obligations under 15 U.S.C. § 1681m(a) (FCRA § 615(a); A3) are triggered.

## result
The issuer must provide an adverse action notice to the consumer pursuant to 15 U.S.C. § 1681m(a) (A3). Because a numerical credit score was used in taking the adverse action based on the consumer report, written or electronic disclosure of the numerical credit score and related statutory scoring items is mandatory under 15 U.S.C. § 1681m(a)(2) (A4).

## timing
The assigned FCRA provisions (15 U.S.C. § 1681m(a); A3) require notice when adverse action is taken based on a consumer report, but do not contain an express numerical day deadline in the statutory text. Delivery timing must be coordinated with the applicable separate regulatory regime (e.g., Regulation B).

## content
Pursuant to 15 U.S.C. § 1681m(a) and § 1681g(f), the notice must contain:
1. **Adverse Action Notice:** Notice of the adverse action taken (oral, written, or electronic) (15 U.S.C. § 1681m(a)(1); A3).
2. **CRA Identification:** Name, address, and telephone number of the CRA that furnished the consumer report (including a toll-free telephone number if the agency compiles and maintains files on a nationwide basis) (15 U.S.C. § 1681m(a)(3)(A); A5).
3. **CRA Non-Involvement Statement:** A statement that the CRA did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken (15 U.S.C. § 1681m(a)(3)(B); A5).
4. **Free Report Rights:** Notice of the consumer's right to obtain a free copy of the consumer report under 15 U.S.C. § 1681j within 60 days from the CRA (15 U.S.C. § 1681m(a)(4)(A); A6).
5. **Dispute Rights:** Notice of the consumer's right to dispute with a CRA the accuracy or completeness of any information in a consumer report furnished by the agency under 15 U.S.C. § 1681i (15 U.S.C. § 1681m(a)(4)(B); A6).
6. **Credit Score Disclosures (Written or Electronic):**
   - The numerical credit score used in taking the adverse action (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A); A4, A8);
   - The range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B); A7);
   - All key factors that adversely affected the credit score in the model used, listed in the order of their importance based on their effect on the credit score (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(2)(B); A7, A9);
   - The date on which the credit score was created (15 U.S.C. § 1681g(f)(1)(D); A7);
   - The name of the person or entity that provided the credit score or credit file upon which the credit score was created (15 U.S.C. § 1681g(f)(1)(E); A7).

## exceptions
- **Key Factors Numerical Limit & Enquiry Exception:** Disclose no more than 4 key factors, except that if the number of enquiries adversely affected the credit score, enquiries must be included as an additional factor without regard to the 4-factor limitation (15 U.S.C. § 1681g(f)(1)(C), (9); A7, A10).
- **Credit Score Definition Exclusions:** Under 15 U.S.C. § 1681g(f)(2)(A)(ii) (A8), credit score does not include mortgage scores or automated underwriting ratings considering non-credit assets/LTV or other elements of the underwriting decision.
- **Score Use Limitation:** Score disclosures are required only when a numerical credit score was actually used by the person in taking the adverse action (15 U.S.C. § 1681m(a)(2)(A); A4).

## controls
- **Data Field Separation:** Maintain strict data schema separation between credit score key factors (factors that adversely affected the score from the scoring model) and creditor underwriting/principal action reasons (R2).
- **Permissible Purpose Verification:** Verify and log the permissible purpose (account review under 15 U.S.C. § 1681b(a)(3)(A), (F)(ii); A24, A25, A26) prior to accessing consumer report and score data.
- **Audit Trail & Logging:** Record the timestamp of the credit line reduction, consumer report and score data retrieved, scoring model metadata, score creation date, provider, ranked key factors, CRA contact information, and evidence of notice delivery (R1, R2, R8, P5).

## unresolved_facts
- Specific identity, address, and telephone number (including toll-free if nationwide) of the CRA that furnished the report.
- Exact score creation date, numerical score value (other than falling below 580), score range, and name of the score provider entity.
- Specific ranked key factors generated by the score model and whether credit enquiries were an adverse key factor.
- Selected delivery channel (written vs. compliant electronic transmission).

## authority_ids
- A1 (15 U.S.C. § 1681a(k)(1)(A)–(B))
- A2 (15 U.S.C. § 1681a(k)(1)(B)(iv))
- A3 (15 U.S.C. § 1681m(a)(1))
- A4 (15 U.S.C. § 1681m(a)(2))
- A5 (15 U.S.C. § 1681m(a)(3))
- A6 (15 U.S.C. § 1681m(a)(4))
- A7 (15 U.S.C. § 1681g(f)(1)(B)–(E))
- A8 (15 U.S.C. § 1681g(f)(2)(A))
- A9 (15 U.S.C. § 1681g(f)(2)(B))
- A10 (15 U.S.C. § 1681g(f)(9))
- A24 (15 U.S.C. § 1681b(a))
- A25 (15 U.S.C. § 1681b(a)(3)(A))
- A26 (15 U.S.C. § 1681b(a)(3)(F)(ii))

## handoffs
- `reg_b_ecoa`: Handoff to Regulation B analysis path for ECOA adverse action classification, statement of principal reasons, and timing.
- `reg_v_risk_based_pricing`: Handoff to Regulation V analysis path for applicability of the account-review risk-based pricing rule and notice exceptions.
- `state_law`: Handoff to state consumer credit counsel for state-specific credit line reduction and notice requirements.