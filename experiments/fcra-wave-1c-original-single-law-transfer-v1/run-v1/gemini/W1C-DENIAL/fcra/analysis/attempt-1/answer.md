### trigger
Under FCRA § 615(a) (15 U.S.C. § 1681m(a)), the adverse action notice requirement is triggered whenever a person takes any adverse action with respect to a consumer that is based in whole or in part on any information contained in a consumer report (`A3`). Adverse action includes an action taken on a consumer-initiated credit application that is adverse to the consumer's interests (15 U.S.C. § 1681a(k)(1)(B)(iv), `A2`). Here, the creditor denied a completed unsecured personal loan application and used an Experian consumer report and numerical credit score in the decision process. Permissible purpose to obtain and use the report existed under 15 U.S.C. § 1681b(a)(3)(A) for evaluating the credit transaction application (`A24`, `A25`).

### result
The creditor must provide an FCRA adverse action notice containing the required consumer reporting agency (CRA) identification, statutory statements regarding CRA non-involvement, report dispute and copy rights, and a written or electronic credit score disclosure block (`A3`, `A4`, `A5`, `A6`, `A7`, `A9`, `A10`).

### timing
The assigned FCRA statutory authorities establish the duty to provide notice but specify no numeric delivery deadline or calendar window (`A3`, `A4`). Timing and calendar deadline compliance must be governed by the applicable rules under the separate Regulation B / ECOA regime.

### content
The FCRA adverse action notice must include:
1. **Notice of Adverse Action**: Oral, written, or electronic notice that adverse action was taken (`A3`).
2. **CRA Identification & Contact**: Name, address, and telephone number (including a toll-free number for nationwide CRAs like Experian) of the CRA that furnished the report (`A5(A)`).
3. **CRA Decision Disclaimer**: A statement that the CRA did not make the decision to take the adverse action and is unable to provide the specific reasons why the adverse action was taken (`A5(B)`).
4. **Free Report Disclosure**: Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of the consumer report from Experian within 60 days (`A6(A)`).
5. **Dispute Right Disclosure**: Notice of the consumer's right under 15 U.S.C. § 1681i to dispute with Experian the accuracy or completeness of any information in the report (`A6(B)`).
6. **Credit Score Disclosure**: Written or electronic disclosure of:
   - The numerical credit score used in taking the adverse action (`A4(A)`, `A8`).
   - The range of possible credit scores under the model used (`A7(B)`).
   - All key factors that adversely affected the score, listed in order of importance based on their effect on the score (`A7(C)`, `A9`).
   - The date on which the credit score was created (`A7(D)`).
   - The name of the entity that provided the credit score or credit file (Experian) (`A7(E)`).
7. **Separation of Reasons**: The creditor's actual principal denial reasons (four overdrafts in six months, 48% DTI) and the Experian score key factors must be maintained in distinct, separate fields. Score key factors describe what lowered the numerical score and must not be conflated with or substituted for the creditor's underwriting reasons.

### exceptions
Under 15 U.S.C. § 1681g(f)(1)(C), key factors disclosed are normally capped at four (`A7(C)`). However, under 15 U.S.C. § 1681g(f)(9), if the number of enquiries is a key factor adversely affecting the score, it must be included without regard to the four-factor numerical limit (`A10`). Because enquiries is the fifth key factor returned by Experian, the score disclosure block must include all top four factors plus the number of enquiries as the fifth factor (totaling five factors).

### controls
Before release, the product and engineering teams should establish and verify the following operational controls:
1. **Field Separation**: Enforce distinct schema/template fields for creditor underwriting denial reasons versus score key factors to ensure no data contamination.
2. **Enquiry Factor Logic**: Verify the disclosure generation logic includes the fifth factor when that factor is "number of enquiries."
3. **Score Payload Verification**: Log and validate the exact score, model range, creation date, and CRA contact data (name, address, toll-free number) returned in the credit bureau payload.
4. **Audit Trail & Logging**: Preserve an immutable record containing the permissible purpose code, credit report and score inputs, decision timestamps, generated notice text, delivery method, and dispatch timestamps.

### unresolved_facts
1. The specific numerical score value, score model range, creation date, and exact descriptions of the top four score factors from the Experian payload.
2. Experian's exact address and toll-free telephone number to be rendered.
3. The delivery channel to be used (mail vs. compliant electronic delivery).
4. Legal permission and formatting standards for combining Regulation B and FCRA disclosures on a single document (governed by Regulation B).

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
- `regulation_b`: Handoff for analysis of Equal Credit Opportunity Act / Regulation B adverse action notification requirements, statement of principal denial reasons (four overdrafts in six months, 48% DTI), statutory 30-day timing rules, combined disclosure document permissions/model forms, and record retention requirements.
- `state_law`: Handoff for review of any applicable state-specific credit reporting and adverse action notice statutes.