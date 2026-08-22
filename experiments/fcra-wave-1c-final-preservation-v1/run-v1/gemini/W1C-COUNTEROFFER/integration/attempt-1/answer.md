## trigger
- **Regulation B:** A U.S. consumer submitted a completed application for a $15,000 unsecured, closed-end personal loan at 14.99% APR. Based on a consumer report and numerical credit score, the creditor made a counteroffer of $10,000 at 28.99% APR, which the consumer expressly accepted yesterday prior to scheduled consummation.
- **FCRA:** The creditor obtained and used a consumer report and numerical credit score under permissible purpose (15 U.S.C. § 1681b(a)(3)(A)) to make a counteroffer of $10,000 at 28.99% APR, which is materially less favorable than requested terms and the most favorable terms available to a substantial proportion of consumers. Under FCRA, this constitutes an action taken in connection with a consumer-initiated application that is adverse to the consumer's interests (15 U.S.C. § 1681a(k)(1)(B)(iv)) based in whole or in part on a consumer report (15 U.S.C. § 1681m(a)).
- **Regulation V:** Under 12 C.F.R. § 1022.70(a)(1) and § 1022.72(a), the general risk-based pricing notice requirement is triggered because the creditor used a consumer report and score in connection with an application for consumer-purpose, closed-end credit and, based in whole or in part on that report and score, granted credit on material terms (APR under § 1022.71(n)(2)) that are materially less favorable (§ 1022.71(o)) than the most favorable terms available to a substantial proportion of consumers (28.99% APR offered vs. 14.99% APR requested).

## result
- **Regulation B:** Under 12 C.F.R. § 1002.2(c)(1)(i), a refusal to grant credit as originally requested does not constitute adverse action if the creditor makes a counteroffer and the applicant expressly accepts or uses the credit offered. Because the applicant expressly accepted the counteroffer, no adverse action occurred under Regulation B, and no Regulation B adverse-action notice under 12 C.F.R. § 1002.9 is required.
- **FCRA Section 615(a):** FCRA Section 615(a) adverse-action duties apply independently under 15 U.S.C. § 1681a(k)(1)(B)(iv). Express acceptance of the counteroffer does not extinguish or suppress the FCRA adverse-action notice requirement under the consumer-application statutory branch. The creditor must provide an FCRA Section 615(a) adverse-action notice containing statutory disclosures and the credit score disclosure block.
- **Regulation V Risk-Based Pricing:** Although a risk-based pricing notice is triggered under 12 C.F.R. § 1022.72(a), under 12 C.F.R. § 1022.74(b), actual delivery of the required FCRA Section 615(a) adverse-action notice invokes the adverse-action exception, exempting the creditor from providing a separate Regulation V risk-based pricing notice.

## timing
- **Regulation B:** The creditor must notify the applicant of its counteroffer within 30 days after receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i); Comment 9(a)(1)-1). The 90-day post-counteroffer notice deadline under § 1002.9(a)(1)(iv) does not apply because the counteroffer was expressly accepted.
- **FCRA Section 615(a) & Regulation V:** Notice under 15 U.S.C. § 1681m(a) must be provided when adverse action is taken based on a consumer report. Under 12 C.F.R. § 1022.73(c)(1)(i), closed-end risk-based pricing notices must be provided after approval is communicated but before consummation. Therefore, the FCRA Section 615(a) adverse-action notice (which also satisfies and resolves the Regulation V obligation upon delivery) must be delivered to the consumer prior to loan consummation scheduled for tomorrow.

## content
- **Regulation B:** No adverse-action disclosures under 12 C.F.R. § 1002.9(a)(2) (ECOA notice, agency statement, specific reasons) are required.
- **FCRA Section 615(a) Notice:** Must be provided orally, in writing, or electronically (with the credit score disclosure in writing or electronically pursuant to 15 U.S.C. § 1681m(a) and 15 U.S.C. § 1681g(f)) containing:
  1. Notice of the adverse action taken.
  2. CRA Identification: Name, address, and telephone number (including a toll-free number for nationwide CRAs) of the CRA that furnished the report.
  3. CRA Disclaimer: A statement that the CRA did not make the decision to take the adverse action and is unable to provide the specific reasons why the adverse action was taken.
  4. Dispute & Free Report Rights: Notice of the right to obtain a free copy of the report within 60 days under 15 U.S.C. § 1681j and the right to dispute the accuracy or completeness of any information with the CRA under 15 U.S.C. § 1681i.
  5. Credit Score Disclosure Block (15 U.S.C. § 1681m(a)(2), § 1681g(f)):
     - Numerical credit score used.
     - Range of possible credit scores under the model used.
     - Date on which the credit score was created.
     - Name of the entity that provided the credit score or credit file.
     - All key factors that adversely affected the score, in order of importance, up to 4 factors (with enquiries included as an additional factor if applicable, without regard to the 4-factor limit).
