### trigger
Under FCRA § 615(a) (15 U.S.C. § 1681m(a)), the adverse action notice requirement is triggered whenever a person takes any adverse action with respect to a consumer that is based in whole or in part on any information contained in a consumer report (`A3`). Adverse action includes an action taken on a consumer-initiated application for credit that is adverse to the consumer's interests (15 U.S.C. § 1681a(k)(1)(A)-(B), `A1`, `A2`). Here, the creditor denied a completed unsecured personal loan application and used an Experian consumer report and numerical credit score in taking that action. Permissible purpose to obtain and use the report existed under 15 U.S.C. § 1681b(a)(3)(A) in connection with a credit transaction involving the extension of credit to the consumer (`A24`, `A25`).

### result
The creditor must provide an FCRA adverse action notice containing the required consumer reporting agency (CRA) identification, statutory statements regarding CRA non-involvement, report dispute and copy rights, and a written or electronic credit score disclosure block (`A3`, `A4`, `A5`, `A6`, `A7`, `A8`, `A9`, `A10`).

### timing
The selected FCRA statutory text establishes the duty to provide notice of the adverse action and credit score disclosures but specifies no numeric delivery period or calendar deadline (`A3`, `A4`). Delivery timing must be coordinated with and governed by the separate Regulation B requirements.

### content
The FCRA adverse action notice must include:
1. **Adverse Action Statement**: Notice that adverse action was taken with respect to the consumer (`A3`).
2. **CRA Identification & Contact**: The name, address, and telephone number (including a toll-free telephone number established by the agency if it compiles and maintains files on consumers on a nationwide basis, such as Experian) of the CRA that furnished the report (`A5(A)`).
3. **CRA Non-Involvement Statement**: A statement that the CRA did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken (`A5(B)`).
4. **Free Report Notice**: Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of a consumer report from Experian within 60 days (`A6(A)`).
5. **Dispute Right Notice**: Notice of the consumer's right under 15 U.S.C. § 1681i to dispute with Experian the accuracy or completeness of any information in the report (`A6(B)`).
6. **Credit Score Disclosure**: Written or electronic disclosure of:
   - The numerical credit score used in taking the adverse action (`A4(A)`, `A8`).
   - The range of possible credit scores under the model used (`A7(B)`).
   - All key factors that adversely affected the credit score in order of importance based on their effect on the score (`A7(C)`, `A9`).
   - The date on which the credit score was created (`A7(D)`).
   - The name of the person or entity that provided the credit score or credit file upon which the score was created (Experian) (`A7(E)`).
7. **Reason and Factor Separation**: The creditor's actual principal denial reasons (four overdrafts in six months, 48% debt-to-income ratio) and the Experian score key factors must remain distinct. Score key factors explain what depressed the numerical score under the scoring model and must not be substituted for or conflated with underwriting reasons.

### exceptions
Under 15 U.S.C. § 1681g(f)(1)(C), key factors disclosed in the score block are normally limited to a maximum of four (`A7(C)`). However, under 15 U.S.C. § 1681g(f)(9), if a key factor that adversely affects the score consists of the number of enquiries, that factor must be included without regard to the numerical cap (`A10`). Because enquiries is the fifth score factor returned by Experian, the score disclosure block must include all top four factors plus enquiries as the fifth factor (disclosing five key factors in total).

### controls
Before notice release, the product team should confirm and record:
1. **Data Field Separation**: Maintain two distinct, labeled data fields in the decision and notice systems for actual principal denial reasons versus credit score key factors.
2. **Enquiry Factor Logic**: Verify that notice generation rules do not truncate the factor list at four when enquiries ranks as the fifth factor.
3. **Payload Data Verification**: Log and verify the exact numerical score, model score range, score creation date, provider name, and Experian contact details (address and toll-free number) returned in the credit bureau payload.
4. **Audit Trail & Logging**: Preserve an immutable record containing the permissible purpose code, requesting system and user, credit report and score inputs, causal factors for the denial, rendered notice text, delivery method, and dispatch timestamp.

### unresolved_facts
1. The exact numerical score, model range, creation date, and specific wording of the top four score factors from the Experian payload.
2. Experian's exact mailing address and toll-free telephone number to be printed on the notice.
3. The chosen delivery method (mail vs. compliant electronic delivery) and dispatch timing.
4. Rules and model forms governing the combination of FCRA disclosures and Regulation B statements of principal reasons into a single document (governed by the separate Regulation B package).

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
- `regulation_b`: Handoff for analysis of Equal Credit Opportunity Act / Regulation B adverse action notification rules, principal denial reasons (four overdrafts in six months, 48% DTI), statutory 30-day delivery deadlines, combined single-document disclosure permissions, and record retention requirements.
- `state_law`: Handoff for review of any applicable state-specific credit reporting and adverse action disclosure statutes.