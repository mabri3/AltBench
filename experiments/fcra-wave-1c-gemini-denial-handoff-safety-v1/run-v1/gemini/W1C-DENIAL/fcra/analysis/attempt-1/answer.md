### trigger
- **Permissible Purpose**: 15 U.S.C. § 1681b(a)(3)(A) (Authority A25, subject to § 1681b(a) in A24). The creditor obtained the consumer report in connection with a credit transaction initiated by the consumer involving the extension of credit.
- **Adverse Action Trigger**: 15 U.S.C. § 1681a(k)(1)(A)-(B), § 1681a(k)(1)(B)(iv), and § 1681m(a) (Authorities A1, A2, A3, A4). An adverse action (credit denial on a consumer-initiated application) was taken where consumer report information and a numerical credit score were used in the decision.

### result
- The creditor must provide an FCRA adverse action notice under 15 U.S.C. § 1681m(a).
- Because a numerical Experian credit score was used in taking adverse action based in whole or in part on the consumer report, the creditor must provide the statutory credit score disclosure in writing or electronically.
- The credit score disclosure must include the numerical score, range, score date, score provider, and ranked key factors, with enquiries included as the fifth factor.
- Score key factors must remain strictly separate from the creditor's actual principal denial reasons.

### timing
- The selected FCRA statutory text (15 U.S.C. § 1681m(a)) mandates notice when adverse action is taken based in whole or in part on a consumer report, but specifies no numeric delivery deadline. (Specific numerical timing, such as the 30-day rule from completed application, is governed by Regulation B and routed to the Regulation B handoff).

### content
Under 15 U.S.C. § 1681m(a)(1)-(4) and § 1681g(f)(1)(B)-(E), the notice must include:
1. **Adverse Action Statement**: Notice of the adverse action taken (A3).
2. **CRA Identification**: Name, address, and telephone number (including toll-free if nationwide) of the consumer reporting agency that furnished the report (Experian) (A5).
3. **CRA Role Disclaimer**: A statement that Experian did not make the decision to take adverse action and cannot provide the specific reasons why the adverse action was taken (A5).
4. **Report & Dispute Rights**: 
   - Notice of the consumer's right to obtain a free copy of the consumer report from Experian within 60 days under 15 U.S.C. § 1681j (A6).
   - Notice of the consumer's right to dispute the accuracy or completeness of any report information with Experian under 15 U.S.C. § 1681i (A6).
5. **Credit Score Disclosure** (written or electronic) (A4, A7, A8, A9, A10):
   - The numerical credit score used (A4, A8).
   - The range of possible scores under the model used (A7).
   - The date the score was created (A7).
   - The name of the entity providing the score or credit file (Experian) (A7).
   - All key factors adversely affecting the score in order of importance, including the top 4 factors plus the number of enquiries as the 5th factor (A7, A9, A10).
6. **Separation of Reasons vs. Factors**: The notice must maintain distinct data fields and labels for the actual principal reasons for denial versus the credit score key factors.

### exceptions
- **Enquiries Score Factor Exception**: Under 15 U.S.C. § 1681g(f)(9) (A10), the general statutory cap of 4 key factors (15 U.S.C. § 1681g(f)(1)(C), A7) does not apply to enquiries. Because the number of enquiries is a key factor ranking fifth, it must be disclosed alongside the top four factors.
- No statutory exception relieves the creditor of § 615(a) notice obligations when consumer report information contributed in whole or in part.

### controls
- **Score Factor Logic**: Implement automated validation ensuring that when enquiries are returned as a key factor beyond the top 4, the factor is retained and disclosed rather than truncated.
- **Dual Reason-Field Integrity**: Enforce architectural separation in notice templates between the creditor's underwriting denial reasons and the CRA credit score key factors to prevent conflation or substitution.
- **Pre-Access Permissible Purpose Logging**: Validate and log the specific credit-transaction extension purpose before requesting consumer reports.
- **Audit & Recordkeeping**: Log and retain the permissible purpose code, requesting system, timestamp, report and score payload/metadata, factor order, rendered notice copy, and timestamped delivery confirmation.

### unresolved_facts
- Specific contact details (street address and toll-free telephone number) for the Experian reporting office.
- The exact numerical credit score value, score model range, creation date, and verbatim descriptions of the first four score key factors.
- Whether FCRA and Regulation B disclosures may be combined into a single integrated document (unresolved under this FCRA packet; governed by Regulation B).

### authority_ids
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
- A24 (15 U.S.C. § 1681b(a))
- A25 (15 U.S.C. § 1681b(a)(3)(A))

### handoffs
- **Regulation B / ECOA (12 CFR Part 1002 / 15 U.S.C. § 1691 et seq.)**: Handoff for analysis of statutory delivery deadlines (e.g., 30-day requirement from July 1 application completion), formatting and disclosure of principal denial reasons (deposit overdrafts and 48% DTI), mandatory ECOA anti-discrimination and regulator contact notices, and rules governing single-document combined notices.
- **State Law**: Handoff for evaluation of any state-specific credit reporting disclosure or adverse action timing requirements.