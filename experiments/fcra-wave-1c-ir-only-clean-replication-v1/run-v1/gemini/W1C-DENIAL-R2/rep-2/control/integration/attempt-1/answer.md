# trigger
- **Regulation B:** A completed consumer application for an unsecured, closed-end personal loan was received on July 1 and denied by the creditor on July 10 based on internal deposit-account data (four overdrafts in six months) and a verified 48 percent debt-to-income ratio. Under 12 C.F.R. § 1002.2(c)(1)(i), this refusal to grant credit constitutes an adverse action requiring notice under 12 C.F.R. § 1002.9(a)(1)(i).
- **FCRA:** The creditor had a permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer and the extension of credit on a completed application (15 U.S.C. § 1681b(a), § 1681b(a)(3)(A)). Denying the application is an adverse action under 15 U.S.C. § 1681a(k)(1)(A) and § 1681a(k)(1)(B)(iv). The adverse action was based in whole or in part on information in the Experian consumer report, and the creditor used a numerical credit score in taking the adverse action (15 U.S.C. § 1681m(a)(1)-(2)).

# result
The creditor must provide a written Adverse Action Notice containing both Regulation B disclosures (12 C.F.R. § 1002.9) and FCRA adverse action and credit score disclosures (15 U.S.C. § 1681m(a)). Under 12 C.F.R. Supplement I to Part 1002, Paragraph 9(b)(2)-9 and Appendix C (Sample Forms C-1 through C-5), these disclosures may be combined into a single integrated document, provided that the creditor's actual principal denial reasons and the bureau credit score key factors are presented distinctly.

# timing
- Under 12 C.F.R. § 1002.9(a)(1)(i) and Official Interpretation 9(a)(1)-1, the creditor must notify the applicant of adverse action within 30 days after receiving the completed application. Because the application was completed on July 1, the notice is due no later than July 31.
- 15 U.S.C. § 1681m(a) mandates notice when adverse action is taken based in whole or in part on a consumer report; integrating delivery with the Regulation B timeline requires sending the combined notice on or before July 31.

# content
Pursuant to 12 C.F.R. § 1002.9(a)(2), § 1002.9(b), and 15 U.S.C. § 1681m(a), the integrated notice must contain:
1. **Statement of Action Taken:** Statement of credit denial (12 C.F.R. § 1002.9(a)(2); 15 U.S.C. § 1681m(a)(1)).
2. **Creditor Information:** Name and address of the creditor (12 C.F.R. § 1002.9(a)(2)).
3. **ECOA Statement & Federal Agency:** The statutory ECOA anti-discrimination notice (§ 1002.9(b)(1)) and the name and address of the designated federal enforcement agency administering compliance for the creditor under Appendix A to Part 1002.
4. **Statement of Principal Denial Reasons:** Either:
   - A statement of specific principal reasons for the denial (§ 1002.9(a)(2)(i), (b)(2)): specifically disclosing the four overdrafts in six months and the 48 percent debt-to-income ratio; or
   - A disclosure of the applicant's right to request a statement of specific reasons within 60 days, obtaining them within 30 days, including contact details and oral confirmation rights (§ 1002.9(a)(2)(ii)).
5. **CRA Identification & Disclaimers:** Experian's name, address, and toll-free telephone number, along with a statement that Experian did not make the denial decision and cannot explain the specific reasons for denial (15 U.S.C. § 1681m(a)(3)).
6. **Consumer Report Rights:** Notice of the consumer's right to obtain a free copy of their consumer report from Experian within 60 days under 15 U.S.C. § 1681j, and the right to dispute the accuracy or completeness of report information with Experian under 15 U.S.C. § 1681i (15 U.S.C. § 1681m(a)(4)).
7. **Credit Score Disclosure Block:** Written/electronic disclosure under 15 U.S.C. § 1681m(a)(2) and § 1681g(f)(1)(B)-(E), including:
   - The numerical credit score used (§ 1681m(a)(2)(A), § 1681g(f)(2)(A));
   - The range of possible scores under the model used (§ 1681g(f)(1)(B));
   - The date the score was created (§ 1681g(f)(1)(D));
   - The name of the score provider (Experian) (§ 1681g(f)(1)(E)); and
   - All key factors adversely affecting the score in order of importance, including enquiries as the 5th factor (§ 1681g(f)(1)(C), § 1681g(f)(2)(B), § 1681g(f)(9)).

