### Product Decision
* **Rule 1 (Overdrafts): Approved for launch.**
* **Rule 2 (30% Discount on Part-Time / Gig Income): Do not launch as proposed.**
* **Rule 3 (Exclusion of Unemployment & SSDI): Do not launch as proposed.**

---

### Controlling Regulation B Requirements & Required Underwriting Changes

1. **Rule 1 (Overdraft Rule — Permissible):**
   * *Authority:* Under 12 C.F.R. § 1002.6(a) and § 1002.2(y), a creditor may consider any pertinent element of creditworthiness that has a demonstrable relationship to repayment capacity, provided it is not used to discriminate on a prohibited basis. 
   * *Underwriting Changes:* None required. The rule is applied uniformly and has a documented relationship to repayment. 
   * *Prudent Control:* Confirm that cash-flow thresholds are not designed or applied as intentional proxies for protected characteristics.

2. **Rule 2 (Part-Time / Gig Income Discount — Impermissible as Proposed):**
   * *Authority:* 12 C.F.R. § 1002.6(b)(5) expressly bars discounting or excluding income solely because it is derived from part-time employment. Official Interpretation Comments 6(b)(5)-1 and 6(b)(5)-3.ii prohibit blanket discounts based on group statistics or income category and require individualized evaluation of actual circumstances.
   * *Underwriting Changes:* Remove the blanket 30% discount. Underwriting may only evaluate gig and part-time income based on the applicant's actual earnings history, verified amount, and probable continuance.

3. **Rule 3 (Exclusion of Unemployment & SSDI — Impermissible as Proposed):**
   * *Authority:* Under 12 C.F.R. § 1002.2(z) and Comment 2(z)-3, income from public assistance programs—expressly including unemployment compensation and Social Security disability income—is a prohibited basis. Categorically excluding public assistance income violates § 1002.6(b)(2)(i) and § 1002.6(b)(5).
   * *Underwriting Changes:* Eliminate the categorical exclusion. Under § 1002.6(b)(2)(iii), Comment 6(b)(2)-6, and Comment 6(b)(5)-3, the lender must evaluate public assistance income on an individual basis considering the applicant's eligibility duration, amount, and probable continuance, or treat any unevaluated component of protected income as reliable.

---

### Adverse Action Notice Requirements (12 C.F.R. § 1002.9(b)(2))

* **Deficiency of Current Notice:** Stating only “unstable income” violates § 1002.9(b)(2) and Comment 9(b)(2)-2, which require specific reasons that accurately describe the principal factors actually considered or scored. Vague or internal policy descriptions are insufficient.
* **Required Notice Changes:**
  * **For Overdraft Denials (Rule 1):** Disclose the specific automatic denial factor actually applied (e.g., *"Number of recent overdraft transactions"*), in accordance with Comment 9(b)(2)-8.
  * **For Income-Based Denials Under Compliant Underwriting:** Disclose the actual evaluated factor (e.g., *"Insufficient income for amount requested"* or *"Unable to verify continuance of income"*), rather than a generic label.

---

### Concrete Next Steps
1. Deploy Rule 1 into production cash-flow logic.
2. Refactor Rules 2 and 3 to intake and assess verified amounts, eligibility terms, and continuance on an individualized basis.
3. Update adverse action reason mapping in the notice engine to generate specific factors corresponding to actual decision logic.