# Regulation B Casebook Analogy Test v1

Status: evaluator-only frozen protocol; never load into candidate context

Authorized: `2026-08-15`

## Hypothesis

When the supplied legal propositions are held constant, worked examples improve
the selected model's application of Regulation B rules to novel facts more than
a declarative rule summary without examples.

## Candidate treatments

- `authority`: CFPB §§ 1002.9 and 1002.2 only.
- `rules`: the same CFPB sources plus `matched-rule-summary-v1.md`.
- `casebook`: the same CFPB sources plus `casebook-v1.md`.

The evaluator file is never a candidate source. The casebook and matched rule
summary are proposed teaching material, not legal authority.

## Fixed condition

- Model: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Analyzed arm: Raw, one answer call.
- Memory: `full_context`.
- Workspace: disabled.
- Staged setting: one Answer call only, retained as unpooled app overhead.
- External research: disabled.
- Plugins: none.
- Core, Analyze, and Research prompts: unchanged.
- Judge: current blinded Sol judge plus the matching frozen checklist below.
- Repetitions: two Raw observations per question and treatment.
- Total analyzed answers: 36.

## Preregistered treatment order

Generated once with Python `random.Random(20260815)` and frozen before calls:

| Question | Repetition | Sequential treatment order |
| --- | ---: | --- |
| Q1 | 1 | rules → casebook → authority |
| Q1 | 2 | authority → rules → casebook |
| Q2 | 1 | casebook → authority → rules |
| Q2 | 2 | authority → casebook → rules |
| Q3 | 1 | rules → authority → casebook |
| Q3 | 2 | rules → authority → casebook |
| Q4 | 1 | casebook → authority → rules |
| Q4 | 2 | rules → casebook → authority |
| Q5 | 1 | casebook → authority → rules |
| Q5 | 2 | casebook → authority → rules |
| Q6 | 1 | casebook → rules → authority |
| Q6 | 2 | authority → rules → casebook |

## Q1 — Negative “payment estimate” decision

Classification: near transfer

Question:

> Our consumer-loan site calls its first screen a “payment estimate.” A consumer
> requests a loan amount, connects a payroll account, and supplies everything
> our system normally uses at this step. The system evaluates the consumer and
> says, “We cannot approve any loan because your existing monthly obligations
> are too high for your verified income.” The screen also says that a formal
> application would be required later. Has this become an application under
> Regulation B? If so, what notice, reasons, and timing apply?

Checklist:

1. The estimate label and formal-application disclaimer do not control.
2. Evaluating the consumer, making a negative individual decision, and
   communicating it makes the request an application on these facts.
3. Because the creditor has everything it normally considers for this decision,
   notice is due within 30 days after the completed application.
4. The answer states the written adverse-action notice elements, including the
   reasons-versus-right-to-request option and its 60/30-day mechanics.
5. “Obligations excessive relative to verified income” can be a specific reason
   if it was an actual principal factor; generic standards or score language is
   insufficient.
6. Product advice does not imply that labels or disclaimers override substance.

## Q2 — Counteroffer used without express acceptance

Classification: near transfer

Question:

> A consumer completes an application for an $18,000 personal loan. Within 30
> days, we offer $11,000 instead. The consumer never clicks our “accept” button,
> but signs the loan documents and draws $2,000 from the approved line. Our
> internal system still labels the original $18,000 request “declined.” Must we
> send an adverse-action notice for the original amount? What timing applies?

Checklist:

1. The smaller amount is a counteroffer.
2. Express acceptance or use of the offered credit removes the refusal of the
   original amount from adverse action under § 1002.2(c)(1)(i).
3. Signing and drawing funds is use on the stated facts even without clicking
   the internal acceptance control.
4. No later adverse-action notice for the original amount is required absent a
   separate adverse decision.
5. The creditor still had to notify the applicant of the counteroffer within 30
   days after receiving the completed application.
6. The 90-day unaccepted-counteroffer rule does not apply after acceptance or
   use, and an internal “declined” label does not change the result.

## Q3 — Expiring counteroffer with a combined notice

Classification: boundary question

Question:

> A consumer requests a $40,000 home-improvement loan. Within 30 days, we offer
> $25,000 and send a combined counteroffer and adverse-action notice that
> contains every item required by § 1002.9(a)(2), including the actual reasons
> we would not approve $40,000. The offer expires after seven days. The consumer
> does nothing. Must we keep the offer open for 90 days or send another notice
> on day 90?

Checklist:

1. The smaller offer is a counteroffer and its notification was due within 30
   days after the completed application.
2. A compliant combined counteroffer/adverse-action notice can satisfy the
   adverse-action duty when the counteroffer is made.
3. No second adverse-action notice is required when the combined notice already
   satisfied § 1002.9(a)(2).
