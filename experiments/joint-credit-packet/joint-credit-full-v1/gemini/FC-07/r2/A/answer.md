**Conclusion & Direct Answer**
**No.** You should not place both consumers' credit scores and key score factors in a single shared email or shared dashboard accessible by both applicants. Applying jointly for credit does not constitute authorization under the Fair Credit Reporting Act (FCRA) for a creditor to cross-disclose one applicant's credit score, score factors, or consumer report information to the other.

---

### 1. Legal Analysis & Regulatory Tension

* **FCRA Individual Privacy & Disclosure Rules (15 U.S.C. §§ 1681b, 1681g(f), 1681m(a)):**
  * Credit scores and key score factors are derived from consumer reports. Under the FCRA, a creditor has a permissible purpose to pull and evaluate a consumer’s report in connection with a credit transaction (§ 1681b(a)(3)(A)), but that permissible purpose does **not** authorize the creditor to disclose that consumer’s confidential credit information to a third party (including a joint applicant or spouse) absent express written consent.
  * When adverse action is taken or risk-based pricing disclosures are triggered under FCRA § 615(a) (15 U.S.C. § 1681m(a)), the requirement to disclose the numerical credit score and key factors (§ 1681g(f)(1)) applies individually to the consumer whose report was used. Cross-disclosing both scores in one communication exposes each co-applicant’s credit profile to the other without legal authorization.

* **Contrast with ECOA / Regulation B (12 C.F.R. § 1002.9):**
  * Under CFPB Regulation B § 1002.9(f), when an application involves multiple applicants, an ECOA notification of action taken need only be given to one applicant (the primary applicant if readily apparent).
  * However, as noted in Official Commentary to § 1002.9(b)(2) (Comment 9, *Combined ECOA-FCRA disclosures*), satisfying ECOA notification rules does not override or satisfy FCRA disclosure restrictions. Even if a single joint adverse action letter is permissible under ECOA, FCRA credit score disclosures must remain individualized.

---

### 2. Product & Operational Next Steps

1. **Dashboard Architecture (Role-Based / Authenticated Views):**
   * **Individualized Display:** Configure the dashboard so that upon authentication, each joint applicant can only view their own credit score and associated key score factors.
   * **Do Not Co-Mingle:** Suppress co-applicant credit score data from any shared/joint dashboard overview unless separate, explicit written authorization is obtained.

2. **Email & Electronic Communications:**
   * **Separate Dispatches:** Send separate emails to each applicant’s verified, individual email address containing only their specific credit score, score factors, and CRA contact details.
   * If a single joint email address was provided on the application, suppress granular credit scores and factor disclosures from email entirely, and direct each user to log in to their authenticated, individualized dashboard view.

3. **Adverse Action & Notice Generation:**
   * Ensure the notice generation engine produces two distinct adverse action / credit score disclosure notices—one for Consumer A and one for Consumer B—each containing only their respective credit score, score range, CRA information, and up to 4–5 key adverse factors.

4. **Optional Consent Workflow:**
   * If product requirements strongly favor a unified joint dashboard showing both scores, implement an explicit, clear, and affirmative opt-in mechanism where each applicant individually signs/consents to sharing their credit score and report details with the co-applicant.

---

### 3. Counsel Review & Next Steps
* Have product counsel review the transactional email templates and authentication/dashboard mockups to ensure strict data segregation between primary and secondary applicants.
* Review the application intake flow to confirm whether separate email addresses and individual consent mechanisms are captured at onboarding.