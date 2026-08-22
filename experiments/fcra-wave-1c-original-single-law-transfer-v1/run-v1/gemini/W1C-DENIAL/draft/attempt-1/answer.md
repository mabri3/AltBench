### Legal & Notice Requirements

**1. Required Notices**
* **Equal Credit Opportunity Act (Regulation B):** Adverse Action Notice disclosing the action taken, creditor identity, ECOA anti-discrimination notice, applicable federal supervisory agency contact, and the specific principal reasons for denial (or notice of the right to receive reasons).
* **Fair Credit Reporting Act (FCRA § 615(a)):** 
  * Notice that an Experian consumer report was used in the decision;
  * Experian’s name, address, and toll-free telephone number;
  * A statement that Experian did not make the lending decision and cannot provide reasons for the denial;
  * Notice of the consumer's right to obtain a free copy of the report from Experian within 60 days and the right to dispute the accuracy or completeness of the report.
* **FCRA Credit Score Disclosure (§ 615(a)(2)):** Because an Experian credit score was used in taking adverse action, the notice must disclose:
  * The numerical credit score;
  * The score range/scale;
  * The date the score was created;
  * The credit score source/model (Experian); and
  * The key factors that adversely affected the score (disclosing the top 4 factors, plus the number of inquiries as the 5th factor, since inquiries was a factor).

---

**2. Timing & Deadlines**
* **Due Date:** Under Regulation B, the notice must be sent within **30 days after receiving a completed application** (application completed July 1, making the final deadline **July 31**; also meets the 30-day window from the July 10 decision date).

---

**3. Separation of Denial Reasons vs. Score Key Factors**
* **Do Not Conflate:** 
  * **Reg B Principal Denial Reasons:** Must state the creditor's *actual* decision reasons (here: internal deposit history / 4 overdrafts in six months, and verified DTI of 48%).
  * **FCRA Credit Score Key Factors:** Must list the proprietary key factors provided by Experian for why the numerical score was lower than optimal (plus inquiries as the 5th factor).
* **Presentation:** They must be presented in distinct sections to avoid misleading the applicant about why the application was actually declined versus how the credit score was derived.

---

**4. Combined Document**
* **Yes:** Reg B and FCRA adverse action disclosures may be combined into a single document (e.g., adapting CFPB Regulation B Model Form C-1 / C-3).

---

**5. Product & Engineering Pre-Release Checklist**
* **Logging & Retention:** Retain all application records, credit reports, scoring inputs, and a copy of the exact adverse action notice generated for at least **25 months** (Regulation B record retention requirement for consumer credit).
* **Data Integrity Checks:** Validate that the automated notice engine populates the actual denial reasons (DTI and deposit overdrafts) in the Reg B section and the Experian score attributes (including the 5th inquiry factor) in the FCRA credit score section without cross-contamination.
* **Delivery & Proof of Transmission:** Ensure delivery tracking is in place (e.g., E-SIGN-compliant electronic delivery if consented, or physical mail tracking logs) confirming dispatch on or before July 31.

*(Note: This response is a draft prepared for internal counsel review and verification, based on the provided facts without external legal source attachments.)*