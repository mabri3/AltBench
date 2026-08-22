### Direct Answer
**No.** You should **not** include both consumers' credit scores and score factors in a single shared email or on a shared dashboard where both can see each other's data, given that neither consumer provided express authorization for cross-disclosure.

---

### Material Legal & Compliance Issues

1. **FCRA Privacy and Unauthorized Disclosure (15 U.S.C. §§ 1681a, 1681b, 1681m, 1681g)**
   - **Scope of Permissible Purpose:** Under 15 U.S.C. § 1681b(a)(3)(A), a joint credit application provides the *creditor* a permissible purpose to pull and evaluate each applicant’s consumer report to underwrite the transaction. However, applying jointly **does not** constitute consent or authorization for the creditor to disclose one co-applicant's protected consumer report information (credit score and key adverse factors) to the other.
   - **Confidentiality of Credit Score & Key Factors:** Credit scores and adverse key factors (§ 1681g(f)(1)(B)–(E)) reveal sensitive underlying credit history (e.g., delinquency, high balances, bankruptcy). Disclosing Consumer A’s score and factors to Consumer B via a combined email or shared dashboard constitutes an impermissible disclosure of Consumer A's consumer report data without consent (§ 1681b(a)(2)).

2. **ECOA / Regulation B vs. FCRA Disclosure Distinction**
   - Under Regulation B, 12 CFR § 1002.9(f), if an application involves multiple applicants, an ECOA notification of action taken need only be given to one applicant (the primary applicant where readily apparent).
   - However, as recognized in CFPB Comment 9(b)(2)-9 (Official Interpretations to Reg B), ECOA reason disclosures and FCRA credit score disclosures are governed by distinct statutory requirements. The ECOA multiple-applicant rule **does not** relieve the lender of FCRA privacy boundaries or authorize disclosing both applicants' FCRA score disclosures in a single shared communication.

---

### Confirmed Authority vs. Legal Inferences

* **Confirmed Authority:**
  * FCRA mandates specific disclosures of a consumer’s credit score and key factors to *that consumer* when adverse action or certain risk-based pricing decisions are made (15 U.S.C. § 1681m(a)(2); § 1681g(f)).
  * 12 CFR § 1002.9(f) permits sending a single adverse action notice under ECOA to the primary applicant, but Official Interpretation 9(b)(2)-9 confirms FCRA disclosures remain independent obligations.
  * 15 U.S.C. § 1681b prohibits furnishing/disclosing consumer reports absent a permissible purpose or consumer instruction.
* **Inference / Unresolved Operational Facts:**
  * *Assumption:* It is assumed this is an unsecured or general consumer credit context (as opposed to a mortgage loan under 15 U.S.C. § 1681g(g), though separate disclosures are standard best practice there as well).
  * *Unresolved Fact:* Whether each joint applicant provided an individual verified email address or individual authentication credentials for the portal.

---

### Concrete Next Steps

1. **Product & UX Changes:**
   * **Segment Shared Dashboard:** Partition the digital portal so that each applicant must log in under individual credentials and can view only their own individual credit score, score model range, date, and key factors.
   * **Individualized Communications:** Split out all automated emails or PDF delivery. Deliver Consumer A’s score disclosure strictly to Consumer A’s verified contact address, and Consumer B’s to Consumer B’s address.
   * **Default Fallback:** If the platform cannot currently segregate authenticated views on the joint dashboard, suppress the display of scores and key factors on the shared dashboard entirely and deliver them via individualized, encrypted notices or separate secure inboxes.

2. **Notices & Templates:**
   * If issuing adverse action or risk-based pricing notices, ensure the notice generation pipeline produces two separate customized letters/notices containing each applicant's respective FCRA credit score box (§ 1681m(a)(2)), rather than a single combined notice displaying both scores.

3. **Legal Review:**
   * Review the application terms and privacy consents to confirm whether the business wants to build an affirmative, explicit opt-in for joint applicants to share scores in future UX releases, or if maintaining strict architectural separation remains the preferred long-term privacy posture.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice or substitute for counsel's independent review.)*