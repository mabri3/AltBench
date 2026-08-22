**Conclusion**
No. Under CFPB Regulation B, Applicant A completing an e-signature and Applicant B merely uploading income documents is **not sufficient evidence** of Applicant B’s intent to apply for joint credit.

---

### **1. Legal & Regulatory Analysis**

* **Contemporaneous Evidence of Joint Intent Required:**  
  Under **12 C.F.R. § 1002.7(d)(1)** and **Official Staff Commentary 7(d)(1)-3**, a person’s intent to be a joint applicant must be evidenced at the time of application. One applicant cannot unilaterally bind or assert the joint intent of another.
* **Distinct Mechanism from Document/Data Submission:**  
  Comment 7(d)(1)-3 explicitly mandates that the method used to establish joint intent must be **distinct** from affirming information accuracy or submitting financial documentation. Furthermore, § 1002.7(d)(1) expressly states that a creditor shall not deem the submission of joint financial statements or assets as an application for joint credit. Applicant B authenticating solely to upload income documents does not satisfy this standard.
* **FCRA & Permissible Purpose Risk (Inference / Associated Risk):**  
  Under **15 U.S.C. § 1681b(a)(3)(A) & § 1681b(f)**, accessing Applicant B’s consumer report requires a permissible purpose in connection with a credit transaction initiated by the consumer. Accessing B's consumer report or evaluating B's creditworthiness without B's own application/consent creates significant Fair Credit Reporting Act (FCRA) exposure.

---

### **2. Concrete Product & Engineering Next Steps**

1. **Implement an Affirmative Joint Intent Capture for Co-Applicants:**  
   Update the digital workflow so that when Applicant A designates Applicant B as a co-applicant:
   * The system sends an invitation/onboarding link directly to Applicant B.
   * Applicant B must authenticate, view the application, and actively execute a **distinct affirmation/checkbox or electronic signature specifically expressing their intent to apply for joint credit** before the credit decision is made.
2. **Gate Credit Pulls & Underwriting:**  
   Hard-block automated consumer report pulls and underwriting decisioning on Applicant B until B’s distinct joint intent affirmation and credit authorization are recorded in the audit trail.
3. **Audit Trail & Evidence Retention:**  
   Capture a timestamped electronic record (audit log) showing Applicant B’s specific affirmative declaration of joint intent, ensuring compliance with record retention requirements.

---

### **3. Notices & Action Items for Legal Review**

* **Adverse Action & Incomplete Applications:**  
  If Applicant B fails to affirm joint intent and upload required materials within the designated time, review the notice workflow under **12 C.F.R. § 1002.9(c)** (Notice of Incompleteness vs. denial for incompleteness under § 1002.9(a)(1)(ii)) to ensure notices are sent appropriately to the primary applicant (§ 1002.9(f)).
* **Counsel Review:**  
  Legal counsel should review the updated UI/UX wireframes, electronic consent copy, and audit trail specifications prior to deployment.

*(Note: This analysis is provided for internal product counsel and compliance evaluation and does not constitute formal legal advice to an end consumer.)*