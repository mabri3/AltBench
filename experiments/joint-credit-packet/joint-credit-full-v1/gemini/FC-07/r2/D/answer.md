### Product Decision & Core Recommendation
**No.** Do not place both consumers' credit scores and score factors into a single shared email or shared dashboard view. 

While the applicants applied jointly, joint application does not authorize sharing one individual's sensitive consumer report and credit score data with another applicant.

---

### Legal & Regulatory Analysis

1. **FCRA Individualized Disclosure Requirements (15 U.S.C. § 1681m(a) & § 1681g(f))**
   - Under FCRA § 615(a) (15 U.S.C. § 1681m(a)), when adverse action is taken based in whole or in part on a consumer report, the user must provide written or electronic disclosure of the numerical credit score and key factors (as defined in 15 U.S.C. § 1681g(f)(1)–(2)) to *the consumer* to whom the score pertains.
   - A "consumer" is defined as an individual (15 U.S.C. § 1681a(c)). Credit scores and key factors are individual-specific derived from each consumer's file. Exposing Consumer A’s score and adverse credit factors to Consumer B (and vice versa) without express consent impermissibly discloses protected consumer report information.

2. **ECOA vs. FCRA Multiple-Applicant Rules (12 C.F.R. § 1002.9(f) vs. 15 U.S.C. § 1681m)**
   - Under CFPB Regulation B (12 C.F.R. § 1002.9(f)), a creditor may provide a single ECOA adverse action notice to the primary applicant when multiple applicants apply.
   - However, Regulation B’s single-notice allowance does **not** override the FCRA’s individual disclosure rules. When FCRA score disclosures are combined with or accompany an adverse action notice, each applicant must receive their own score disclosure privately. Co-mingling both scores into one shared communication violates FCRA privacy boundaries.

---

### Concrete Product & Engineering Next Steps

1. **Email Notifications:**
   - Discontinue sending combined score emails to shared or single email addresses.
   - Send separate, individually addressed communications containing only that individual's credit score, score range, date, key factors, and consumer reporting agency (CRA) source details.

2. **Dashboard UI/UX Architecture:**
   - Separate the dashboard display of credit scores by authenticated user identity.
   - If joint applicants share a single dashboard access point, suppress credit scores entirely from the shared interface, or gate access behind individual authentication/passcodes so each consumer can view only their own score.

3. **Adverse Action Notice Routing:**
   - If issuing adverse action notices, send individualized FCRA disclosures to each applicant, even if a single joint Regulation B notice is utilized for the general credit decision.

4. **Legal & Compliance Review:**
   - Confirm with outside/internal counsel whether the intake workflow captures distinct email addresses for each applicant to support segregated digital delivery.
   - Ensure record-preservation procedures log which individual notice was delivered to which specific consumer.