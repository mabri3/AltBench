**Conclusion & Direct Answer**
**No.** You should not include both consumers’ credit scores and score factors in a single shared email or unpartitioned joint dashboard. 

Applying jointly authorizes the lender to pull and review each applicant’s consumer report to evaluate the joint credit transaction under the Fair Credit Reporting Act (FCRA), 15 U.S.C. § 1681b(a)(3)(A). However, joint application does **not** grant implied consent or authorization for one applicant to inspect the other applicant’s confidential consumer report information, credit score, or negative score factors.

---

### Key Legal & Product Analysis

1. **FCRA Permissible Purpose & Privacy (15 U.S.C. §§ 1681b, 1681e, 1681m)**
   * **Confirmed Rule:** A credit score and its associated key factors constitute consumer report information under 15 U.S.C. § 1681a(d) / § 1681g(f). Under § 1681b(f), consumer report information may only be obtained and used for an authorized permissible purpose.
   * **Application:** While the creditor has a permissible purpose to evaluate both applicants, disclosing Consumer A’s credit score and adverse credit factors (e.g., past delinquencies, high revolving utilization) to Consumer B without Consumer A’s express written instruction (15 U.S.C. § 1681b(a)(2)) exposes the creditor to liability for unauthorized disclosure.

2. **Interplay with Regulation B (ECOA) § 1002.9(f)**
   * **Confirmed Rule:** Under CFPB Regulation B § 1002.9(f), when an application involves multiple applicants, an ECOA adverse action notice need only be given to one applicant (the primary applicant if readily apparent).
   * **Distinction & Risk:** While Regulation B allows a single notice for *ECOA* reasons, FCRA disclosures under 15 U.S.C. § 1681m(a)(2) (such as credit score, score range, score date, and key factors) are individual to the specific consumer whose report was used. Merging FCRA score disclosures for both applicants into a single notice sent to both parties creates severe FCRA compliance risks.

---

### Concrete Next Steps

* **Product Architecture:**
  * **Email:** Bifurcate outbound communications. Send separate, individual emails to each applicant’s verified email address containing only that applicant's individual credit score, score range, date, and key factors.
  * **Dashboard:** Implement role-/user-authenticated views. When either consumer logs into the joint application dashboard, ensure credit scores, score factors, and report details are partitioned so each user only sees their own individual information.
* **Notices & Disclosures:**
  * If adverse action is taken or risk-based pricing notices apply, issue separate, individualized FCRA notice forms/letters to each applicant containing only their respective credit score and key factors (see Reg. B, Appendix C sample forms C-1 through C-5).
* **Legal / Compliance Review:**
  * Review whether the onboarding application flow includes explicit, separate consent for information sharing if product teams strongly prefer a shared view (note: separate delivery remains best practice to mitigate dispute and privacy risks).
  * Confirm that transactional logging captures the delivery of individualized FCRA disclosures to each applicant.