### trigger
Receipt of a completed application for an unsecured, closed-end consumer personal loan on July 1, followed by the creditor's denial decision on July 10 refusing to grant credit, which constitutes adverse action under Equal Credit Opportunity Act (ECOA) / Regulation B (12 C.F.R. § 1002.2(c)(1)(i)) and the Fair Credit Reporting Act (FCRA) (15 U.S.C. § 1681a(k)(1)(A)-(B), § 1681a(k)(1)(B)(iv) [`A1`, `A2`]). The adverse action notice requirement under FCRA § 615(a) (15 U.S.C. § 1681m(a) [`A3`]) is triggered because the creditor used an Experian consumer report and numerical credit score in taking the adverse action. Permissible purpose to obtain and use the report existed under 15 U.S.C. § 1681b(a)(3)(A) [`A24`, `A25`].

### result
The creditor must provide a written adverse action notice satisfying both Regulation B (12 C.F.R. § 1002.9(a)(1)(i), § 1002.9(a)(2)) and FCRA § 615(a) (15 U.S.C. § 1681m(a) [`A3`]). The disclosures may be combined into a single document pursuant to Supplement I to Part 1002 (Comment 9(b)(2)-9) and Appendix C (Sample Forms C-1 through C-5). The creditor's actual principal denial reasons (deposit account history: four overdrafts in six months; verified 48% debt-to-income ratio) must be stated to satisfy Regulation B (§ 1002.9(b)(2); Comments 9(b)(2)-2, 9(b)(2)-7) and must remain distinct from the Experian credit score key factors. Disclosing credit report usage or credit score key factors does not satisfy the Regulation B requirement to disclose specific denial reasons (Comment 9(b)(2)-9).

### timing
Under 12 C.F.R. § 1002.9(a)(1)(i) and Comment 9(a)(1)-1, notice must be provided within 30 days after receiving a completed application. Because the application was completed on July 1, the notice is due no later than July 31. FCRA § 615(a) establishes a duty to provide notice of adverse action and credit score disclosures but sets no separate numeric deadline (`A3`, `A4`); FCRA notice delivery is coordinated with and governed by the Regulation B July 31 deadline.

### content
Pursuant to 12 C.F.R. § 1002.9(a)(2), § 1002.9(b)(1)-(2), and 15 U.S.C. § 1681m(a) / § 1681g(f), the written notice must contain:
1. **Statement of Action Taken**: Notice that the credit application was denied (§ 1002.9(a)(2); `A3`).
2. **Creditor Identification**: Name and address of the creditor (§ 1002.9(a)(2)).
3. **ECOA Notice**: The standard anti-discrimination statement substantially similar to 12 C.F.R. § 1002.9(b)(1).
4. **Federal Agency Disclosure**: Name and address of the federal administrative agency overseeing compliance for the creditor (§ 1002.9(a)(2), § 1002.9(b)(1)).
5. **Statement of Specific Principal Denial Reasons**: Either:
   - (a) A statement of specific principal reasons actually considered that caused the denial (internal deposit account history with four overdrafts in six months, and verified 48% debt-to-income ratio) (§ 1002.9(a)(2)(i), § 1002.9(b)(2)); or
   - (b) A disclosure of the applicant's right to receive a statement of specific reasons within 30 days of a request made within 60 days of the notification, with contact details and oral-confirmation rights (§ 1002.9(a)(2)(ii)).
6. **CRA Identification & Contact**: Name, address, and toll-free telephone number of Experian (`A5(A)`).
7. **CRA Non-Involvement Statement**: A statement that Experian did not make the decision and cannot explain why the adverse action was taken (`A5(B)`).
8. **Free Report Notice**: Notice of the consumer's right under 15 U.S.C. § 1681j to obtain a free copy of the report from Experian within 60 days (`A6(A)`).
9. **Dispute Right Notice**: Notice of the consumer's right under 15 U.S.C. § 1681i to dispute the accuracy or completeness of any information with Experian (`A6(B)`).
10. **Credit Score Disclosure Block**: Written or electronic disclosure of:
    - The numerical Experian credit score used in taking adverse action (`A4(A)`, `A8`);
    - The range of possible scores under the model used (`A7(B)`);
    - Key factors adversely affecting the score: the top four key factors listed in order of importance, plus the number of enquiries as the fifth key factor (five factors total) (`A7(C)`, `A9`, `A10`);
    - The date the credit score was created (`A7(D)`); and
    - The name of the entity that provided the score or file (Experian) (`A7(E)`).
11. **Separation of Reasons and Factors**: The actual principal denial reasons (deposit overdrafts and DTI) and the Experian credit score key factors must be displayed in separate, distinct sections and not substituted for one another (Comment 9(b)(2)-9).

### exceptions
- **Regulation B**: None. The completed application was directly denied; counteroffer rules (§ 1002.9(a)(1)(iv)) and incompleteness procedures (§ 1002.9(c)) do not apply.
- **FCRA Key Factor Cap Exception**: Under 15 U.S.C. § 1681g(f)(1)(C), key factors are normally capped at four (`A7(C)`). However, under 15 U.S.C. § 1681g(f)(9) [`A10`], if the number of enquiries is a key factor adversely affecting the score, it must be disclosed without regard to the numerical cap. Because enquiries is the fifth score factor, the disclosure block must include all top four factors plus enquiries as the fifth factor (total of five factors).

### controls
1. **Reason Mapping & Data Separation Control**: Maintain separate data fields in decision and document-generation systems to prevent vendor credit score key factors from populating or conflating with the Regulation B principal denial reasons.
2. **Enquiry Factor Logic**: Verify that notice rendering rules do not truncate the score key factor list at four when enquiries ranks as the fifth factor.
3. **Payload Verification**: Log and verify the exact numerical score, score range, creation date, provider name, factor wording, and Experian contact details (address and toll-free telephone number) from the bureau response payload.
4. **Dispatch & Delivery Tracking**: Implement tracking to guarantee and record proof of notice dispatch on or before the July 31 deadline.
5. **Combined Document Compliance**: Ensure the single combined notice adheres to the content and layout standards of 12 C.F.R. Part 1002, Appendix C (Sample Forms C-1 through C-5), including the correct supervisory agency information.
6. **Record Retention & Audit Trail**: Maintain an immutable audit log (application data, evaluation inputs, permissible purpose, credit report/score payload, adverse action reasons, rendered notice, and dispatch timestamp) and retain for at least 25 months.

### unresolved_facts
1. The exact numerical score, model score range, creation date, and specific wording of the top four score factors from the Experian payload.
2. Experian's exact mailing address and toll-free telephone number to print on the notice.
3. The appropriate federal supervisory agency name and address corresponding to the creditor's entity type and charter for inclusion in the § 1002.9(b)(1) notice.
4. Confirmation of whether the creditor will provide direct reasons (recommended) or the right-to-request procedure under § 1002.9(a)(2)(ii).
5. The chosen delivery channel (mail vs. compliant electronic delivery) and dispatch timing.

### authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)(i)-(ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- Supplement I to Part 1002 (Official Interpretations): Comments 9(a)(1)-1, 9(b)(1)-1, 9(b)(2)-1, 9(b)(2)-2, 9(b)(2)-6, 9(b)(2)-7, 9(b)(2)-8, 9(b)(2)-9
- Appendix C to Part 1002 (Sample Forms C-1 through C-5)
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
- `state_law`: Handoff for review of any applicable state-specific credit reporting and adverse action disclosure statutes.