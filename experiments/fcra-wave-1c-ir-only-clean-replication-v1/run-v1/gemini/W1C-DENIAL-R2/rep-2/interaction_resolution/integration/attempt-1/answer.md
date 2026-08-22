# trigger
- **Regulation B:** A completed consumer application for an unsecured, closed-end personal loan was received on July 1 and denied by the creditor on July 10 based on internal deposit-account data (four overdrafts in six months) and a verified 48 percent debt-to-income ratio. Under 12 C.F.R. § 1002.2(c)(1)(i), this refusal to grant credit constitutes an adverse action requiring notice under 12 C.F.R. § 1002.9(a)(1)(i).
- **FCRA Permissible Purpose & Adverse Action:** The creditor had a permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) to obtain and use the Experian consumer report in connection with the credit transaction. Denying the completed credit application is an adverse action under 15 U.S.C. § 1681a(k)(1)(A) and § 1681a(k)(1)(B)(iv).
- **Causation & Credit Score Use:** The adverse action was based in whole or in part on information in the Experian consumer report, and the creditor used a numerical credit score in taking the adverse action (15 U.S.C. § 1681m(a)(1)-(2)).

# result
- The creditor must provide a written adverse action notice complying with both Regulation B (12 C.F.R. § 1002.9) and the FCRA (15 U.S.C. § 1681m(a)).
- Disclosures under Regulation B and the FCRA may be combined into a single integrated document pursuant to 12 C.F.R. Supplement I to Part 1002, Official Comment 9(b)(2)-9 and Appendix C (Sample Forms C-1 through C-5), provided that every distinct requirement of each regime remains complete, clear, and distinct.
- The creditor must disclose the actual principal denial reasons (four overdrafts in six months and 48% DTI) and separately disclose the numerical credit score and its key factors.

# timing
- Under 12 C.F.R. § 1002.9(a)(1)(i) and Official Interpretation 9(a)(1)-1, notification of adverse action must be given within 30 days after receiving the completed application.
- Because the application was completed on July 1, the notice (whether standalone or integrated) must be sent no later than July 31.

# content
Pursuant to 12 C.F.R. § 1002.9(a)(2), § 1002.9(b), 15 U.S.C. § 1681m(a), and 15 U.S.C. § 1681g(f), the notice must contain:
1. **Statement of Action Taken:** Statement of credit denial (12 C.F.R. § 1002.9(a)(2); 15 U.S.C. § 1681m(a)(1)).
2. **Creditor Identification:** Name and address of the creditor (12 C.F.R. § 1002.9(a)(2)).
3. **Statutory ECOA Notice:** The statement required by 12 C.F.R. § 1002.9(b)(1) or substantially similar text.
4. **Administrative Agency:** Name and address of the designated federal agency administering ECOA compliance for the creditor (under Appendix A to Part 1002).
5. **Principal Denial Reasons:** Either:
   - Specific statement of actual principal reasons for denial (four overdrafts in six months and 48% debt-to-income ratio) (12 C.F.R. § 1002.9(a)(2)(i), (b)(2)); or
   - Right to receive a statement of specific reasons within 30 days upon request made within 60 days, including contact details and oral confirmation rights (12 C.F.R. § 1002.9(a)(2)(ii)).
6. **CRA Contact Information & Disclaimer:** Name, address, and toll-free telephone number of Experian, along with a statement that Experian did not make the decision and cannot explain why adverse action was taken (15 U.S.C. § 1681m(a)(3)).
7. **Consumer Report & Dispute Rights:** Notice of the applicant's right to obtain a free consumer report from Experian within 60 days under 15 U.S.C. § 1681j, and the right to dispute report accuracy or completeness under 15 U.S.C. § 1681i (15 U.S.C. § 1681m(a)(4)).
8. **Credit Score Disclosure Block:**
   - The numerical credit score used (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A)).
   - Range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B)).
   - Score creation date (15 U.S.C. § 1681g(f)(1)(D)).
   - Name of the entity providing the score or credit file (Experian) (15 U.S.C. § 1681g(f)(1)(E)).
   - All key factors adversely affecting the score listed in order of importance, including the top 4 factors plus enquiries as the 5th factor pursuant to 15 U.S.C. § 1681g(f)(1)(C), (f)(2)(B), and (f)(9).

