### Conclusion & Product Decision
**No.** You must not place both consumers' credit scores and score factors into a single shared email or shared dashboard. 

While applying jointly gives the lender a permissible purpose under FCRA § 604 (15 U.S.C. § 1681b(a)(3)(A)) to obtain credit reports for each consumer to evaluate the joint transaction, joint application does not authorize disclosing one consumer’s credit score, key factors, or consumer report data to the other co-applicant.

---

### Key Legal & Regulatory Issues

1. **Individual Nature of FCRA Disclosures (15 U.S.C. §§ 1681g(f), 1681m)**
   - Credit scores and key factors are individual-specific consumer report data. Under FCRA § 615 (15 U.S.C. § 1681m(a)(2)), required score disclosures must be provided to the specific consumer whose score was used.
   - Placing Consumer A’s score and adverse factors in a communication accessible to Consumer B discloses Consumer A's confidential credit file information to a third party without statutory authority or express written consent.

2. **Distinction Between Regulation B and FCRA Rules**
   - **Regulation B (§ 1002.9(f)):** Permits delivering an ECOA adverse action notice to only one applicant if multiple consumers apply jointly (to the primary applicant if readily apparent).
   - **FCRA (§ 1681m):** Requires personalized disclosures to *each* consumer against whom adverse action is taken based on their consumer report. Regulation B's single-notice rule for multiple applicants cannot be used to combine or cross-disclose FCRA credit scores.

---

### Concrete Product & Engineering Next Steps

1. **Separate Email Deliveries:**
   - Deliver credit score and key factor disclosures via separate, individual emails sent directly to each consumer's respective, verified email address.
   - Never send a single email with both scores to a shared or co-applicant address.

2. **Dashboard Permissions & Data Segmentation:**
   - Segment dashboard views by authenticated user identity. Even if an application is joint, Consumer A should only be able to view Consumer A's score, score range, date, provider, and key factors.
   - Restrict Consumer B's view exclusively to Consumer B's own credit information.

3. **Required Disclosure Content Check (15 U.S.C. § 1681g(f)(1)):**
   - Ensure each individual disclosure contains:
     - The consumer's specific numerical credit score.
     - The range of possible scores under the model used.
     - Up to 4 key factors that adversely affected the score (or up to 5 if inquiries were a key factor).
     - The date the score was created.
     - The name of the entity that provided the score or file.

4. **Next Steps for Counsel Review:**
   - Review electronic disclosure workflows for compliance with applicable electronic delivery and consent standards.
   - Validate that notice generation pipelines strictly isolate co-applicant report payloads before dispatch.