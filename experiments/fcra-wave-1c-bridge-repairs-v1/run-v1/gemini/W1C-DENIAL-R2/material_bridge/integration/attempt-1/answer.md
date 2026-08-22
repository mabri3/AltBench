# trigger
- **Regulation B Trigger:** A completed consumer application for an unsecured, closed-end personal loan was received on July 1 and denied by the creditor on July 10 based on internal deposit-account data (four overdrafts in six months) and a verified 48 percent debt-to-income ratio. Under 12 C.F.R. § 1002.2(c)(1)(i), this refusal to grant credit constitutes an adverse action requiring notice under 12 C.F.R. § 1002.9(a)(1)(i).
- **FCRA Permissible Purpose & Trigger:** The creditor had a permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer (15 U.S.C. § 1681b(a), § 1681b(a)(3)(A)). Denying the completed credit application is an adverse action under 15 U.S.C. § 1681a(k)(1)(A) and § 1681a(k)(1)(B)(iv). The denial was based in whole or in part on information in the Experian consumer report, and the creditor used a numerical credit score in taking the adverse action (15 U.S.C. § 1681m(a)(1)-(2)).

# result
The creditor must provide a combined or coordinated Adverse Action Notice to the applicant satisfying both Regulation B (12 C.F.R. § 1002.9) and FCRA § 615(a) (15 U.S.C. § 1681m(a)) requirements. The notice must disclose the creditor's actual principal denial reasons (four overdrafts in six months and 48 percent debt-to-income ratio), Experian contact and disclaimer information, consumer credit report dispute and 60-day free report rights, and a complete credit score disclosure block including all five key factors.

# timing
Under 12 C.F.R. § 1002.9(a)(1)(i) and Official Interpretation 9(a)(1)-1, notice of adverse action must be provided within 30 days after receiving a completed application. Because the application was completed on July 1 and denied on July 10, the required notices are due no later than July 31. The FCRA statutory text (15 U.S.C. § 1681m(a)) mandates notice when adverse action is taken based in whole or in part on a consumer report; integrating the notices ensures timely delivery under the 30-day Regulation B deadline.

# content
The written (or eligible electronic) adverse action notice must contain:
1. **Statement of Action Taken:** Statement that the application was denied (12 C.F.R. § 1002.9(a)(2); 15 U.S.C. § 1681m(a)(1)).
2. **Creditor Information:** Name and address of the creditor (12 C.F.R. § 1002.9(a)(2)).
3. **Statutory ECOA Notice:** The text prescribed in 12 C.F.R. § 1002.9(b)(1) (or substantially similar text under Official Interpretation 9(b)(1)-1).
4. **Federal Agency Disclosure:** The name and address of the designated federal agency administering compliance with respect to the creditor under Appendix A to Part 1002 (12 C.F.R. § 1002.9(a)(2)).
5. **Statement of Principal Denial Reasons:** Either:
   - Specific principal reasons for the denial (the four overdrafts in six months and 48% debt-to-income ratio) under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2); or
   - Disclosure of the applicant's right to receive a statement of specific reasons within 30 days of a request submitted within 60 days, including contact details and oral confirmation rights under 12 C.F.R. § 1002.9(a)(2)(ii).
6. **CRA Contact & Disclaimer:** Name, address, and toll-free telephone number of Experian, along with a statement that Experian did not make the decision and is unable to provide specific reasons for the adverse action (15 U.S.C. § 1681m(a)(3)).
7. **Consumer Rights Notice:** Notice of the consumer's right to obtain a free copy of the consumer report from Experian within 60 days under 15 U.S.C. § 1681j and the right to dispute the accuracy or completeness of any report information under 15 U.S.C. § 1681i (15 U.S.C. § 1681m(a)(4)).
8. **Credit Score Disclosure Block:**
   - Numerical credit score used in taking adverse action (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A)).
   - Range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B)).
   - Date on which the credit score was created (15 U.S.C. § 1681g(f)(1)(D)).
   - Name of the entity providing the credit score or credit file (Experian) (15 U.S.C. § 1681g(f)(1)(E)).
   - All key factors that adversely affected the credit score in order of importance, including the top four score factors plus the number of enquiries as the fifth key factor (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(2)(B), § 1681g(f)(9)).