- **Fallback Regulation V Notice Content:** (Applicable only if FCRA § 615(a) notice is not provided; 12 C.F.R. § 1022.73(a)(1)) Clear and conspicuous notice detailing credit history concepts, APR terms set by report, comparative favorability statement, dispute rights, CRA identification and contact info, 60-day free report right, Bureau website link, and credit score disclosures.

## exceptions
- **Regulation B:** Under 12 C.F.R. § 1002.2(c)(1)(i) and Comment 2(c)(2)(v)-1, express acceptance of a counteroffer is an explicit exception to the definition of adverse action.
- **FCRA:** Express acceptance of the counteroffer does not exempt the creditor from FCRA Section 615(a) duties under 15 U.S.C. § 1681a(k)(1)(B)(iv). Enquiries exception: If enquiries adversely affected the score, they must be disclosed under 15 U.S.C. § 1681g(f)(9) regardless of the 4-factor limit.
- **Regulation V:**
  - 12 C.F.R. § 1022.74(a)(1) (Specific terms requested): Does not apply because the requested terms were not granted.
  - 12 C.F.R. § 1022.74(b) (Adverse action notice exception): Applies upon actual pre-consummation delivery of the compliant FCRA Section 615(a) notice, exempting the creditor from providing a separate risk-based pricing notice.
  - 12 C.F.R. § 1022.74(d), (e), (f) (Credit score disclosure exception programs): Do not apply because the creditor does not use an exception program.

## controls
- Implement a release block in the loan origination workflow gating tomorrow's consummation and disbursement until delivery of the compliant FCRA Section 615(a) notice (with score block) is verified and logged.
- Verify and log that the counteroffer notification was communicated within 30 days of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)).
- Maintain separate, distinct data fields for underwriting credit decision reasons versus credit score key factors.
- Preserve complete auditable records, including:
  - Application and permissible purpose record (system, user, timestamp, purpose code under 15 U.S.C. § 1681b(a)(3)(A)).
  - Original requested terms ($15,000 at 14.99% APR), offered terms ($10,000 at 28.99% APR), comparator criteria, and product type.
  - Consumer report and credit score causation records.
  - Auditable timestamped record of express acceptance of the counteroffer prior to consummation.
  - Approval and counteroffer communication timestamps.
  - Credit score metadata (score, range, creation date, provider name, ranked key adverse factors).
  - CRA identification and contact info (including toll-free number).
  - Rendered notice text, delivery channel, electronic consent/delivery proof (if electronic), pre-consummation delivery timestamp, and § 1022.74(b) exception record.

## unresolved_facts
- Whether the counteroffer was communicated to the applicant within 30 days after receiving the completed application.
- Specific identity, address, and telephone number (including toll-free number) of the CRA that furnished the consumer report.
- Specific numerical credit score used, score range, date created, provider name, and ranked key factors (including whether enquiries is an adversely affecting factor).
- Transmission method and verification of consumer consent / electronic delivery compliance if transmitted electronically.

## authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. Part 1002, Supp. I, Comment 2(c)(2)(v)-1
- 12 C.F.R. § 1002.2(c)(3)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(iv)
- 12 C.F.R. § 1002.9(a)(2)
- 12 C.F.R. Part 1002, Supp. I, Comment 9(a)(1)-1
- 12 C.F.R. Part 1002, Supp. I, Comment 9(a)(1)-2
- 12 C.F.R. Part 1002, Supp. I, Comment 9(a)(1)-5
- 12 C.F.R. Part 1002, Supp. I, Comment 9(a)(1)-6
- Regulation B Appendix C, Form C-4
- A1 (15 U.S.C. § 1681a(k)(1)(A)-(B))
- A2 (15 U.S.C. § 1681a(k)(1)(B)(iv))
- A3 (15 U.S.C. § 1681m(a)(1))
- A4 (15 U.S.C. § 1681m(a)(2))
- A5 (15 U.S.C. § 1681m(a)(3))
- A6 (15 U.S.C. § 1681m(a)(4))
- A7 (15 U.S.C. § 1681g(f)(1)(B)-(E))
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

## handoffs
- cross_regime_integration_resolved (Regulation B adverse action negated by express acceptance under § 1002.2(c)(1)(i); FCRA § 615(a) adverse action duty independently triggered under § 1681a(k)(1)(B)(iv); pre-consummation delivery of FCRA § 615(a) notice invokes Regulation V § 1022.74(b) exception, eliminating separate risk-based pricing notice requirement).