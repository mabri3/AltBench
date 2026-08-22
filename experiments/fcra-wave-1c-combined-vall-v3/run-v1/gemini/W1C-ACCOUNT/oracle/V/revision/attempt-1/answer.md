**Product Decision & Immediate Action**
The product team must generate and send a combined Regulation B and FCRA adverse action notice within 30 days of yesterday's decision (29 days remaining).

**1. Regulation B (ECOA) Duties**
* **Adverse Action:** Reducing an existing credit line is an adverse action under 12 C.F.R. § 1002.2(c)(1)(ii). Exceptions for delinquency, default, or inactivity do not apply (§ 1002.2(c)(2)(ii)).
* **Timing:** Notice must be provided within 30 days after taking adverse action on an existing account (12 C.F.R. § 1002.9(a)(1)(iii)).
* **Content (12 C.F.R. § 1002.9(a)(2), (b)):** Must be in writing and contain:
  - Statement of action taken;
  - Name and address of the creditor;
  - ECOA anti-discrimination statement (§ 1002.9(b)(1)) and federal compliance agency contact information;
  - Either specific principal reasons (up to 4; § 1002.9(b)(2)) or notice of the right to request reasons within 60 days (including contact details of the office and the right to 30-day written confirmation of oral reasons; § 1002.9(a)(2)(ii)).

**2. FCRA § 615(a) Duties (15 U.S.C. § 1681m(a))**
Because the reduction was based on a consumer report and score (15 U.S.C. § 1681a(k)(1)(B)(iv)), the issuer must provide:
* Adverse action notice and CRA contact info (including toll-free telephone number if the CRA is nationwide; § 1681m(a)(3)(A));
* Statement that the CRA did not make the decision and cannot explain it (§ 1681m(a)(3)(B));
* Notice of rights to obtain a free report within 60 days and dispute report accuracy (§ 1681m(a)(4));
* Credit score disclosures (15 U.S.C. § 1681m(a)(2), § 1681g(f)(1)): actual numerical score received/used (not the 580 cut-off threshold), score date, score range, scoring entity/model, and up to 4 key adverse factors in order of importance (or 5 if credit inquiries is a factor; § 1681g(f)(2)(B), § 1681g(f)(9)).

**3. Separating ECOA Reasons from FCRA Score Factors**
Under 12 C.F.R. part 1002, Supp. I, Comment 9(b)(2)-9, disclosing FCRA credit score key factors or stating a credit report was obtained does *not* satisfy Regulation B's requirement to state the creditor's specific principal reasons. The product logic must maintain separate mappings.

**4. Regulation V Account-Review Pricing Rule**
* **Inapplicable:** 12 C.F.R. § 1022.72(d)(1) triggers only if an account review results in an APR increase. Here, APR did not change.
* **Exemption:** Providing an FCRA § 615(a) adverse action notice exempts the issuer from risk-based pricing notice requirements under 12 C.F.R. § 1022.74(b).

**5. Notice Combination & Product Next Steps**
* **Integration:** Combine both notices into a single integrated form (Regulation B Appendix C; Comment 9(b)(2)-9).
* **Data Fields:** Populate creditor name/address, actual credit score, bureau score factors, and distinct ECOA principal reasons.
* **Records & Delivery:** Deliver by mail or electronic delivery (verifying valid E-SIGN consent); log notice creation, delivery method, and timestamps in core records.
* **Focused Clarification:** What were the creditor's specific underwriting reasons for reducing the line beyond the score threshold drop?