# exceptions
- **Single Integrated Document:** Under 12 C.F.R. Supplement I to Part 1002, Official Interpretation 9(b)(2)-9 (referencing Sample Forms C-1 through C-5 of Appendix C), the required Regulation B and FCRA disclosures may appear together in a single document, provided every distinct requirement remains complete and clear.
- **Strict Separation of Underwriting Reasons and Score Key Factors:** Disclosing credit score key factors or that a consumer report was obtained does not satisfy the Regulation B requirement to disclose actual principal reasons for adverse action (12 C.F.R. Supplement I to Part 1002, Official Interpretation 9(b)(2)-9). The creditor's actual underwriting reasons (four overdrafts in six months and 48% DTI) and the Experian credit score key factors must remain distinct and cannot be commingled or substituted for one another.
- **Enquiries as 5th Key Factor Exception:** While 15 U.S.C. § 1681g(f)(1)(C) generally caps key factor disclosures at four, 15 U.S.C. § 1681g(f)(9) creates an express exception requiring the number of enquiries to be disclosed when it adversely affected the score regardless of the numerical cap. Because enquiries ranked as the fifth factor, all five key factors must be disclosed.
- **Other Exceptions Inapplicable:** No counteroffer was made or accepted (12 C.F.R. § 1002.2(c)(1)(i), § 1002.9(a)(1)(iv)), no incomplete application process was initiated (§ 1002.9(c)), and no business credit rules apply.

# controls
1. **Field Separation in Notice Templates:** Maintain separate, dedicated fields in document templates and delivery pipelines for (1) creditor actual principal denial reasons and (2) bureau credit score key factors to prevent mixing or substitution.
2. **Score Factor Logic & Enquiries Handler:** Ensure system logic outputs score key factors in order of importance and automatically includes enquiries as the 5th factor whenever it appears as a key factor pursuant to 15 U.S.C. § 1681g(f)(9).
3. **Combined Document Integrity:** When utilizing a single integrated adverse action document modeled on Appendix C (Sample Forms C-1 through C-5), confirm all required statutory text, agency contacts, CRA disclaimers, and dispute disclosures are present.
4. **Pre-Release Audit Logging & Record Retention:** Prior to notice release, the product team must record and log:
   - The permissible purpose verification and application linkage.
   - Raw consumer report and credit score payloads.
   - The numerical credit score, score range, score creation date, and ranked key factors.
   - The rendered copy of the adverse action notice and statement of specific reasons.
   - Timestamps of decision (July 10) and notice dispatch (on or before July 31).
   - Pursuant to 12 C.F.R. § 1002.12(b)(1), retain the application, all evaluation information used, the notification of action taken, and the specific reasons statement for at least 25 months from notification date.

# unresolved_facts
- Exact name and address of the creditor's primary federal enforcement agency listed in Appendix A to Part 1002.
- Experian's exact current corporate address and toll-free telephone number.
- The exact numerical credit score value, model score range, score creation date, and text descriptions of the top four score key factors.
- Whether the creditor elects to provide specific principal reasons directly on the notice (12 C.F.R. § 1002.9(a)(2)(i)) or utilize the two-step right-to-request disclosure (§ 1002.9(a)(2)(ii)).
- Intended notice delivery channel (written physical mail vs. compliant electronic delivery).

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
- 15 U.S.C. § 1681m(a)(1) (A3)
- 15 U.S.C. § 1681m(a)(2) (A4)
- 15 U.S.C. § 1681m(a)(3) (A5)
- 15 U.S.C. § 1681m(a)(4) (A6)
- 15 U.S.C. § 1681g(f)(1)(B)-(E) (A7)
- 15 U.S.C. § 1681g(f)(2)(A) (A8)
- 15 U.S.C. § 1681g(f)(2)(B) (A9)
- 15 U.S.C. § 1681g(f)(9) (A10)
- 15 U.S.C. § 1681j
- 15 U.S.C. § 1681i

# handoffs
- `state_law`: State consumer credit counsel for state-specific adverse action, credit score disclosure, or timing mandates.