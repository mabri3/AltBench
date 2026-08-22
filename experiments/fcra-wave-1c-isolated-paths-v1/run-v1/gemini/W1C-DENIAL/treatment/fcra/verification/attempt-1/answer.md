# FCRA Independent Legal-Path Analysis

### 1. Result
The creditor is required under FCRA § 615(a) (15 U.S.C. § 1681m(a)) to provide an adverse action notice containing consumer reporting agency (CRA) disclosures, consumer rights disclosures, and a credit score disclosure block. Permissible purpose to obtain and use the consumer report was established under 15 U.S.C. § 1681b(a)(3)(A). Because the number of enquiries was returned as the fifth key score factor, all five key factors must be disclosed in the credit score block under 15 U.S.C. § 1681g(f)(9).

---

### 2. Controlling Facts
* **Transaction & Application:** Completed application for an unsecured, closed-end personal loan received on July 1; denial decision reached on July 10. Single applicant, no residential collateral, no notice sent to date.
* **Report & Score Usage:** The creditor obtained and used an Experian consumer report and one numerical Experian credit score in the denial decision.
* **Reasons & Factors:** The creditor's actual principal denial reasons were internal deposit-account overdrafts (4 overdrafts in 6 months) and a verified debt-to-income (DTI) ratio of 48%. The score key factors differed from the principal denial reasons, and "number of enquiries" was returned as the 5th key score factor.

---

### 3. Legal Trigger
* **Permissible Purpose Trigger:** Under **15 U.S.C. § 1681b(a)(3)(A)** (subject to the chapeau of **15 U.S.C. § 1681b(a)**), a CRA may furnish a report to a person intending to use the information in connection with a credit transaction involving the consumer and involving the extension of credit to the consumer.
* **Adverse Action Trigger:** Under **15 U.S.C. § 1681a(k)(1)(A)** and **§ 1681a(k)(1)(B)(iv)**, a credit denial is an adverse action. Because the adverse action was based in whole or in part on information contained in a consumer report and involved the use of a numerical credit score, notice duties under **15 U.S.C. § 1681m(a)** are triggered.

---

### 4. Required Action and Timing
* **Required Action:** Provide oral, written, or electronic notice of adverse action to the consumer, with written or electronic disclosure required for the credit score elements (**15 U.S.C. § 1681m(a)(1)-(2)**).
* **Timing:** The selected FCRA statutory text (**15 U.S.C. § 1681m(a)**) establishes the mandatory duty to provide notice upon taking adverse action but contains no specific numerical calendar deadline (e.g., number of days). (See Boundary Issues for Regulation B handoff).

---

### 5. Required Notice Content
1. **Adverse Action Statement:** Notice that adverse action was taken (**15 U.S.C. § 1681m(a)(1)**).
2. **CRA Identification:** Name, address, and telephone number (including a toll-free telephone number if the CRA compiles and maintains files on a nationwide basis) of Experian (**15 U.S.C. § 1681m(a)(3)(A)**).
3. **CRA Disclaimers:** A statement that Experian did not make the decision to take adverse action and is unable to provide the consumer the specific reasons why the adverse action was taken (**15 U.S.C. § 1681m(a)(3)(B)**).
4. **Consumer Rights:**
   * Right to obtain a free copy of the consumer report from Experian under 15 U.S.C. § 1681j within a 60-day period (**15 U.S.C. § 1681m(a)(4)(A)**).
   * Right to dispute with Experian the accuracy or completeness of any information in the report under 15 U.S.C. § 1681i (**15 U.S.C. § 1681m(a)(4)(B)**).
5. **Credit Score Disclosure Block (Written or Electronic):**
   * The numerical credit score used (**15 U.S.C. § 1681m(a)(2)(A)**, **§ 1681g(f)(2)(A)**).
   * The range of possible credit scores under the model used (**15 U.S.C. § 1681g(f)(1)(B)**).
   * Date on which the credit score was created (**15 U.S.C. § 1681g(f)(1)(D)**).
   * Name of the person or entity providing the credit score or credit file upon which the score was created (Experian) (**15 U.S.C. § 1681g(f)(1)(E)**).
   * Key factors: Ranked list of all key factors adversely affecting the score (**15 U.S.C. § 1681g(f)(2)(B)**). While capped at 4 factors generally (**15 U.S.C. § 1681g(f)(1)(C)**), because enquiries was the 5th factor, **15 U.S.C. § 1681g(f)(9)** requires enquiries to be included without regard to the 4-factor limit (total of 5 key score factors disclosed in order of importance).

---

### 6. Separation of Denial Reasons vs. Score Factors
* **Score Factors:** Defined as elements or reasons adversely affecting the numerical credit score in the scoring model listed in order of importance (**15 U.S.C. § 1681g(f)(2)(B)**). They are not the creditor's underwriting reasons.
* **Separation Requirement:** Score factors must appear in a distinct, labeled credit score disclosure field. The product team must not substitute score factors for the creditor's actual underwriting principal reasons (deposit overdrafts and DTI) or conflate the two concepts.

---

### 7. Records and Product Controls (Pre-Release Checklist)
* **Permissible Purpose Logging:** Log the permissible purpose code (credit extension), consumer ID, application ID, timestamp, and requesting system prior to bureau access (**15 U.S.C. § 1681b(a)(3)(A)**).
* **Bureau & Decision Payload:** Store the raw bureau response, numerical score used, score model range, score creation date, and provider-ranked factors in exact order.
* **Field Architecture:** Maintain separate, isolated schema fields for actual principal decision reasons versus credit score key factors.
* **Audit & Delivery Trail:** Preserve an immutable record of the rendered notice, delivery channel/method, and delivery timestamp.

---

### 8. Exact Authority Cited
* **15 U.S.C. § 1681a(k)(1)(A), (B)(iv)** (Adverse action definition)
* **15 U.S.C. § 1681b(a), (a)(3)(A)** (Permissible purpose for credit extension)
* **15 U.S.C. § 1681g(f)(1)(B)-(E), (f)(2)(A)-(B), (f)(9)** (Credit score disclosures, key factor definitions, enquiries 5th-factor rule)
* **15 U.S.C. § 1681m(a)(1)-(4)** (Adverse action notice duties and content)

---

### 9. Boundary Issues & Handoff Warnings
* **Notice Timing & Deadlines:** FCRA § 615(a) requires notice when adverse action is taken based in whole or in part on a report but does not set a specific numerical calendar deadline (e.g., 30 days). The final integration step must apply Regulation B (ECOA) timing rules for overall deadline compliance.
* **Single-Document Integration & ECOA Reasons:** FCRA authorizes the required FCRA disclosures but does not govern Regulation B principal reasons, anti-discrimination notices, or single-document combination rules. Final release requires loading the separate Regulation B path packet.