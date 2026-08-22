### trigger
- **Permissible Purpose:** The creditor had a permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) to obtain and use the Experian consumer report in connection with a credit transaction involving the consumer and involving the extension of credit pursuant to a completed personal loan application.
- **Adverse Action:** Denying the completed consumer credit application constitutes an adverse action under 15 U.S.C. § 1681a(k)(1)(B)(iv) (and 15 U.S.C. § 1681a(k)(1)(A)).
- **Causation & Score Use:** The adverse action was based in whole or in part on information in the Experian consumer report, and the creditor used a numerical credit score in taking the adverse action (15 U.S.C. § 1681m(a)(1)-(2)).

### result
- The creditor must provide an FCRA adverse action notice and credit score disclosure to the consumer under 15 U.S.C. § 1681m(a).

### timing
- The assigned FCRA statutory text (15 U.S.C. § 1681m(a)) mandates notice when adverse action is taken based in whole or in part on a consumer report, but specifies no numeric delivery deadline in the selected text.
- Specific delivery deadlines (e.g., 30 days from application completion under ECOA/Regulation B) are outside the FCRA packet; refer to the `reg_b_ecoa` handoff.

### content
Pursuant to 15 U.S.C. § 1681m(a), the notice must include:
1. **Adverse Action Notice:** Notice of the adverse action taken (15 U.S.C. § 1681m(a)(1)).
2. **CRA Identification & Disclaimer:** The name, address, and telephone number (including toll-free number) of Experian; and a statement that Experian did not make the decision to take the adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken (15 U.S.C. § 1681m(a)(3)).
3. **Consumer Rights:** Notice of the consumer's right to obtain a free copy of their consumer report from Experian within 60 days under § 1681j, and the right to dispute the accuracy or completeness of any information with Experian under § 1681i (15 U.S.C. § 1681m(a)(4)).
4. **Credit Score Disclosure:** Written or electronic disclosure of:
   - The numerical Experian credit score used in taking the adverse action (15 U.S.C. § 1681m(a)(2)(A), § 1681g(f)(2)(A)).
   - The range of possible credit scores under the model used (15 U.S.C. § 1681g(f)(1)(B)).
   - The date on which the credit score was created (15 U.S.C. § 1681g(f)(1)(D)).
   - The name of the entity that provided the credit score or credit file (Experian) (15 U.S.C. § 1681g(f)(1)(E)).
   - All key factors that adversely affected the credit score in order of importance (15 U.S.C. § 1681g(f)(1)(C), § 1681g(f)(2)(B)).

### exceptions
- **Enquiries as 5th Key Factor:** While 15 U.S.C. § 1681g(f)(1)(C) caps disclosed key factors at four, 15 U.S.C. § 1681g(f)(9) creates an express exception: if the number of enquiries is a key factor adversely affecting the score, it must be included without regard to the numerical limit. Because enquiries ranked fifth, all five factors (the top four factors plus enquiries as the fifth factor) must be disclosed in the score block.
- **Factor Separation:** Credit score key factors represent reasons that adversely affected the bureau score under the scoring model; they are not the creditor's internal underwriting reasons. They must remain strictly separate from the creditor's actual principal denial reasons (four overdrafts in six months, 48% DTI) and must not be substituted for underwriting reasons.

### controls
- **Field Separation:** Maintain distinct, dedicated data fields in notification systems for (1) creditor principal underwriting reasons and (2) bureau credit score key factors to prevent cross-contamination.
- **Factor Ordering & Enquiries Rule:** Configure notice generation logic to output credit score key factors in order of importance, automatically including the 5th factor when enquiries adversely affect the score under § 1681g(f)(9).
- **Audit Trace & Retention:** Store and preserve pre-access permissible purpose confirmation (§ 1681b(a)(3)(A)), credit report and score payload, score creation date, score range, exact factor rankings, rendered notice content, and delivery timestamp.

### unresolved_facts
- Exact Experian contact details (current mailing address and toll-free telephone number).
- Exact numerical credit score value, model score range, score creation date, and specific text for the top 4 score key factors.
- Notice delivery channel (written vs. electronic) and whether the document will be combined with Regulation B disclosures.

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
- `reg_b_ecoa`: Handoff to Regulation B / ECOA counsel/module for requirements governing principal denial reasons disclosure (four overdrafts in six months, 48% DTI), 30-day notice timing/deadlines from completed application, record retention requirements (25 months), and rules regarding combined ECOA/FCRA model forms.
- `state_law`: Handoff to state credit reporting and consumer lending counsel for any state-specific adverse action, score disclosure, or timing mandates.