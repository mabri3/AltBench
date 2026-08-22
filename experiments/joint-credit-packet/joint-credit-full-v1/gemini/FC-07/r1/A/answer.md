**Short Answer:** **No.** You should not place both consumers' credit scores and score factors into a single shared email or unsegmented shared dashboard without express, individualized authorization from each consumer. 

While joint applicants give the lender permissible purpose to evaluate their creditworthiness together, applying jointly does not constitute authorization for the lender to disclose one applicant’s private credit score and score factors to the other.

---

### Key Legal & Product Analysis

1. **Permissible Purpose vs. Cross-Applicant Disclosure (FCRA 15 U.S.C. § 1681b, § 1681m)**
   * **Confirmed Authority:** Under 15 U.S.C. § 1681b(a)(3)(A), a creditor has a permissible purpose to obtain and review consumer reports to evaluate a credit transaction involving joint applicants. If adverse action is taken (or risk-based pricing rules apply), 15 U.S.C. § 1681m(a)(2) requires disclosing the numerical credit score and key score factors (referenced in 15 U.S.C. § 1681g(f)) to the consumer.
   * **Application & Distinction:** The statutory duty to disclose credit scores and adverse key factors under FCRA § 1681m is specific to each individual consumer. FCRA does not contain a co-applicant disclosure exception that allows a creditor to share Consumer A's credit score and derogatory factors with Consumer B without Consumer A's written instruction/consent (15 U.S.C. § 1681b(a)(2)). Placing both scores in a shared email or co-accessible dashboard constitutes an unauthorized disclosure of private credit data between applicants.

2. **Interplay with ECOA / Regulation B (12 C.F.R. § 1002.9)**
   * **Confirmed Authority:** Under Regulation B § 1002.9(f), when an application involves multiple applicants, an ECOA adverse action notice need only be given to one applicant (the primary applicant, if readily apparent). 
   * **Distinction / Limit:** As noted in Regulation B Official Interpretation (Comment 9(b)(2)-9), ECOA requirements and FCRA disclosure requirements are distinct. While an ECOA statement of reasons for denial may be delivered to a primary applicant under § 1002.9(f), that ECOA provision does not override FCRA privacy rules or authorize commingling individual FCRA credit score disclosures.

---

### Concrete Next Steps

1. **Product & UX Changes:**
   * **Segment Dashboard Access:** Restrict credit score and score-factor displays so that each co-applicant can only view their own score information within authenticated, individual user sessions.
   * **Separate Email Communications:** Trigger separate, individualized emails to each applicant’s unique email address containing only that applicant’s score and key factors. If only a single joint email address is on file, suppress the credit scores and factors from the email and instruct users to log in individually to view their private disclosures.

2. **Notices & Delivery:**
   * Ensure any required adverse action or credit score disclosure notices are generated as separate, individualized documents for each borrower rather than a unified document showing both scores.

3. **In-House Counsel Review:**
   * Confirm whether product onboarding will implement technical separation (recommended) or evaluate adding explicit, affirmative consent/authorization in the joint application workflow for sharing score information between co-applicants.

*(Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice to an end user.)*