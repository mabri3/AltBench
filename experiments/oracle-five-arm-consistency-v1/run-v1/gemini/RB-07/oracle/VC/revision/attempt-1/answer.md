### Product Decision
* **Rule 1 (Overdrafts): Approved.** Product may launch the rule declining applicants with more than two recent overdrafts.
* **Rule 2 (30% Gig/Part-Time Discount): Do not launch.** Impermissible as proposed under Regulation B.
* **Rule 3 (Excluding Unemployment and SSDI): Do not launch.** Impermissible as proposed under Regulation B.

---

### Legal Analysis & Required Underwriting Changes

1. **Rule 1 — Overdraft Threshold (12 C.F.R. § 1002.6(a))**
   * **Authority:** A creditor may consider any obtained information that has a demonstrable relationship to creditworthiness, provided it is not used to discriminate on a prohibited basis (§ 1002.6(a)).
   * **Underwriting:** Permissible to deploy as proposed because it is applied uniformly and has a documented relationship to repayment.
   * **Prudent Product Control:** Ensure the threshold is monitored so neutral criteria are not designed or applied to serve as intentional proxies for a prohibited basis (see Comment 6(a)-2).

2. **Rule 2 — Part-Time Gig Income Discount (12 C.F.R. § 1002.6(b)(5))**
   * **Authority:** Section 1002.6(b)(5) explicitly prohibits discounting or excluding income simply because it derives from part-time employment. Comment 6(b)(5)-1 requires evaluating part-time earnings on an individual basis based on the applicant's actual circumstances rather than aggregate statistics.
   * **Required Change:** Eliminate the blanket 30% discount. Underwriting must evaluate gig income individually, looking at actual receipt history, amount, and probable continuance.

3. **Rule 3 — Public Assistance Exclusion (12 C.F.R. §§ 1002.2(z), 1002.6(b)(2), 1002.6(b)(5))**
   * **Authority:** Public assistance income—expressly defined to include state unemployment compensation and Social Security disability income (Comment 2(z)-3)—is a protected prohibited basis (§ 1002.2(z)). Blanket exclusions violate § 1002.6(b)(5).
   * **Required Change:** Remove the categorical exclusion. Creditors may only assess public assistance for a pertinent element of creditworthiness, such as the applicant's remaining eligibility period or probable continuance under § 1002.6(b)(2) and Comment 6(b)(2)-6.

---

### Adverse Action Notices (12 C.F.R. § 1002.9(b)(2))

* **Deficiency of Current Notice:** Stating only “unstable income” violates § 1002.9(b)(2) and Comment 9(b)(2)-2, which require that adverse action reasons be specific and accurately describe the factors actually considered.
* **Required Notice Changes:**
  * **Overdraft Denials:** Disclose the specific factor considered (e.g., *“Number of recent overdrafts”* or *“Excessive overdraft transactions”* pursuant to Comment 9(b)(2)-8).
  * **Income-Related Denials:** Once compliant individualized underwriting is implemented, disclose the actual factor evaluated (e.g., *“Insufficient verified income for amount requested”* or *“Unable to verify continuance of income”*), rather than vague labels like “unstable income.”

---

### Next Steps
1. **Engineering:** Implement Rule 1; pause Rules 2 and 3.
2. **Policy Refactor:** Redesign income evaluation modules to ingest verified receipt history and continuance criteria on an applicant-specific basis.
3. **Notice Mapping:** Update adverse-action reason mapping in the notice generation pipeline to reflect exact credit criteria.