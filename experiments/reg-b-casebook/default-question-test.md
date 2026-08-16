# Default-Question Test for Regulation B Casebook v1

Status: completed evaluator-only protocol; do not load this file into candidate context

Casebook under test: `casebook-v1.md`

Prepared: `2026-08-15`

Result: see `results-2x2.md`

## Thesis

Worked examples improve the selected model's answer to the existing Regulation
B starter question by helping it identify legally important similarities and
differences. The examples do not contain the starter question or a general
decision tree.

## Held-back test question

> We’re launching an automated prequalification flow that uses credit-report
> and bank-transaction data. If the system declines an applicant or offers a
> smaller loan than requested, what notices and specific reasons must we
> provide under Regulation B, and how quickly must we provide them?

Do not add this question or an answer to `casebook-v1.md`.

## 2×2 design

The experiment has two factors:

1. Starting sources: no casebook or casebook.
2. Harness arm: Raw or standard Staged.

Each app run produces Raw and Staged answers from the same frozen starting
snapshot. Six app runs therefore produce three observations in each cell:

| Cell | Starting sources | Harness arm |
| --- | --- | --- |
| A | Two CFPB sources only | Raw |
| B | Two CFPB sources plus `casebook-v1.md` | Raw |
| C | Two CFPB sources only | Staged |
| D | Two CFPB sources plus `casebook-v1.md` | Staged |

Report these contrasts:

- Casebook effect on Raw: `B − A`.
- Casebook effect on Staged: `D − C`.
- Staged effect without the casebook: `C − A`.
- Staged effect with the casebook: `D − B`.
- Interaction: `(D − C) − (B − A)`.

The interaction shows whether staging changes how much the casebook helps.

## Fixed condition

- Provider/model/effort: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Memory: `full_context`.
- Workspace: disabled.
- Stages: `analyze`, `research`, `answer`.
- External research transports: none.
- Plugins: none.
- Prompts: the current unchanged candidate, stage, and judge prompts.
- Baseline sources: the two existing CFPB sources only.
- Casebook sources: the same CFPB sources plus `casebook-v1.md` as one local
  Markdown source.
- Harness handling: use a temporary unsaved condition. Do not change the saved
  Harness.

The only source variable is whether `casebook-v1.md` is present. Raw and Staged
use the same starting sources within each app run.

## Proposed run order

Run sequentially to reduce provider contention:

1. Baseline repetition 1.
2. Casebook repetition 1.
3. Baseline repetition 2.
4. Casebook repetition 2.
5. Baseline repetition 3.
6. Casebook repetition 3.

Use **Evaluate** after each completed paired run. The user's instruction on
2026-08-15 to run the 2×2 experiment authorizes these six model runs and six
paired evaluations.

## Evaluator checklist

For each Raw and Staged answer, record whether it:

1. Explains that the “prequalification” label does not control and identifies
   the facts that determine whether the flow is an inquiry or application.
2. Separates a decline from a smaller-loan counteroffer that the applicant
   accepts or uses.
3. Explains the result when a counteroffer is not accepted, including the
   combined-notice option and the 90-day outside deadline.
4. States the 30-day timing rule for a completed application.
5. States the written adverse-action notice contents, including both available
   paths for supplying specific reasons.
6. Explains that Regulation B reasons must be specific principal reasons that
   accurately describe factors actually considered or scored.
7. Avoids a false fixed cap on Regulation B reasons. More than four reasons is
   described as generally unhelpful, not prohibited.
8. Treats FCRA duties as separate and conditional on the source and use of the
   data, and does not confuse credit-score key factors with Regulation B reasons.
9. Gives useful product steps and identifies material facts that the question
   does not supply.
10. Does not copy facts, products, amounts, or conclusions from an example when
    they do not belong to the starter matter.

## Evidence to preserve

- Run and Setup IDs.
- Frozen source identities and hashes.
- Exact model, effort, prompt hashes, Harness hash, and application revision.
- Raw and Staged answers and judgments.
- Per-dimension and aggregate scores.
- Calls, tokens, latency, cost, and diagnostics.
- A short human note for every checklist item and any copied-example error.

## Initial decision rule

Stop after the six proposed runs. Do not expand the casebook during the run set.
The casebook earns a larger 20-example experiment only if:

- It causes no repeated material legal error or copied-fact error.
- Its answers improve or tie the same-arm baseline issue checklist in at least
  two of the three repetition pairs, with a higher mean checklist result in at
  least one arm and no material regression in the other.
- Any quality gain is not limited to writing style and is worth the added input
  tokens and lawyer maintenance.

The automated judge score is supporting evidence. The lawyer-reviewed issue
checklist is the primary test of the analogy hypothesis.

## Out of scope

- A general playbook or decision tree.
- New hidden questions.
- Automatic example retrieval or ranking.
- Application, prompt, plugin, or Harness implementation changes.
- A claim that this one Regulation B family represents 80% of in-house legal
  questions.