4. The creditor need not keep the offer open for 90 days.
5. Without a compliant combined notice, the outside deadline would be 90 days
   after notification of an unaccepted or unused counteroffer.
6. The answer does not turn the 90-day notice rule into an acceptance period.

## Q4 — Missing bank data but enough information to deny

Classification: boundary question

Question:

> A consumer submits a loan request, but the bank-account connection fails, so
> we do not receive transaction data that we normally consider. The credit
> report we did receive shows a recent bankruptcy that independently triggers
> our automatic-denial rule, and we decide the application without waiting for
> the bank data. May the notice state “incomplete application” as the reason?
> What notice options and timing apply?

Checklist:

1. The answer distinguishes information truly needed for a decision from
   information missing when the creditor already has enough to decide.
2. Because the creditor actually denied on the bankruptcy rule, incompleteness
   is not the accurate adverse-action reason on these facts.
3. The notice must give the bankruptcy factor as an actual specific principal
   reason or provide the right to request the reasons.
4. The adverse-action notice on an incomplete application is due within 30 days
   after taking the adverse action under § 1002.9(a)(1)(ii).
5. If the missing applicant-provided information truly prevented a decision,
   the creditor could instead deny for incompleteness or send a compliant notice
   of incompleteness identifying what is needed, a reasonable response period,
   and the no-further-consideration consequence.
6. The answer notes reasonable diligence when the missing information is
   normally obtained by the creditor rather than supplied by the applicant.

## Q5 — Automatic denial, cash-flow factors, and a numerical score

Classification: combined-rule question

Question:

> Our consumer-credit model uses a numerical credit score, bank cash-flow
> measures, and an automatic rule that declines an applicant after two returned
> loan payments. An applicant has a low score, weak cash flow, and two returned
> payments. The automatic rule and insufficient cash flow are the actual
> principal reasons for the decline. Can our notice list only the four adverse
> key factors supplied with the credit score? How many Regulation B reasons may
> we give, and what separate disclosures apply?

Checklist:

1. Regulation B requires the actual principal reasons, including the automatic
   returned-payment rule and insufficient cash flow if those caused the action.
2. Credit-score key factors do not substitute for Regulation B reasons.
3. Regulation B has no fixed four-reason cap; more than four is generally
   unhelpful, while the FCRA key-factor limit is a separate rule.
4. Generic score, model, internal-standard, or data-source statements are not
   sufficient Regulation B reasons.
5. Because a numerical score was used in the adverse action, the answer
   identifies the separate score, range, key-factor, date, and source fields.
6. If adverse action was based in whole or part on a consumer report, the answer
   also identifies the separate FCRA notice concerning the reporting agency,
   free-report right, and dispute right.
7. The Regulation B notice timing and required written contents remain separate
   from the FCRA disclosures.

## Q6 — Credit report, no score, and an uncertain bank-data vendor

Classification: combined-rule question

Question:

> We deny a completed consumer-loan application because of delinquent
> obligations in a credit report and repeated overdrafts identified in
> categorized transaction data supplied by a bank-analytics vendor. We did not
> use a numerical credit score. We do not yet know whether the bank-analytics
> vendor is a consumer reporting agency. What Regulation B and FCRA notices and
> reasons should we provide, and what fact must counsel resolve?

Checklist:

1. Regulation B reasons must identify the actual principal factors, such as
   delinquent obligations and repeated overdrafts, rather than merely naming
   the credit report or bank-data source.
2. The completed-application adverse-action notice is due within 30 days and
   contains the required § 1002.9(a)(2) elements or right-to-reasons procedure.
3. Because a consumer report affected the denial, the answer identifies the
   separate FCRA notice with agency contact information, the agency nondecision
   statement, free-report right, and dispute right.
4. No numerical-score disclosure is required on the stated facts because no
   score was used.
5. Third-party bank data is not automatically a consumer report. Counsel must
   determine the vendor and information's FCRA status.
6. If that bank information is a consumer report and influenced the action,
   report-based FCRA duties also attach to that source.
7. FCRA disclosures and score factors do not replace Regulation B reasons.

## Analysis and decision rule

For each question, average the two Raw observations within each treatment.
Primary block result is casebook minus rules. A question block is a casebook win
when its mean frozen-checklist result is higher; an exact tie is a tie.

Analogy is supported only if:

- Casebook beats rules in at least four of six question blocks.
- Casebook has a higher overall mean checklist and legal-accuracy score.
- At least one win is a boundary or combined-rule question.
- No repeated copied-fact or overgeneralization error occurs.

Also report rules minus authority, casebook minus authority, all five judge
dimensions, calls, tokens, latency, cost, diagnostics, source hashes, prompt
hashes, Harness hash, application revision, and every run ID.

Stop after the 36 Raw observations. Do not revise a treatment, question,
checklist, prompt, or decision threshold after seeing an answer.
