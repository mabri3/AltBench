No. You must provide separate, individualized disclosures for each applicant. A shared email or dashboard displaying both applicants’ credit scores and score factors violates explicit regulatory segregation rules.

**Material Legal Issues & Authority**
- **12 C.F.R. § 1022.75(c) (Multiple Consumers):** Requires a separate notice for each consumer in a joint transaction. Each notice containing a credit score must include only that consumer’s score(s) and key factors. A shared view displaying both applicants’ scores is prohibited.
- **FCRA § 1681m(a)(2):** If a credit score was used in the decision, the required notice must include the specific consumer’s numerical score, range, key factors, score date, and provider. Merging scores violates the individualized disclosure mandate.
- **Regulation B § 1002.9(f):** Permits ECOA notification to one applicant (typically primary), but this does not override FCRA or Regulation V requirements for individual score disclosures, nor does it authorize sharing one applicant’s report data with the other without separate consent.
- **Permissible Purpose Certification:** FCRA § 1681b(f) requires a certified permissible purpose for each consumer report obtained. Verify that each report pull was tied to a specific consumer and a § 1681b(a)(3)(A) credit-transaction purpose before distribution.
- **Electronic Delivery Consents:** Sending these notices via email or dashboard requires affirmative consumer consent under 15 U.S.C. § 7001(c). Prior to deploying electronic disclosures, confirm your consent capture workflow meets disclosure, hardware/software specification, and confirmation requirements.

**Concrete Next Steps & Safeguards**
1. **Product/Engineering:** Immediately enforce data-scoping on the dashboard. Implement account-based or role-based access controls so each consumer’s session renders only their own file, score, and key factors. Remove or mask any joint-score modules.
2. **Notices & Delivery:** Issue separate email/dashboard views per consumer. Each communication must list only the recipient’s numerical score, score range, key factors (max 4, or 5 if inquiries themselves are a factor), score date, and reporting agency. Verify 15 U.S.C. § 7001(c) consent records exist for electronic delivery.
3. **Lawyer Review/Record Preservation:** 
   - Audit dashboard access-control logic and data-visibility settings against § 1022.75(c) and § 1681m(a).
   - Verify joint-application intent was established contemporaneously and is documented (distinct from mere information-accuracy confirmation) per Reg B § 1002.7(d)(1) commentary.
   - Preserve delivery receipts, consent logs, and system audit trails proving individualized notice and regulatory compliance.

**Focused Clarification for Product Counsel:**
Is this joint application triggering a risk-based pricing notice under 12 C.F.R. § 1022.72(a) or an adverse-action notice under FCRA § 1681m(a)/Regulation B § 1002.9(a)? The segregation mandate remains identical, but confirming the exact trigger will allow engineering to deploy the correct notice content templates and timing workflows.

(Internal product guidance based on supplied authority; not a substitute for counsel’s final review.)