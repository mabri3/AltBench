### Legal Assessment & Action Plan for In-House Counsel

#### 1. Running the Unused Bureau Stage
* **Conclusion:** **No.** The product is not required to run the unused credit bureau stage.
* **Authority & Analysis:** Under Regulation B (12 C.F.R. § 1002.9 and Official Staff Commentary), when a creditor utilizes a sequential or tiered automated evaluation process, an application may be denied as soon as it fails a substantive underwriting stage. The creditor is not obligated to proceed to subsequent stages (such as pulling credit bureau reports or credit scores) once an adverse action decision has been made based on failed threshold criteria.

#### 2. Adverse Action Notice Reasons
* **Required Disclosures:** Under 12 C.F.R. § 1002.9(a)(2) and (b)(2), the adverse action notice must state the specific principal reason(s) for the denial. Because the application was rejected at the cash-flow stage, the notice must disclose only the factors actually evaluated and relied upon:
  1. **Recurring negative month-end balances** (e.g., "Recurring negative balance history" or "Insufficient account balance levels").
  2. **Recent nonsufficient-funds (NSF) events** (e.g., "Recent nonsufficient funds (NSF) or overdraft activity").
* **Guardrail:** Do not include reasons or placeholders relating to unreached stages (e.g., credit score, bureau inquiries, or debt-to-income). Reasons must accurately reflect the specific automated rules that caused the denial.

#### 3. Product & Recordkeeping Requirements
Under 12 C.F.R. § 1002.12(b), the product must retain for at least **25 months** from the date of notifying the applicant:
* The completed application and all raw financial/banking data ingested.
* Automated decision engine logs capturing the input snapshot, rule evaluation, timestamp, and triggered denial codes.
* A copy of the written or electronic Adverse Action Notice delivered, along with proof and date of delivery.

---

### Concrete Next Steps

* **Product / Engineering:**
  * Verify that automated pipeline gating halts downstream API calls, preventing unnecessary bureau inquiries or consumer report generation.
  * Ensure the notification subsystem transmits the adverse action notice within **30 days** of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)).
  * Ensure audit logging captures the deterministic decision path and stores records in compliance with the 25-month retention requirement.

* **Notice Implementation:**
  * Map the cash-flow failure codes directly to plain-language, specific reason text on the adverse action template.
  * Verify inclusion of mandatory statutory disclosures, including the ECOA notice and regulatory agency contact information.

* **Counsel Review:**
  * Review reason-code mapping to confirm the customer-facing descriptions accurately characterize the cash-flow algorithms.
  * Confirm that electronic notice delivery complies with ESIGN requirements if notices are delivered purely by electronic means.

*(Prepared for internal product counsel review; does not constitute legal advice to an end user.)*