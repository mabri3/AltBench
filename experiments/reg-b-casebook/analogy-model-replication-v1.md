# Regulation B Casebook Analogy Model Replication v1

Status: evaluator-only frozen protocol; never load into candidate context

Authorized: `2026-08-16`

## Purpose

Repeat `analogy-test-v1.md` without changing its questions, treatments,
checklists, order, candidate prompts, sources, Harness, or judge. Change only
the candidate provider, model, and supported effort.

## Candidate models

- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.

Medium effort is the frozen interpretation of the user's model-only request.
It gives both candidates the same named effort level.

## Execution

- Run the two provider lanes concurrently because they use different candidate
  services.
- Within each provider lane, run the existing 36 observations sequentially in
  the exact preregistered order from `analogy-test-v1.md`.
- Analyze only one-call Raw answers. Keep the unavoidable one-call Staged arm as
  unpooled app overhead.
- Make no retries, exclusions, question edits, prompt edits, or treatment edits
  after an answer is seen.
- Stop a lane on a missing Raw answer or failed evaluation and preserve the
  failure.

Total planned analyzed observations: `72` Raw answers, `36` per candidate
model.

## Fixed judge

Use the existing blinded AltBench judge for every evaluation:
`chatgpt / gpt-5.6-sol / medium`. Append only the same frozen
question-specific checklist used in the prior experiment. The judge is not a
candidate and its output never enters candidate context.

## Analysis

Report Luna and Gemini separately using the original question blocks,
five-dimension profile, contrasts, decision rule, resources, copied facts, and
error review.

For the new-model combined result, give Luna and Gemini equal weight. Average
their four observations per question and treatment, then apply the original
block and decision rules descriptively. Also report the equal-weight treatment
means and contrasts.

Compare candidate behavior across Luna, Gemini, and the prior frozen DeepSeek
run. Report:

- Which treatments and question classes each model handled best.
- Treatment sensitivity and block wins.
- Within-cell score range and answer-length variation.
- Repeated legal errors, contradictions, copied facts, and unsupported factual
  branches.
- Raw calls, tokens, latency, and reported cost.

Do not claim that two repetitions estimate stable provider performance. Keep
the judge limitation and absence of independent lawyer review visible.
