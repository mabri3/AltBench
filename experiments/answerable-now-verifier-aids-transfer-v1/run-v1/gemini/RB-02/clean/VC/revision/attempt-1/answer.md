### Legal Assessment & Action Plan

#### 1. Unused Credit Bureau Stage
* **Conclusion:** **No.** You are not required to run the unused credit bureau stage.
* **Authority & Analysis:** Under 12 C.F.R. § 1002.2(f) (Comment 2(f)-1) and § 1002.9, a creditor has the latitude to establish its own application procedures and evaluate criteria sequentially. When an application fails an automated gating stage, the creditor may deny the application immediately based on that failure; it is not required to pull unused third-party reports or execute subsequent stages to manufacture additional reasons (see § 1002.9(b)(2), Comment 9(b)(2)-7).

---

#### 2. Regulation B Notice Reasons
* **Required Reasons:** Under 12 C.F.R. § 1002.9(a)(2)(i) and § 1002.9(b)(2), the adverse action notice must state the specific principal reasons for the denial. The reasons must accurately describe the factors actually considered and scored in the component that failed (Comments 9(b)(2)-2, 9(b)(2)-4, 9(b)(2)-7):
  1. **Recurring negative month-end balances** (e.g., "Recurring negative month-end account balances").
  2. **Recent nonsufficient-funds (NSF) events** (e.g., "Recent nonsufficient-funds (NSF) or overdraft transactions").
* **Guardrails:**
  * Do **not** cite factors from unreached downstream stages (such as credit score or credit bureau history) or passed upstream stages (such as fraud checks).
  * If adapting sample forms from Appendix C (such as Form C-1 or C-2), modify the checklist or specify "Other" with accurate descriptions rather than selecting an inaccurate closest-match placeholder (Appendix C, Comment 4).

---

#### 3. Product & Record Retention Requirements
Under 12 C.F.R. § 1002.12(b)(1) and Official Interpretation 12(b)-2, for at least **25 months** following the date notification of action taken is sent, the product must retain:
* All application information and recorded data items actually entered into and evaluated by the automated system.
* A copy of the written notification of action taken and statement of specific reasons (or maintain computerized data capable of timely regeneration under Comment 12(b)-1).
* Any written applicant statement alleging a violation of the Act or Regulation B (§ 1002.12(b)(1)(iii)).

---

### Concrete Next Steps

* **Product / Engineering:**
  * Ensure the automated workflow halts upon cash-flow failure without triggering downstream credit bureau API requests.
  * Deliver the adverse action notice within **30 days** of receiving the completed application (12 C.F.R. § 1002.9(a)(1)(i)).
  * Store system input snapshots, cash-flow failure triggers, and generated notices for the mandatory 25-month retention period.
* **Notice Content:**
  * Populate the notice with the two specific cash-flow reasons, the creditor's name and address, the statutory ECOA notice (§ 1002.9(b)(1)), and the appropriate Federal enforcement agency contact info (§ 1002.9(a)(2)).
* **Counsel Review:**
  * Review the customer-facing reason-code copy to confirm it accurately characterizes the cash-flow logic.
  * Verify the correct Federal regulatory enforcement agency is identified.

*(Prepared for internal product counsel review; not legal advice to an end user.)*