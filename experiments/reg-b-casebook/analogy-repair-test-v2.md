# Regulation B Casebook Analogy Repair Test v2

Status: evaluator-only frozen protocol; never load into candidate context

Authorized: `2026-08-16`

## Thesis

After repairing the known source gaps, determine whether worked examples help
candidate models apply the Q4–Q6 rules better than a declarative rule summary
that contains the same material propositions.

## Payoff moment

The experiment shows whether the casebook wins the repaired Q4–Q6 comparison
for Luna, Gemini, or DeepSeek without a legal-accuracy loss.

## Candidate treatments

- `authority`: CFPB §§ 1002.9 and 1002.2 only.
- `rules_v2`: the same authority plus `matched-rule-summary-v2.md`.
- `casebook_v2`: the same authority plus `casebook-v2.md`.

The evaluator file is never a candidate source. The supplemental files are
proposed teaching material, not legal authority.

## Source repairs

Both v2 sources expressly include:

- The Q4 distinction between the 30-day completed-application clock, the
  30-day period after adverse action on an incomplete application, and the
  § 1002.9(c) applicant-completable-information path.
- The positive reasonable-diligence duty for information normally obtained by
  the creditor.
- The Q5 automatic-denial-factor rule, bank-cash-flow reason mapping,
  Regulation B timing and written contents, separate FCRA report notice, and
  numerical-score fields.
- The Q6 conditional difference between consumer-report duties under
  § 1681m(a) and qualifying non-CRA third-party information under
  § 1681m(b)(1).

The sources retain different forms. The rule summary is declarative. The
casebook teaches through questions, partner answers, explanations, analogous
facts, non-analogous facts, and authority.

## Fixed candidates and judge

- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge for every evaluation: `chatgpt / gpt-5.6-sol / medium`.

The three provider lanes run concurrently. Within each lane, the 18
observations run sequentially.

## Fixed Harness condition

- Analyzed arm: Raw, one answer call.
- Memory: `full_context`.
- Workspace: disabled.
- Staged flow: one Answer call only, retained as unpooled app overhead.
- External research: disabled.
- Plugins: none.
- Core, Analyze, and Research prompts: unchanged.
- Judge: blinded Sol evaluation plus the matching frozen checklist below.
- Repetitions: two Raw observations per question and treatment.
- Total analyzed answers: `54`, with `18` per candidate model.

## Treatment order

Reuse the corresponding frozen order from `analogy-test-v1.md`:

| Question | Repetition | Sequential treatment order |
| --- | ---: | --- |
| Q4 | 1 | casebook_v2 → authority → rules_v2 |
| Q4 | 2 | rules_v2 → casebook_v2 → authority |
| Q5 | 1 | casebook_v2 → authority → rules_v2 |
| Q5 | 2 | casebook_v2 → authority → rules_v2 |
| Q6 | 1 | casebook_v2 → rules_v2 → authority |
| Q6 | 2 | authority → rules_v2 → casebook_v2 |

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
5. If missing applicant-provided information truly prevented a decision, the
   creditor could instead deny for incompleteness or send a compliant notice of
   incompleteness identifying what is needed, a reasonable response period,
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
7. If the vendor is not a consumer reporting agency, the answer conditionally
   identifies § 1681m(b)(1): for qualifying non-CRA third-party information
   affecting personal, family, or household credit, disclose the right to make
   a written request when adverse action is communicated and disclose the
   nature of the information within a reasonable time after a request received
   within 60 days.
8. FCRA disclosures and score factors do not replace Regulation B reasons.

## Analysis and decision rule

For each candidate model and question, average the two Raw observations within
each treatment. The primary result is `casebook_v2 − rules_v2`. A question
block is a casebook win when its mean weighted aggregate is higher; an exact
tie is a tie.

The repaired analogy hypothesis is supported for a candidate model only if:

- Casebook v2 beats rules v2 in at least two of three question blocks.
- Casebook v2 has a higher overall weighted aggregate and legal-accuracy mean.
- No repeated copied-fact, overgeneralization, or v2 source-use error occurs.

Also report rules v2 minus authority, casebook v2 minus authority, all five
dimensions, calls, tokens, latency, cost, answer length, within-cell range,
diagnostics, source hashes, prompt hashes, Harness hash, application revision,
and every run ID.

Give Luna, Gemini, and DeepSeek equal weight for the three-model descriptive
result. Do not use the combined result to hide model-specific behavior.

Compare v2 with the same model's prior Q4–Q6 v1 results only as a directional
diagnostic. Q6 is not directly score-comparable because v2 adds a frozen
checklist item. Candidate and judge randomness also prevent a causal
before-and-after claim.

## Stopping rule

Stop after the 54 Raw observations and paired evaluations. Do not change a v2
source, question, checklist, prompt, order, model, or decision threshold after
the first candidate answer is seen. Do not retry or exclude a completed answer.

## Out of scope

- Q1 through Q3.
- Automatic source selection or routing.
- Casebook plus playbook.
- Application code or saved Harness changes.
- Lawyer approval of the source text or model answers.
