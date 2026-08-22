**Direct Answer**
No. You should not display or send both consumers' credit scores and score factors in a single shared email or on a dashboard accessible to both co-applicants.

---

### Key Legal & Regulatory Issues

1. **Individual Nature of FCRA Score Disclosures (15 U.S.C. §§ 1681m(a), 1681g(f))**
   * Under the Fair Credit Reporting Act (FCRA), credit score disclosures (including the numerical score, range, date, scoring agency, and up to 4–5 key adverse factors) pertain strictly to the individual consumer whose consumer report was evaluated.
   * Disclosing Consumer A’s credit score and adverse key factors to Consumer B reveals confidential consumer report information about Consumer A without a permissible purpose or consent.

2. **No Implied Consent from Joint Application (15 U.S.C. § 1681b)**
   * Applying jointly establishes intent to apply for shared credit under Regulation B (§ 1002.7(d)), but it does **not** constitute authorization or written instruction under FCRA § 1681b(a)(2) for each consumer to view the other's credit score or consumer-report-derived factors.

3. **Interplay with Regulation B Notice Rules (12 C.F.R. § 1002.9(f))**
   * While Regulation B § 1002.9(f) allows a creditor to send a single adverse action notice to the primary applicant when multiple applicants apply, this rule applies to the ECOA statement of action and reasons. It does not override individual FCRA privacy protections or allow commingling individual credit scores and score factors across consumers.

---

### Concrete Product & Engineering Recommendations

* **Bifurcate Email Notifications:** Send separate, individually addressed communications containing each applicant's own credit score disclosure directly to their respective verified email address.
* **Partition Dashboard Access:** Restrict the in-app or web dashboard display so that authenticated users can only view their own credit score and associated key factors, rather than a combined view on a shared account page.
* **Clean Joint Notices:** If a single joint adverse action notice is issued under Regulation B § 1002.9(f), do not include individual credit score disclosures on the joint notice; instead, issue separate standalone FCRA score disclosure notices to each individual applicant.

---

### Next Steps for Product Counsel Review

1. **Confirm Triggering Event:** Verify whether the disclosure is triggered by an adverse action (FCRA § 1681m(a)), a risk-based pricing notice, or an early mortgage credit score disclosure (FCRA § 1681g(g)).
2. **Evaluate Consent Flows:** If the product team specifically seeks to provide a shared dashboard experience, assess whether clear, affirmative written consent under FCRA § 1681b(a)(2) can be integrated into the onboarding flow, balanced against privacy risk.
3. **Template & Delivery Audit:** Review transactional email templates and user authentication architecture to ensure strict separation of consumer report data across co-applicants.

*(Note: This analysis is provided for internal counseling purposes and does not constitute formal legal advice to an end user.)*