# exceptions
- **Combined Document Permission:** Under Official Comment 9(b)(2)-9 and Appendix C (Sample Forms C-1 to C-5), Regulation B and FCRA disclosures may appear in a single document. However, disclosing FCRA report use or credit score key factors does not satisfy the Regulation B requirement to disclose actual principal denial reasons, and vice versa.
- **Enquiries as 5th Key Factor:** While 15 U.S.C. § 1681g(f)(1)(C) generally caps key factors at 4, 15 U.S.C. § 1681g(f)(9) creates an express exception requiring the number of enquiries to be included when it adversely affects the score, regardless of the numerical cap (resulting in 5 score factors).
- **Other Reg B Exceptions Inapplicable:** No counteroffer was made or accepted (§ 1002.2(c)(1)(i), § 1002.9(a)(1)(iv)), no incomplete application procedure applies (§ 1002.9(c)), and no business credit rules apply.

# controls
- **Field & Reason Separation:** Maintain strict separation in data architecture and notice templates between actual principal denial reasons (deposit-account overdrafts and 48% DTI) and bureau credit score key factors. Score factors must never be substituted for or conflated with underwriting denial reasons (12 C.F.R. Supplement I, Paragraph 9(b)(2)-9).
- **Factor Ordering & Enquiries Rule:** Configure generation logic to output credit score key factors strictly in order of importance and automatically include the 5th factor when enquiries is a key factor under 15 U.S.C. § 1681g(f)(9).
- **Audit Logging & Record Retention:** Pursuant to 12 C.F.R. § 1002.12(b)(1) and FCRA governance controls, preserve for at least 25 months: permissible purpose code and timestamp, application data, internal account data, bureau report and credit score payload, factor rankings, rendered notice text, delivery method, and proof/timestamp of delivery.

# unresolved_facts
- Exact name and address of the creditor's primary federal enforcement agency specified in Appendix A to Part 1002.
- Whether the creditor elects to provide specific principal reasons directly on the notice (§ 1002.9(a)(2)(i)) or use the two-step right-to-request option (§ 1002.9(a)(2)(ii)).
- Experian's exact current address and toll-free telephone number.
- The exact numerical credit score value, model score range, score creation date, and text descriptions of the top 4 score key factors.
- Notice delivery method (written mail vs. E-SIGN compliant electronic delivery).

# authority_ids
- 12 C.F.R. § 1002.2(c)(1)(i)
- 12 C.F.R. § 1002.9(a)(1)(i)
- 12 C.F.R. § 1002.9(a)(2)
- 12 C.F.R. § 1002.9(a)(2)(i)
- 12 C.F.R. § 1002.9(a)(2)(ii)
- 12 C.F.R. § 1002.9(b)(1)
- 12 C.F.R. § 1002.9(b)(2)
- 12 C.F.R. Supplement I to Part 1002, Paragraph 9(a)(1)-1
- 12 C.F.R. Supplement I to Part 1002, Paragraph 9(b)(1)-1
- 12 C.F.R. Supplement I to Part 1002, Paragraphs 9(b)(2)-1 through 9(b)(2)-8
- 12 C.F.R. Supplement I to Part 1002, Paragraph 9(b)(2)-9
- 12 C.F.R. § 1002.12(b)(1)
- 15 U.S.C. § 1681a(k)(1)(A)-(B) (A1)
- 15 U.S.C. § 1681a(k)(1)(B)(iv) (A2)
- 15 U.S.C. § 1681b(a) (A24)
- 15 U.S.C. § 1681b(a)(3)(A) (A25)
- 15 U.S.C. § 1681g(f)(1)(B)-(E) (A7)
- 15 U.S.C. § 1681g(f)(2)(A) (A8)
- 15 U.S.C. § 1681g(f)(2)(B) (A9)
- 15 U.S.C. § 1681g(f)(9) (A10)
- 15 U.S.C. § 1681m(a)(1) (A3)
- 15 U.S.C. § 1681m(a)(2) (A4)
- 15 U.S.C. § 1681m(a)(3) (A5)
- 15 U.S.C. § 1681m(a)(4) (A6)

# handoffs
- `state_law`: Handoff to state consumer credit counsel for any state-specific adverse action, score disclosure, or timing mandates.