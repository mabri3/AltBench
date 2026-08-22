### trigger
- **Permissible Purpose**: 15 U.S.C. § 1681b(a)(3)(A) (Authority A25, subject to § 1681b(a) in A24). The creditor obtained and used the consumer report in connection with a credit transaction initiated by the consumer involving the extension of credit.
- **Adverse Action Trigger**: 15 U.S.C. § 1681a(k)(1)(A)-(B), § 1681a(k)(1)(B)(iv), and § 1681m(a) (Authorities A1, A2, A3, A4). An adverse action (denial of a completed consumer credit application) was taken where consumer report information and a numerical credit score were used in the decision.

### result
- The creditor must provide an FCRA adverse action notice under 15 U.S.C. § 1681m(a).
- Because a numerical Experian credit score was used in taking the adverse action based in whole or in part on the consumer report, the creditor must provide the credit score disclosure in writing or electronically under 15 U.S.C. § 1681m(a)(2).
- The credit score disclosure must include the numerical score used, score range, score creation date, score provider name, and ranked key factors, with enquiries included as the fifth factor.
- Credit score key factors must remain strictly separate from the creditor's actual principal denial reasons.

### timing
- The selected FCRA statutory text (15 U.S.C. § 1681m(a)) mandates notice when adverse action is taken based in whole or in part on a consumer report, but provides no numeric delivery deadline. (Specific numerical timing deadlines, such as the 30-day requirement following a completed application, are governed by Regulation B and routed to the Regulation B handoff).

### content
Under 15 U.S.C. § 1681m(a)(1)-(4) and § 1681g(f)(1)(B)-(E), the notice must include:
1. **Adverse Action Statement**: Notice of the adverse action taken (A3).
2. **CRA Identification**: Name, address, and telephone number (including a toll-free number for nationwide CRAs) of the consumer reporting agency that furnished the report (Experian) (A5).
3. **CRA Role Disclaimer**: A statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken (A5).
4. **Report & Dispute Rights**: 
   - Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of the consumer report from Experian within 60 days (A6).
   - Notice of the consumer's right under 15 U.S.C. § 1681i to dispute the accuracy or completeness of any information in the report with Experian (A6).
5. **Credit Score Disclosure** (written or electronic) (A4, A7, A8, A9, A10):
   - The numerical credit score used (A4, A8).
   - The range of possible scores under the model used (A7).
   - The date on which the credit score was created (A7).
   - The name of the entity that provided the score or credit file (Experian) (A7).
   - All key factors adversely affecting the credit score in order of importance, disclosing the first four factors plus the number of enquiries as the fifth factor (A7, A9, A10).
6. **Separation of Reasons vs. Factors**: Distinct data fields and labels for the actual principal reasons for denial versus the CRA credit score key factors.

### exceptions
- **Enquiries Key Factor Exception**: Under 15 U.S.C. § 1681g(f)(9) (A10), the general statutory cap of four key factors (15 U.S.C. § 1681g(f)(1)(C), A7) does not apply when enquiries adversely affect the score. Because enquiries are the fifth ranked key factor, they must be included in the score disclosure.
- No statutory exception relieves the creditor of § 615(a) adverse action notice duties when consumer report information contributed in whole or in part to the adverse action.

### controls
- **Score Factor Logic**: Implement validation rules ensuring that when the number of enquiries is returned as a key factor ranking beyond the top four, it is retained and disclosed rather than truncated.
- **Dual Reason-Field Integrity**: Enforce architectural separation in notice generation templates between the creditor's actual underwriting denial reasons and the CRA score key factors to prevent conflation or default substitution.
- **Pre-Access Permissible Purpose Verification**: Confirm and log the specific credit-transaction extension purpose before requesting consumer reports.
- **Audit & Recordkeeping**: Log and preserve the permissible purpose code, requesting system, timestamp, report and score payload metadata, score factor rankings, rendered notice text, and delivery records.

### unresolved_facts
- Specific office address and toll-free telephone number for the Experian entity furnishing the report.
- The exact numerical credit score value, score model range, score creation date, and verbatim descriptions of the first four score key factors.
- Whether FCRA and Regulation B disclosures may be combined into a single integrated document (unresolved under this FCRA packet; governed by separate Regulation B rules).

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
- **Regulation B / ECOA**: Handoff for statutory/regulatory delivery deadlines (e.g., 30 days from July 1 application completion), formatting/disclosure of principal denial reasons (deposit overdrafts and 48% DTI), mandatory ECOA anti-discrimination notice, and single-document notice combination rules.
- **State Law**: Handoff for evaluation of any state-specific credit reporting notice or adverse action disclosure requirements.