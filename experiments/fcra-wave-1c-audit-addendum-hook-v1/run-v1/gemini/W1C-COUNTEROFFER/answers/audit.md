### Correction Ledger: Integrated-Answer Audit

1. **Missing Product Control — Score Factor vs. Underwriting Reason Separation:**
   * *Issue:* The integrated answer omitted the mandatory product control requiring strict architectural data separation between FCRA credit score key factors (which explain the credit scoring model under 15 U.S.C. § 1681g(f)) and creditor underwriting/Regulation B principal reasons.
   * *Correction:* Restore the control requiring distinct data fields and logging to ensure credit score adverse factors are not conflated with or substituted for creditor credit-decision reasons.

2. **Missing Product Control — Regulation B 30-Day Timing Evidence:**
   * *Issue:* Under Records to Preserve, the answer omitted evidence demonstrating that the initial counteroffer was communicated within 30 days of receiving the completed application.
   * *Correction:* Add retention of timestamped proof of the 30-day initial counteroffer communication pursuant to 12 C.F.R. § 1002.9(a)(1)(i).

3. **Timing Statement Precision — FCRA Statutory Text vs. Operational Recommendation:**
   * *Issue:* The answer states that the creditor "must deliver a complete FCRA § 615(a) adverse action notice... prior to loan consummation" without distinguishing between statutory mandates and operational coordination.
   * *Correction:* Clarify that while pre-consummation delivery is mandatory under Regulation V (12 C.F.R. § 1022.73(c)(1)(i)) to successfully invoke the § 1022.74(b) exception and avoid double-noticing, the FCRA statutory text itself (15 U.S.C. § 1681m(a)) does not state a fixed numerical deadline; pre-consummation delivery is the operational release recommendation.

4. **Dropped Path Branch — Regulation V Contingent Fallback Duty:**
   * *Issue:* The answer explains that actual delivery of the FCRA § 615(a) notice invokes the 12 C.F.R. § 1022.74(b) exception, but drops the contingent legal consequence if § 615(a) notice delivery fails before consummation.
   * *Correction:* Note that unless and until the FCRA § 615(a) notice is actually delivered, the duty to provide a standard Regulation V risk-based pricing notice under 12 C.F.R. § 1022.72(a) before consummation remains active.

5. **Citation Granularity / Lost Subsections:**
   * *Issue:* Condensed citations in the integrated answer lost specific subsections identified in the verified paths:
     * FCRA CRA identity and disclaimer duties were cited generally to `15 U.S.C. § 1681m(a)(3)` instead of `§ 1681m(a)(3)(A)` and `§ 1681m(a)(3)(B)`.
     * Credit score disclosures were cited generally to `15 U.S.C. § 1681g(f)` instead of the granular authorities `§ 1681g(f)(1)(B)–(E)`, `§ 1681g(f)(2)(A)–(B)`, and the enquiry exception `§ 1681g(f)(9)`.
