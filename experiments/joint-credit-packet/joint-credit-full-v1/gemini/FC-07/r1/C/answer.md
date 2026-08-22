### Direct Answer
**No.** You may not disclose both consumers' credit scores and key score factors in a single shared email or unsegregated shared dashboard. Each consumer's credit score and associated score factors must be delivered separately and kept confidential to that individual.

---

### Key Legal & Regulatory Analysis

1. **FCRA Individualized Disclosure Requirements (15 U.S.C. §§ 1681m(a), 1681g(f))**
   - Under FCRA § 615(a) (15 U.S.C. § 1681m(a)), when adverse action is taken based in whole or in part on information in a consumer report, the user must provide written or electronic disclosure of the numerical credit score and the key factors adversely affecting that score (as defined in 15 U.S.C. § 1681g(f)(1)–(2)) to **the consumer** whose report was used.
   - Disclosing Consumer A's credit score and adverse key factors to Consumer B (or co-mingling them in a joint document) reveals private consumer report information about Consumer A to a third party without statutory authority or authorization.

2. **Permissible Purpose Limits & Lack of Cross-Disclosure Consent (15 U.S.C. § 1681b)**
   - Applying jointly gives the creditor a permissible purpose under 15 U.S.C. § 1681b(a)(3)(A) to obtain and evaluate consumer reports for both applicants in connection with the joint credit transaction.
   - However, a joint application is **not** written consent under 15 U.S.C. § 1681b(a)(2) authorizing the creditor or consumer reporting agency to disclose one applicant’s private credit score, score factors, or consumer report data to the other applicant.

3. **Regulation B Multiple-Applicant Rule Does Not Satisfy FCRA (12 C.F.R. § 1002.9(f) vs. FCRA)**
   - Under Regulation B § 1002.9(f), an Equal Credit Opportunity Act (ECOA) notice of action taken need only be given to one applicant if there are multiple applicants (provided it is given to the primary applicant if readily apparent).
   - This Regulation B rule applies **only** to ECOA notices. It does **not** relieve a creditor of its independent FCRA obligations under 15 U.S.C. § 1681m(a). If adverse action is taken based on consumer reports of both applicants, each applicant must receive their own FCRA disclosures containing only their own credit score and factors.

4. **Joint-Credit Intent Verification (12 C.F.R. § 1002.7(d)(1) & Comment 7(d)(1)-3)**
   - To treat the application as joint credit and justify pulling reports on both consumers under § 1681b(a)(3)(A), the creditor must ensure that contemporaneous intent to apply jointly was evidenced at the time of application. 
   - Under Official Interpretation 7(d)(1)-3, this intent must be established via a method distinct from affirming the accuracy of financial information (e.g., signatures on a joint financial statement affirming veracity do not establish joint credit intent).

---

### Concrete Product & Operational Next Steps

1. **Email Communications**:
   - Discontinue any shared emails containing joint or co-mingled credit scores/factors.
   - Route adverse action and credit score disclosures to each consumer’s individual, verified email address in separate messages containing only that consumer's score, range, key factors, scoring entity, and date (15 U.S.C. § 1681g(f)(1)).

2. **Dashboard / Portal Architecture**:
   - Reconfigure the dashboard UI to segregate credit reporting information behind individual user authentications.
   - Ensure that when Consumer A logs in, they only see Consumer A's credit score and adverse factors; Consumer B must only see Consumer B's data when logged in.

3. **Notice Content & Record Retention**:
   - Verify that all adverse action notices contain both the required ECOA disclosures (§ 1002.9(a)(2), (b)(1)) and the complete FCRA disclosures (§ 1681m(a)).
   - Maintain audit logs demonstrating separate transmission and delivery of required notices to each applicant in compliance with 12 C.F.R. § 1002.12.

4. **Counsel Review**:
   - Have in-house legal counsel review the updated email templates, dashboard access controls, and electronic delivery consent workflows (including E-SIGN compliance if notices are provided electronically).