### trigger
- **Permissible Purpose:** The creditor had a permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer and involving the extension of credit on a completed personal loan application (15 U.S.C. § 1681b(a), § 1681b(a)(3)(A)).
- **Adverse Action:** Denying the consumer's completed credit application is an adverse action under 15 U.S.C. § 1681a(k)(1)(B)(iv) and § 1681a(k)(1)(A).
- **Causation & Score Use:** The adverse action was based in whole or in part on information in the Experian consumer report, and the creditor used a numerical credit score in taking the adverse action (15 U.S.C. § 1681m(a)(1)-(2)).

### result
- The creditor must provide an FCRA adverse action notice and credit score disclosure to the consumer under 15 U.S.C. § 1681m(a).

### timing
- The selected FCRA statutory text (15 U.S.C. § 1681m(a)) mandates notice when adverse action is taken based in whole or in part on a consumer report, but specifies no numeric delivery deadline in the selected text.
- Specific numeric delivery deadlines (such as Regulation B's 30-day requirement) are governed by external packages; refer to the `reg_b_ecoa` handoff.

### content
Pursuant to 15 U.S.C. § 1681m(a), the notice must include:
1. **Notice of Adverse Action:** Statement of the adverse action taken (15 U.S.C. § 1681m(a)(1)).
2. **CRA Contact & Disclaimer:** The name, address, and telephone number (including toll-free telephone number) of Experian; and a statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken (15 U.S.C. § 1681m(a)(3)).
3. **Consumer Rights Notice:** Notice of the consumer's right to obtain a free copy of their consumer report from Experian within 60 days under 15 U.S.C. § 1681j, and the right to dispute the accuracy or completeness of any information in the report with Experian under 15 U.S.C. § 1681i (15 U.S.C. § 1681m(a)(4)).
4. **Credit Score Disclosure:** Written or electronic disclosure of:
   - The numerical credit score used in taking the adverse action (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A)).
   - The range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B)).
   - The date on which the credit score was created (15 U.S.C. § 1681g(f)(1)(D)).
   - The name of the entity that provided the credit score or credit file (Experian) (15 U.S.C. § 1681g(f)(1)(E)).
   - All key factors that adversely affected the credit score in order of importance (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(2)(B)).

### exceptions
- **Enquiries as 5th Key Factor:** While 15 U.S.C. § 1681g(f)(1)(C) caps disclosed key factors at four, 15 U.S.C. § 1681g(f)(9) creates an express exception: if the number of enquiries is a key factor adversely affecting the score, it must be included without regard to the numerical limitation. Because enquiries ranked as the fifth factor, all five key factors (the top four factors plus enquiries as the fifth) must be disclosed in the score block.
- **Factor Separation:** Credit score key factors represent reasons that adversely affected the bureau credit score in the scoring model; they are not the creditor's internal underwriting reasons. They must remain strictly separate from the creditor's actual principal denial reasons (four overdrafts in six months, 48% DTI) and must not be substituted for underwriting reasons.

### controls
- **Field Separation:** Maintain separate, dedicated data fields in notification systems and document templates for (1) creditor actual principal denial reasons and (2) bureau credit score key factors.
- **Factor Ordering & Enquiries Rule:** Configure notice generation logic to list score key factors in order of importance and automatically include the 5th factor when enquiries is a key factor under § 1681g(f)(9).
- **Audit Logging & Retention:** Record and preserve the permissible purpose code and application link prior to access, report and score payloads, score creation date, model score range, factor rankings, rendered notice content, and delivery timestamp.

### unresolved_facts
- Experian's exact current address and toll-free telephone number.
- The exact numerical credit score value, model score range, score creation date, and text descriptions of the top 4 score key factors.
- Notice delivery method (written vs. electronic) and whether the disclosure will be combined with Regulation B notices.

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
- `reg_b_ecoa`: Handoff to Regulation B / ECOA counsel for rules governing principal denial reasons, notice delivery deadlines, record retention, and single-document combination rules.
- `state_law`: Handoff to state consumer credit counsel for any state-specific adverse action, score disclosure, or timing mandates.