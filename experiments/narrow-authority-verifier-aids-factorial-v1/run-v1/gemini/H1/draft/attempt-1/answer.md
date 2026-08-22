### 1. Legal Status: Completed Application & Adverse Action
* **Completed Application:** Yes. Under Regulation B (12 CFR § 1002.2(f)), an inquiry becomes an application when a consumer requests a specific amount of credit ($12,000) and provides the information normally evaluated to make a credit decision (income, obligations, credit report authorization). UI disclaimers (e.g., "credit range," "not a formal application") are legally ineffective when the creditor evaluates the request against underwriting standards.
* **Adverse Action:** Yes. Under 12 CFR § 1002.2(c)(1)(i), a refusal to grant credit upon application constitutes an adverse action.

### 2. Required Notice & Timing
* **Notice Required (12 CFR § 1002.9):** A written Adverse Action Notice containing:
  1. A statement of action taken (credit denied).
  2. The creditor’s name and address.
  3. The standard ECOA non-discrimination statement and CFPB contact information.
  4. The specific principal reason(s) for the action taken (or notice of the applicant's right to receive the reasons upon request).
  5. *FCRA Notice:* Because a consumer report was obtained, provide FCRA § 615(a) disclosures (credit reporting agency identity, right to a free report, right to dispute accuracy, and credit score disclosure if a score was used).
* **Timing (12 CFR § 1002.9(a)(1)(i)):** The notice must be provided within **30 days** of receiving the completed application.

### 3. Stating the Denial Reason
* **Standard:** Under 12 CFR § 1002.9(b)(2), reasons must be specific and accurately reflect the principal factor(s). Vague explanations (e.g., "failed credit policy") are impermissible.
* **Approved Reason:** Use **"Length of employment"** or **"Insufficient time at current employment"** (consistent with Regulation B Model Form C-1).

### 4. Concrete Next Steps
* **Product & Engineering:**
  * Remove misleading "not a formal application" copy to prevent deceptive marketing / UDAAP claims.
  * Integrate an automated adverse action notice workflow triggered immediately upon system rejection.
* **Notice Generation:**
  * Configure standard Regulation B (Model Form C-1) and FCRA-compliant notice templates.
  * Map decision-engine rejection codes directly to compliant ECOA reason descriptions.
* **Counsel Review:**
  * Confirm that electronic notice delivery meets E-SIGN Act consent requirements.
  * Review all prequalification/credit-range flows across products to ensure regulatory alignment.