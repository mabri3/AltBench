# Source-Grounded Claim Check

## Topic 1: Completed-Application Denial, Timing, and Written Notice Path

- **claim**: A creditor must notify an applicant of adverse action within 30 days after receiving a completed application.
  - **source**: 12 CFR § 1002.9(a)(1)(i) ("30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application;").
  - **status**: `supported`
  - **correction**: Maintain 30-day post-completion deadline in final answer.

- **claim**: Adverse action notifications must be in writing and contain a statement of the action taken, creditor name/address, ECOA notice with federal enforcement agency details, and either a statement of specific reasons or a disclosure of the applicant's right to request reasons within 60 days.
  - **source**: 12 CFR § 1002.9(a)(2) ("A notification given to an applicant when adverse action is taken shall be in writing and shall contain a statement of the action taken; the name and address of the creditor; a statement of the provisions of section 701(a) of the Act; the name and address of the Federal agency that administers compliance with respect to the creditor; and either: (i) A statement of specific reasons for the action taken; or (ii) A disclosure of the applicant's right to a statement of specific reasons within 30 days, if the statement is requested within 60 days of the creditor's notification...").
  - **status**: `supported`
  - **correction**: Maintain all mandatory statutory components of § 1002.9(a)(2) in the final notice content specification.

---

## Topic 2: Actual Specific Principal Reasons from a Credit Scoring System

- **claim**: The current untested automated process cannot be used because adverse action reasons must accurately describe the specific principal factors actually scored and considered by the scoring system.
  - **source**: 12 CFR § 1002.9(b)(2) ("The statement of reasons for adverse action required by paragraph (a)(2)(i) of this section must be specific and indicate the principal reason(s) for the adverse action. Statements that the adverse action was based on the creditor's internal standards or policies or that the applicant... failed to achieve a qualifying score on the creditor's credit scoring system are insufficient."); Supplement I to § 1002.9(b)(2), cmt. 2 ("The specific reasons disclosed under §§ 1002.9(a)(2) and (b)(2) must relate to and accurately describe the factors actually considered or scored by a creditor."); cmt. 4 ("If a creditor bases the denial or other adverse action on a credit scoring system, the reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure.").
  - **status**: `supported`
  - **correction**: Affirm negative recommendation for the untested deployment; emphasize that reason disclosures must relate strictly to factors actually scored and cannot exclude principal reasons.

- **claim**: Disclosing more than four principal reasons is not required and generally not helpful.
  - **source**: Supplement I to § 1002.9(b)(2), cmt. 1 ("The regulation does not mandate that a specific number of reasons be disclosed, but disclosure of more than four reasons is not likely to be helpful to the applicant.").
  - **status**: `supported`
  - **correction**: Note that disclosing up to four principal reasons satisfies regulatory expectations.

---

## Topic 3: Reason-Selection Method, Principal-Factor Coverage, and Sample-Form Limits

- **claim**: Any method for selecting reasons from a credit scoring system is permissible if it identifies factors comparing the applicant's score against benchmarks or produces substantially similar results.
  - **source**: Supplement I to § 1002.9(b)(2), cmt. 5 ("The regulation does not require that any one method be used for selecting reasons for a credit denial or other adverse action that is based on a credit scoring system. Various methods will meet the requirements of the regulation. One method is to identify the factors for which the applicant's score fell furthest below the average score for each of those factors achieved by applicants whose total score was at or slightly above the minimum passing score. Another method is to identify the factors for which the applicant's score fell furthest below the average score for each of those factors achieved by all applicants... Any other method that produces results substantially similar to either of these methods is also acceptable under the regulation.").
  - **status**: `supported`
  - **correction**: Ensure validation controls test whether TreeSHAP feature attributions produce results substantially similar to the recognized regulatory benchmarking methods.

- **claim**: Mapping technical feature names to broad, non-specific categories or selecting the nearest generic checklist item from a sample form is improper if it fails to accurately describe the actual factor scored.
  - **source**: Supplement I to § 1002.9(b)(2), cmt. 4 ("The creditor must disclose the actual reasons for denial (for example, 'age of automobile') even if the relationship of that factor to predicting creditworthiness may not be clear to the applicant."); Appendix C, cmt. 4 ("If the reasons listed on the forms are not the factors actually used, a creditor will not satisfy the notice requirement by simply checking the closest identifiable factor listed.").
  - **status**: `supported`
  - **correction**: Clarify in the final answer that feature mapping must accurately identify the distinct factor scored rather than substituting generic or loose bucket approximations.

---

## Topic 4: Controls and Record Retention Before Automation

- **claim**: The creditor must retain all completed applications, information entered into mechanized decision systems, written statements of specific reasons, and adverse action notifications for at least 25 months.
  - **source**: 12 CFR § 1002.12(b)(1)(i)–(ii) ("For 25 months... after the date that a creditor notifies an applicant of action taken on an application... the creditor shall retain in original form or a copy thereof: (i) Any application that it receives... and any other written or recorded information used in evaluating the application... (ii) A copy of... (A) The notification of action taken; and (B) The statement of specific reasons for adverse action;"); Supplement I to § 1002.12(b), cmt. 2 ("A creditor that enters information items from a written application into a computerized or mechanized system and makes the credit decision mechanically, based only on the items of information entered into the system, may comply with § 1002.12(b) by retaining the information actually entered.").
  - **status**: `supported`
  - **correction**: Confirm the 25-month retention rule and note that mechanized decision records (inputs, scores, attribution logs, and generated notices) must be retained and capable of timely regeneration under Comment 12(b)-1.

- **claim**: Specific implementation safeguards (such as routing ambiguous or near-zero edge cases to secondary review and ongoing validation) are required pre-automation controls.
  - **source**: 12 CFR § 1002.2(p)(1)(iii)–(iv) (requiring scoring systems to be developed/validated using accepted statistical principles and periodically revalidated); 12 CFR § 1002.9(b)(2); Supplement I to § 1002.9(b)(2), cmts. 2 & 5.
  - **status**: `supported`
  - **correction**: Frame pipeline anomaly checks and mapping reviews as operational compliance controls necessary to satisfy § 1002.9(b)(2) accuracy requirements and avoid systemic notification errors under § 1002.2(s).