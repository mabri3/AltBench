### Product Decision & Legal Duties Summary
The credit-line reduction from $5,000 to $500 is an adverse action under Regulation B and FCRA § 615(a). The product team must dispatch a single integrated written or electronic adverse action notice within the remaining 29-day statutory window (30 days from action).

### 1. Regulation B Duties (12 C.F.R. Part 1002)
- **Adverse Action:** Unilaterally reducing the credit line on an active, current account without class-wide application constitutes an adverse action (12 C.F.R. § 1002.2(c)(1)(ii); delinquency/inactivity exclusions under § 1002.2(c)(2)(ii) do not apply).
- **Timing & Delivery:** Written (or permissible electronic) notice must be provided within 30 days of taking adverse action on an existing account (12 C.F.R. § 1002.9(a)(1)(iii); 29 days remaining).
- **Required Content:** Statement of action taken; creditor identification; statutory ECOA notice (12 C.F.R. § 1002.9(b)(1)); compliance agency name/address; and either:
  1. Specific principal reasons actually scored/considered (12 C.F.R. § 1002.9(a)(2)(i), (b)(2); stating only that the score fell below 580 is legally insufficient); or
  2. Notice of the right to request reasons within 60 days, disclosing the specific office/person contact information and the right to written confirmation within 30 days of an oral response (12 C.F.R. § 1002.9(a)(2)(ii)).

### 2. FCRA Section 615(a) Duties (15 U.S.C. § 1681m(a))
- **Trigger & Authority:** Adverse action taken in an account review based on consumer report/score data (15 U.S.C. §§ 1681a(k)(1)(A), 1681a(k)(1)(B)(iv), 1681b(a)(3)(A), (F)(ii)).
- **Required Content:** Notice of adverse action (15 U.S.C. § 1681m(a)(1)); CRA name, address, and toll-free phone number (15 U.S.C. § 1681m(a)(3)(A)); CRA disclaimer (15 U.S.C. § 1681m(a)(3)(B)); 60-day free report and dispute rights (15 U.S.C. § 1681m(a)(4)); and written/electronic credit score disclosures (score, score range, date created, provider name, and up to 4 key adverse factors, or 5 if inquiries was a factor) (15 U.S.C. §§ 1681m(a)(2), 1681g(f)).

### 3. Regulation V Risk-Based Pricing Inapplicability
The Regulation V account-review pricing rule (12 C.F.R. § 1022.72(d)(1)) does **not** apply primarily because the APR was not increased. Additionally, issuing an FCRA § 615(a) adverse action notice operates as an express exception under 12 C.F.R. § 1022.74(b).

### 4. Notice Combination & Factor Separation
- **Combination:** Expressly permitted under Regulation B Official Interpretation 9(b)(2)-9 and Appendix C (Forms C-1 through C-5). Because Regulation B and score disclosures require written/electronic format, written or electronic delivery must be used.
- **Factor Separation:** Disclosing FCRA credit score key factors does not satisfy Regulation B's specific principal reasons requirement; both distinct disclosures must be provided.

### 5. Product & Legal Next Steps
1. **Notice Dispatch:** Generate and deliver the combined adverse action notice within 29 days.
2. **Reason Mapping:** Configure decision logic to output compliant Regulation B principal reason statements rather than vendor codes or raw score thresholds.
3. **Regulation V Workflow Control:** Configure account-review routing to trigger Regulation V pricing evaluations if an APR increase is ever paired with an account review.
4. **Audit Trail:** Archive permissible purpose logs (15 U.S.C. § 1681b(a)(3)), line and APR snapshots, score payloads, notice text, and delivery timestamps.
5. **Counsel Review:** Counsel should approve the integrated notice template and underlying reason mapping prior to release.

## Audit-preserved addendum

The source-grounded final audit identified the following points. They remain part of this advice and must be resolved before release.

### Integrated-Answer Audit Ledger

**Audit Overview:** The integrated answer accurately synthesizes the core findings across Regulation B, FCRA Section 615(a), and Regulation V, correctly enforces the 30-day timing rule (29 days remaining), confirms notice combination authority under Regulation B Appendix C, and maintains the strict legal separation between Regulation B principal reasons and FCRA/Regulation V score factors.

---

### Correction & Variance Ledger

1. **Omitted Product Control (Regulation V Account-Review Routing):**
   - *Finding:* Dropped from product controls.
   - *Correction:* In addition to general logging, the product recommendations should include configuring automated account-review workflows to route accounts for Regulation V risk-based pricing notice evaluation if an APR increase is ever coupled with an account review in the future (12 C.F.R. § 1022.72(d)(1)).

2. **Incomplete Disclosure Detail (Regulation B Right-to-Request Procedure):**
   - *Finding:* Incomplete statutory detail on the alternative notice option.
   - *Correction:* If the issuer elects the two-step right-to-request reasons procedure under 12 C.F.R. § 1002.9(a)(2)(ii) rather than providing specific principal reasons upfront, the notice must also disclose the specific person or office contact details and the consumer's right to receive written confirmation within 30 days if reasons are initially provided orally.

3. **Regime Boundary Nuance (Regulation V Inapplicability vs. Exception):**
   - *Finding:* Minor analytical conflation between threshold inapplicability and affirmative exception.
   - *Correction:* Clarify that the primary legal basis for not sending a Regulation V notice is that the threshold trigger under 12 C.F.R. § 1022.72(d)(1) is unmet (no APR increase occurred). The adverse action exception under 12 C.F.R. § 1022.74(b) operates as a secondary statutory backstop.

4. **Delivery Modality Harmonization (FCRA vs. Regulation B):**
   - *Finding:* Unspecified delivery constraint.
   - *Correction:* While FCRA § 615(a)(1) generally permits oral, written, or electronic adverse action notice, credit score disclosures (15 U.S.C. § 1681m(a)(2)) and Regulation B adverse action notices (12 C.F.R. § 1002.9(a)(2)) must be written or permissible electronic disclosures. In a combined notice, the stricter written/electronic delivery standard governs.

5. **Factor/Reason Separation Check:**
   - *Finding:* Compliant. The integrated answer correctly specifies that disclosing FCRA key score factors does not satisfy Regulation B's requirement to state specific principal reasons (Official Interpretation 9(b)(2)-9).
