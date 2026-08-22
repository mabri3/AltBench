### trigger
- **Transaction & Permissible Purpose:** U.S. consumer-purpose, unsecured, closed-end credit with one applicant and no residential collateral. The creditor had a permissible purpose to obtain and use the consumer report under 15 U.S.C. § 1681b(a)(3)(A) in connection with the consumer's application for credit.
- **Application & Counteroffer:** The consumer submitted a completed application requesting $15,000 at 14.99% APR. Based in whole or in part on a consumer report and one numerical credit score, the creditor offered a counteroffer of $10,000 at 28.99% APR.
- **Regulation B Trigger Analysis:** The consumer expressly accepted the counteroffer yesterday prior to consummation.
- **FCRA Trigger Analysis:** Under 15 U.S.C. § 1681a(k)(1)(B)(iv), offering $10,000 at 28.99% APR instead of requested terms is an action/determination in connection with a consumer-initiated application that is adverse to the consumer's interests. Report causation triggers FCRA section 615(a) duties (15 U.S.C. § 1681m(a)). Express acceptance of the counteroffer does not extinguish FCRA adverse action.
- **Regulation V Trigger Analysis:** Under 12 C.F.R. § 1022.70(a)(1) and 12 C.F.R. § 1022.72(a), the creditor used a consumer report and score to grant/extend closed-end credit on material terms (APR under § 1022.71(n)(2)) that are materially less favorable (§ 1022.71(o)) than the most favorable terms available to a substantial proportion of consumers for the same loan type.

### result
- **Regulation B:** No adverse action occurred under 12 C.F.R. § 1002.2(c)(1)(i) because the applicant expressly accepted the counteroffer. No ECOA adverse action notice or statement of specific reasons is required under 12 C.F.R. § 1002.9(a)(2).
- **FCRA Section 615(a):** The creditor is required to provide an FCRA adverse-action notice under 15 U.S.C. § 1681m(a) containing statutory disclosures and credit score information under 15 U.S.C. § 1681g(f).
- **Regulation V:** While a risk-based pricing notice is prima facie triggered under 12 C.F.R. § 1022.72(a), providing the required FCRA section 615(a) adverse-action notice satisfies the adverse action notice exception under 12 C.F.R. § 1022.74(b), relieving the creditor of the obligation to provide a separate risk-based pricing notice upon actual delivery.

### timing
- **Regulation B:** Notice of the counteroffer must have been communicated within 30 days of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)). The 90-day unaccepted counteroffer notice rule under 12 C.F.R. § 1002.9(a)(1)(iv) is inapplicable due to express acceptance.
- **FCRA Section 615(a):** Must be provided upon taking the report-based adverse action; delivery must occur prior to loan consummation scheduled for tomorrow.
- **Regulation V:** Under 12 C.F.R. § 1022.73(c)(1)(i), closed-end pricing notices must be provided before consummation but not earlier than approval communication. If the § 1022.74(b) exception is utilized via FCRA notice delivery, the FCRA notice must be delivered before consummation.

### content
- **Regulation B:** No statement of specific reasons or ECOA adverse action disclosures required under 12 C.F.R. § 1002.9(a)(2). Approval notification may be express or by implication (Official Interpretation 9(a)(1)-2).
- **FCRA Section 615(a) Notice Content (15 U.S.C. § 1681m(a), § 1681g(f)):**
  1. Notice of the adverse action taken (15 U.S.C. § 1681m(a)(1)).
  2. Numerical credit score used in the decision (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A)).
  3. Range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B)).
  4. Key factors adversely affecting the score in order of importance, capped at 4 factors (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(2)(B)), plus the number of enquiries if enquiries adversely affected the score (15 U.S.C. § 1681g(f)(9)).
  5. Date the credit score was created (15 U.S.C. § 1681g(f)(1)(D)).
  6. Name of the person/entity providing the credit score or credit file (15 U.S.C. § 1681g(f)(1)(E)).
  7. Name, address, and telephone number (toll-free for nationwide CRAs) of the CRA furnishing the report (15 U.S.C. § 1681m(a)(3)(A)).
  8. Statement that the CRA did not make the credit decision and cannot provide specific reasons (15 U.S.C. § 1681m(a)(3)(B)).
  9. Notice of consumer's right to obtain a free copy of the consumer report within 60 days under 15 U.S.C. § 1681j and to dispute report accuracy/completeness under 15 U.S.C. § 1681i (15 U.S.C. § 1681m(a)(4)).
