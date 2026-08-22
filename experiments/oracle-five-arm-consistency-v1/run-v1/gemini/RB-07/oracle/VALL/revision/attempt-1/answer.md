### Launch Decision
* **Rule 1 (Overdrafts): Approved for launch.** Product may proceed with declining applicants with more than two recent overdrafts.
* **Rule 2 (30% Part-Time Gig Discount): Do not launch.** Impermissible under Regulation B as proposed.
* **Rule 3 (Exclusion of Unemployment & SSDI): Do not launch.** Impermissible under Regulation B as proposed.

---

### Legal Analysis & Required Underwriting Changes

1. **Rule 1 — Overdraft Threshold (Permissible):**
   * *Authority:* Under 12 C.F.R. § 1002.6(a), a creditor may consider any obtained information so long as it is not used to discriminate on a prohibited basis. Because the rule applies uniformly and has a documented relationship to repayment (a pertinent element of creditworthiness under § 1002.2(y)), it complies with Regulation B.
   * *Underwriting Changes:* None required.
   * *Prudent Controls:* Maintain validation documentation establishing the repayment relationship, and confirm the rule is applied neutrally without serving as an intentional proxy for a protected characteristic.

2. **Rule 2 — 30% Part-Time Gig Income Haircut (Impermissible):**
   * *Authority:* 12 C.F.R. § 1002.6(b)(5) prohibits discounting or excluding applicant income because it derives from part-time employment. Official Interpretation § 1002.6(b)(5)-1 and -3(ii) requires evaluating income reliability on an individualized basis from actual circumstances, not via blanket group deductions or source-based assumptions.
   * *Underwriting Changes:* Eliminate the automatic 30% discount. Cash-flow underwriting must assess gig and part-time income individually by evaluating the applicant's actual amount, earnings history, and probable continuance.

3. **Rule 3 — Categorical Exclusion of Unemployment & SSDI (Impermissible):**
   * *Authority:* Public assistance is an express prohibited basis (12 C.F.R. § 1002.2(z)), and Official Interpretation § 1002.2(z)-3 explicitly defines it to include state unemployment compensation and Social Security. Under 12 C.F.R. § 1002.6(b)(2)(i), § 1002.6(b)(5), and Official Interpretation § 1002.6(b)(2)-6, creditors cannot categorically exclude public assistance income.
   * *Underwriting Changes:* Eliminate the blanket exclusion. Underwriting may only consider applicant-specific factors, such as the duration of remaining eligibility, amount, and probable continuance.

---

### Adverse Action Reason Design (12 C.F.R. § 1002.9(b)(2))

* **Current Notice Deficiency:** Disclosing only “unstable income” violates 12 C.F.R. § 1002.9(b)(2) and Official Interpretation § 1002.9(b)(2)-2, which require disclosing the specific principal factor(s) actually considered or scored rather than vague profile phrases.
* **Required Changes:**
  * For denials under Rule 1, state the actual factor (e.g., *"Number of recent overdraft transactions"*).
  * For denials following compliant, individualized income evaluations, state the specific verified factor (e.g., *"Insufficient income for amount requested"* or *"Unable to verify continuance of income"*).

---

### Concrete Next Steps
1. **Product:** Remove the categorical 30% gig haircut and public-assistance exclusion from the cash-flow engine; build individual continuance and eligibility evaluation logic.
2. **Notice Configuration:** Map automated adverse-action reason codes directly to the specific decision factors.
3. **Counsel Review:** Submit revised cash-flow underwriting criteria and reason-mapping tables to counsel for final sign-off prior to launch.