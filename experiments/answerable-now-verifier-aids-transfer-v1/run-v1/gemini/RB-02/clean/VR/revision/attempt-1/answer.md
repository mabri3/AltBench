### Legal Assessment & Action Plan

#### 1. Unused Bureau Stage
* **Conclusion:** **No.** You are not required to run the unused credit bureau stage.
* **Authority:** Under Regulation B, when an application fails a substantive evaluation stage, the creditor may deny the application based on the sufficient data already evaluated without proceeding to downstream stages (see 12 C.F.R. pt. 1002, Supp. I, cmt. 9(a)(1)-4 & cmt. 9(b)(2)-7).

#### 2. Regulation B Notice Reasons
* **Required Reasons:** Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2), the statement of specific reasons must disclose the principal factor(s) actually considered or scored:
  1. **Recurring negative month-end balances** (e.g., "Recurring negative account balances").
  2. **Recent nonsufficient-funds (NSF) events** (e.g., "Recent nonsufficient funds (NSF) activity").
* **Customization:** Under Appendix C (Paragraphs 3 & 4), if standard checklist items do not describe the actual factors considered, the creditor should modify the checklist or add specific custom reasons. Under Comments 9(b)(2)-2 and 9(b)(2)-3, reasons must accurately describe the actual factors evaluated (though the creditor need not explain "how" or "why" the factor adversely affected the applicant).
* **Strict Guardrail:** Do not disclose reasons relating to downstream stages that were never executed, such as credit bureau history, inquiries, or credit scores (cmt. 9(b)(2)-4 & cmt. 9(b)(2)-7). Internal policy statements or score failure summaries are also insufficient (§ 1002.9(b)(2)).

#### 3. Product Recordkeeping
Under 12 C.F.R. § 1002.12(b)(1), retain the following records for at least **25 months** from the date the applicant is notified of the action taken:
* The application and all written or recorded information used in evaluating it (for computerized decisions, retaining the data actually entered and evaluated satisfies this requirement under Comment 12(b)-2).
* A copy of the written notification of action taken and statement of specific reasons (or electronic capability to regenerate all pertinent information in a timely manner under Comment 12(b)-1).
* Any written applicant text alleging a violation of the Act or Regulation B.

---

### Concrete Next Steps

* **Product / Engineering:**
  * Ensure the pipeline halts upon cash-flow failure, preventing subsequent API calls or bureau pulls.
  * Deliver written notice within **30 days** of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)).
  * Maintain system logs capturing the ingested cash-flow inputs, automated rule execution, and notice text for 25 months (§ 1002.12(b)(1)).
* **Notice Configuration:**
  * Draft specific reason labels mapping directly to the negative balance and NSF thresholds.
  * Include all mandatory disclosures: statement of action taken, creditor name and address, statutory ECOA notice (§ 1002.9(b)(1)), and the name/address of the appropriate federal enforcement agency (§ 1002.9(a)(2)).
* **Counsel Review:**
  * Review customized adverse action reason text against the cash-flow logic to ensure accuracy.
  * Confirm the correct federal administrative agency is designated in the ECOA notice.