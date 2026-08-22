### Source-Grounded Claim Ledger

#### 1. Process Viability & Untested Post-Hoc Explainability
- **Claim**: The proposed process cannot be used in its current untested state; adverse action notices must state specific principal reasons reflecting factors actually scored/considered, and automating unvalidated TreeSHAP/mappings risks sending inaccurate reasons.
- **Source**: 12 C.F.R. § 1002.9(b)(2) ("The statement of reasons for adverse action... must be specific and indicate the principal reason(s) for the adverse action."); 12 C.F.R. Supplement I to Part 1002, Comment 9(b)(2)-2 ("The specific reasons disclosed... must relate to and accurately describe the factors actually considered or scored by a creditor."); Comment 9(b)(2)-4 ("If a creditor bases the denial... on a credit scoring system, the reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure.").
- **Status**: `supported`
- **Correction**: Maintain the negative recommendation in the final answer, explicitly anchoring it to § 1002.9(b)(2) and Comments 9(b)(2)-2 and 9(b)(2)-4.

---

#### 2. Notice Timing and Completion Trigger
- **Claim**: The adverse action notice must be delivered within 30 days of receiving the completed application.
- **Source**: 12 C.F.R. § 1002.9(a)(1)(i) ("[A creditor shall notify an applicant of action taken within:] 30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application;"); Comment 9(a)(1)-1 ("Once a creditor has obtained all the information it normally considers in making a credit decision, the application is complete and the creditor has 30 days in which to notify the applicant of the credit decision.").
- **Status**: `supported`
- **Correction**: Retain as stated; ensure the trigger is explicitly tied to completed application receipt under § 1002.9(a)(1)(i).

---

#### 3. Core Written Notice Elements (Action Taken, Creditor ID, ECOA Notice & Agency)
- **Claim**: The adverse action notification must be in writing and contain a statement of action taken (denial), the creditor's name and address, the statutory ECOA nondiscrimination notice, and the name/address of the administering federal agency.
- **Source**: 12 C.F.R. § 1002.9(a)(2) ("A notification given to an applicant when adverse action is taken shall be in writing and shall contain a statement of the action taken; the name and address of the creditor; a statement of the provisions of section 701(a) of the Act; the name and address of the Federal agency that administers compliance with respect to the creditor..."); 12 C.F.R. § 1002.9(b)(1) & Comment 9(b)(1)-1.
- **Status**: `supported`
- **Correction**: Retain as stated.

---

#### 4. Statement of Reasons vs. Right-to-Request Procedure
- **Claim**: The notice must include the specific principal reasons (typically up to four) or disclose the applicant's right to request reasons within 60 days.
- **Source**: 12 C.F.R. § 1002.9(a)(2)(i)–(ii); 12 C.F.R. Supplement I to Part 1002, Comment 9(b)(2)-1 ("The regulation does not mandate that a specific number of reasons be disclosed, but disclosure of more than four reasons is not likely to be helpful to the applicant.").
- **Status**: `supported` (partially incomplete regarding the full right-to-request statutory disclosures).
- **Correction**: Clarify that if the right-to-request option under § 1002.9(a)(2)(ii) is chosen instead of direct reasons, the notice must also disclose the creditor's duty to provide reasons within 30 days of request, the contact details (name, address, telephone number) of the office providing reasons, and the right to written confirmation of oral reasons.

---

#### 5. Broad Feature-to-Reason Mapping Limits & Sample Forms
- **Claim**: Technical features mapped to broad consumer-facing reason codes must accurately describe underlying factors.
- **Source**: 12 C.F.R. Supplement I to Part 1002, Appendix C, Comment 4 ("If the reasons listed on the forms are not the factors actually used, a creditor will not satisfy the notice requirement by simply checking the closest identifiable factor listed."); Comment 9(b)(2)-3 ("A creditor need not describe how or why a factor adversely affected an applicant... but must relate to and accurately describe the factors actually considered or scored"); Comment 9(b)(2)-5 ("Credit scoring - method for selecting reasons... Any other method that produces results substantially similar to either of these methods is also acceptable under the regulation.").
- **Status**: `supported`
- **Correction**: In the final answer, emphasize Appendix C Comment 4 and Comment 9(b)(2)-5: broad mapping dictionaries cannot collapse distinct model inputs into generic buckets if it obscures the factor actually scored.

---

#### 6. Mandatory 25-Month Record Retention Rule
- **Claim**: All completed applications, scores, TreeSHAP outputs, mapped reason codes, and notices must be preserved for a minimum of 25 months under Regulation B.
- **Source**: None in the provided official authority excerpts (12 C.F.R. § 1002.12 was omitted from the supplied official authority packet; mentioned only in internal teaching aids).
- **Status**: `missing`
- **Correction**: Remove direct citations/legal mandates asserting the 25-month rule under the supplied authority; frame audit logging and record retention strictly as an internal compliance/governance control necessary to demonstrate model fidelity under § 1002.9.

---

#### 7. Technical Validation & Pre-Automation Governance Controls
- **Claim**: Technical explainability validation (testing correlations/interactions), dictionary QA, pipeline anomaly fallbacks, and legal review are required controls before automating notices.
- **Source**: 12 C.F.R. Supplement I to Part 1002, Comment 9(b)(2)-2, Comment 9(b)(2)-4, and Comment 9(b)(2)-5.
- **Status**: `supported`
- **Correction**: Retain these recommended controls, presenting them as operational prerequisites to satisfy the regulatory accuracy and reason-selection standards of § 1002.9(b)(2) and its official staff interpretations.