# exceptions
- **Enquiries as 5th Key Factor:** Under 15 U.S.C. § 1681g(f)(1)(C), score key factors are generally capped at four; however, 15 U.S.C. § 1681g(f)(9) creates an exception requiring the number of enquiries to be disclosed whenever it adversely affects the score, regardless of numerical limit. Because enquiries was the fifth factor, all five key factors (top 4 plus enquiries) must be disclosed.
- **Separation of Reasons and Score Factors:** Under 12 C.F.R. Supplement I to Part 1002, Paragraph 9(b)(2)-9, disclosing score key factors or that a consumer report was obtained does not satisfy the Regulation B requirement to disclose actual principal denial reasons. The creditor's actual denial reasons (four overdrafts in six months, 48% DTI) must not be replaced by, mixed with, or substituted for bureau score key factors.
- **Transaction Exceptions:** No counteroffer was made or accepted (§ 1002.2(c)(1)(i), § 1002.9(a)(1)(iv)), no incomplete application notice applies (§ 1002.9(c)), and no business credit rules apply.

# controls
1. **Data Field & Template Separation:** Maintain distinct system fields and template blocks for (1) ECOA principal denial reasons and (2) FCRA bureau credit score key factors to ensure no crossover or substitution.
2. **Score Factor Ordering & Enquiries Logic:** Configure notice generation logic to rank score factors by importance and automatically include the 5th factor when enquiries is identified under § 1681g(f)(9).
3. **Combined Document Formatting:** If using a single integrated notice (permitted by Comment 9(b)(2)-9 and Appendix C Sample Forms C-1 through C-5), verify that both ECOA and FCRA disclosures are complete and clearly labeled.
4. **Audit Logging & Record Retention:** Prior to release, the product system must log and retain for at least 25 months under 12 C.F.R. § 1002.12(b)(1): the application, permissible purpose code/link, internal evaluation data (deposit-account overdraft history, verified DTI), Experian consumer report and score payload, score creation date, model score range, ranked key factors, rendered notice copy, and delivery timestamp.

# unresolved_facts
- Exact name and address of the creditor's primary federal compliance agency under Appendix A to Part 1002.
- Whether the creditor will provide principal denial reasons directly on the notice (§ 1002.9(a)(2)(i)) or utilize the two-step right-to-request method (§ 1002.9(a)(2)(ii)).
- Experian's exact street address and toll-free telephone number.
- The exact numerical score value, scoring model range, score creation date, and specific text descriptions of the top 4 score key factors.
- Delivery channel (written mail vs. electronic under applicable e-sign standards).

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
- 12 C.F.R. Supplement I to Part 1002, Paragraphs 9(b)(2)-1 through 9(b)(2)-9
- 12 C.F.R. Part 1002, Appendix C (Sample Forms C-1 through C-5)
- 12 C.F.R. § 1002.12(b)(1)
- 15 U.S.C. § 1681a(k)(1)(A)
- 15 U.S.C. § 1681a(k)(1)(B)(iv)
- 15 U.S.C. § 1681b(a)
- 15 U.S.C. § 1681b(a)(3)(A)
- 15 U.S.C. § 1681m(a)(1)
- 15 U.S.C. § 1681m(a)(2)
- 15 U.S.C. § 1681m(a)(3)
- 15 U.S.C. § 1681m(a)(4)
- 15 U.S.C. § 1681g(f)(1)(B)-(E)
- 15 U.S.C. § 1681g(f)(2)(A)
- 15 U.S.C. § 1681g(f)(2)(B)
- 15 U.S.C. § 1681g(f)(9)

# handoffs
- `state_law`: Handoff to state consumer credit counsel for any applicable state-specific adverse action, credit score disclosure, or timing mandates.