- **Fallback Regulation V Notice Content (12 C.F.R. § 1022.73(a)(1), (b)(1)):** Required only if FCRA § 615(a) notice is not provided; includes general risk-based pricing statements (report explanation, terms based on report, terms may be less favorable, CRA contact info, free 60-day report right, dispute rights, CFPB website reference) and credit score disclosures under § 1022.73(a)(1)(ix).

### exceptions
- **Regulation B:** 12 C.F.R. § 1002.2(c)(1)(i) and Official Interpretation 2(c)(2)(v)-1 exclude refusal of requested terms from adverse action when a counteroffer is made and expressly accepted.
- **FCRA Section 615(a):** No statutory exception relieves the requirement to provide § 615(a) notice for an accepted report-caused counteroffer under § 1681a(k)(1)(B)(iv). Enquiry factor rule permits exceeding the 4-factor cap under 15 U.S.C. § 1681g(f)(9).
- **Regulation V:**
  - Specific terms exception (12 C.F.R. § 1022.74(a)(1)): Inapplicable (requested 14.99% APR was not granted).
  - Adverse action notice exception (12 C.F.R. § 1022.74(b)): Applies upon actual delivery of the FCRA section 615(a) adverse action notice.
  - Credit score disclosure exception (12 C.F.R. § 1022.74(d), (e), (f)): Inapplicable (creditor does not operate an exception disclosure program).

### controls
- **Consummation Release Gate:** Place an automated hard release block on loan consummation and funds disbursement scheduled for tomorrow until pre-consummation dispatch and delivery of the compliant FCRA section 615(a) adverse action notice is verified and logged.
- **Audit Trail & Data Preservation:** Record and retain:
  1. Timestamped completed application receipt date and counteroffer delivery date.
  2. Timestamped record of applicant's express counteroffer acceptance.
  3. Consumer report pull record linking access to extension permissible purpose under 15 U.S.C. § 1681b(a)(3)(A).
  4. Exact consumer report payload, numerical credit score, score model range, creation date, score provider, and ranked key factors.
  5. CRA identity and contact information.
  6. Rendered notice content and proof of successful delivery prior to consummation.
  7. Documentation recording reliance on the 12 C.F.R. § 1022.74(b) adverse action exception to Regulation V pricing notice.
- **Separation of Reasons:** Maintain a strict architectural separation between credit score key factors (factors influencing the score model) and creditor underwriting reasons.

### unresolved_facts
- Date the completed application was received (to verify the counteroffer was conveyed within the 30-day requirement of 12 C.F.R. § 1002.9(a)(1)(i)).
- Specific identity, address, and toll-free telephone number of the CRA that furnished the consumer report.
- Exact numerical credit score, scoring model name/range, score creation date, score provider name, and specific ranked key factors (including whether enquiries adversely affected the score).
- Intended delivery channel (electronic vs. written) and verification of electronic delivery compliance.

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- Official Interpretation 2(c)(2)(v)-1
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(iv)
- Official Interpretation 9(a)(1)-1
- Official Interpretation 9(a)(1)-2
- Official Interpretation 9(a)(1)-5
- Official Interpretation 9(a)(1)-6
- 12 C.F.R. § 1002.9(a)(2)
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
- A11
- A12
- A13
- A14 (12 C.F.R. § 1022.72(a))
- A15
- A16
- A17
- A18 (12 C.F.R. § 1022.73(c)(1)(i))
- A19
- A20 (12 C.F.R. § 1022.74(b))
- A21
- A24 (15 U.S.C. § 1681b(a))
- A25 (15 U.S.C. § 1681b(a)(3)(A))
- A27
- A28
- A29

### handoffs
- **Resolved Cross-Regime Alignment:** Cross-law interaction is resolved: under Regulation B, express acceptance constitutes approval of the counteroffer (no ECOA adverse action notice); under FCRA § 1681a(k)(1)(B)(iv), the report-caused counteroffer is an adverse action requiring a § 615(a) notice; under Regulation V § 1022.74(b), actual pre-consummation delivery of the § 615(a) notice exempts the creditor from providing a separate risk-based pricing notice.
- **Legal & Product Handoff Items:** Confirm application intake date to close the Reg B 30-day timing verification; ingest and map CRA contact payload and credit score disclosures into the § 615(a) notice template; verify gating telemetry to ensure consummation cannot proceed until delivery proof is recorded.