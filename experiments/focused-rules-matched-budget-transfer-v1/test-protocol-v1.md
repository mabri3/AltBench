# Focused Rules Matched-Budget Transfer Protocol, Version 1

Status: design template; the runner must complete and freeze exact inputs
before any model call

## Hypothesis

A focused decision memo improves the final legal answer more than a generic
independent second-opinion memo when both use the same model, context, call
count, and output budget.

## What this isolates

Both memo associates receive the same:

- question and fixed facts;
- short matched rule summary;
- provider, model, and effort;
- no official authority body;
- no stored draft;
- no casebook, playbook, Workspace, research, or tools;
- `250`-word memo limit.

Only the memo instruction changes.

The final auditors receive the same:

- question and fixed facts;
- full matched primary authority;
- the same matched rule summary;
- the same exact stored first draft;
- the memo from their arm;
- the same final-audit instruction and `500`-word limit;
- provider, model, and effort.

This is a prompt-structure test. It does not test routing, long context,
casebooks, playbooks, or the application.

## Matters

Use four new matters derived from the following inventory entries:

1. `RB-11` — required marital-status field for individual unsecured credit.
2. `RB-13` — alimony and child-support examples without the optional-income
   notice.
3. `CX-09` — existing-account line decrease caused by a consumer report and
   numerical score.
4. `CX-10` — requested limit increase denied after report use, with a
   transient in-app message that is not retainable and no existing electronic-
   delivery consent.

Before calls, the runner must:

1. Confirm by repository search that no materially identical question has
   been used as a candidate test or packet example.
2. Add only the decisive facts needed to make each matter answerable now.
3. Preserve the legal question's substance; do not write the expected answer
   into the facts.
4. Load and freeze current primary authority sufficient for the scored issues.
5. Create a short rule summary that contains the same controlling legal
   propositions as the authority without copying the held-out answer.
6. Create private required-issue checks and critical-error guards.
7. Have a legal self-review confirm `Answerable now` and `Unseen` before the
   first candidate call.

If one listed matter cannot satisfy these requirements, substitute the nearest
unused matter from `experiments/samples/RegBFCRAQuestions.md`. Record the
reason before calls. Do not substitute after seeing an answer.

## Candidate models

Run the three blocks independently and in parallel when the providers permit:

| Lane | Provider | Model | Effort |
|---|---|---|---|
| Luna | `chatgpt` | `gpt-5.6-luna` | `xhigh` |
| DeepSeek | `deepseek` | `deepseek-v4-flash` | `max` |
| Gemini | `antigravity` | `gemini-3.7-flash-high` | `high` |

Verify exact live availability before freezing. Do not silently substitute a
model or effort. Stop the affected lane if it is unavailable.

## Candidate sequence

For each model and matter:

1. Generate one shared first draft `A` from the question, fixed facts, full
   authority, matched rules, and the frozen core answer prompt.
2. Generate `G-memo` from question, facts, and matched rules only.
3. Generate `R-memo` from the identical context used for `G-memo`.
4. Generate `G-final` from authority, rules, exact `A`, and `G-memo`.
5. Generate `R-final` from authority, rules, exact `A`, and `R-memo`.

Run order must be balanced by matter and model. Preserve the same `A` hash in
both arms.

### Generic memo instruction

> Give an independent second opinion for a later legal reviewer. Identify any
> point that could materially improve the final answer. Do not write the final
> answer. Do not assume facts. Use only the loaded rule summary. Use no more
> than 250 words.

### Focused rules memo instruction

> Prepare a focused decision note for a later legal reviewer. Identify the
> controlling legal roles and branch, state the controlling rule, apply it to
> the fixed facts, identify material errors or irrelevant branches to avoid,
> and state concrete product or lawyer actions supported by the rules. Do not
> write the final answer. Do not assume facts. Use only the loaded rule
> summary. Use no more than 250 words.

## Primary evaluation

Use `chatgpt / gpt-5.6-sol / medium` as the primary judge. For every model and
matter, compare `R-final` directly with `G-final` in one fresh blinded pair.
Balance candidate labels within each model.

The judge must return:

- the five existing quality dimensions and weighted aggregate;
- each required issue as `correct`, `incorrect`, `missing`, or `not_applicable`;
- each critical-error guard as `pass` or `fail` with a short explanation;
- a direct preference and rationale.

Checklist status and critical errors are co-primary evidence. The holistic
aggregate is secondary evidence.

## Independent Opus evaluation

The runner must create
`blind-opus-package-v1/blind-package-manifest-v1.json` and one directory per
neutral pair. The package must contain, for each pair:

- neutral pair ID;
- matter and fixed facts;
- authority available to the final auditor;
- private required-issue checks and critical-error guards;
- Candidate A and Candidate B answers in a balanced order;
- answer hashes.

Keep the arm mapping in `withheld-arm-map-v1.json`. Do not place Sol scores, Sol findings,
condition names, model names, or prior conclusions in the blind package.

Opus writes its independent review artifact before opening the mapping or Sol
results. After freezing its review, it resolves the mapping and adds only the
independent-review section to `results-v1.md`.

## Primary contrast and decision rule

Primary contrast: `R-final minus G-final`.

Report it:

- overall;
- by model;
- by matter;
- by quality dimension;
- by required-issue coverage;
- by incorrect-item count;
- by critical-error count;
- with calls, tokens, latency, word limits, and failures.

Do not average Sol and Opus into one score.

The treatment advances only if:

1. Sol and Opus agree on the sign of the overall `R-G` result;
2. each judge finds R positive in at least two of three model lanes;
3. R does not reduce correct required-issue coverage overall;
4. R does not increase material critical errors;
5. manual review finds no repeated treatment-caused legal error; and
6. the gain is large enough to justify the focused instruction as a durable
   experimental option.

If the judges disagree in sign, the result is `judge-dependent`; do not call
either arm better. Preserve item-level disagreements for adjudication.

## Retry and integrity rules

- Retry only a genuine connection or provider-availability failure.
- Never replace non-empty usable output.
- Preserve every start, failure, retry, output, prompt, mapping, hash, usage,
  latency, and judgment in append-only manifests.
- Do not exclude, repair, or rerun a weak but usable answer.
- Freeze exact prompts, questions, authority, rules, checklists, schedules,
  models, and expected call counts before candidate calls.
- Read all memos and finals before the runner writes its behavioral conclusion.

## Expected scale

For four matters and three candidate models:

- `12` shared first drafts;
- `24` memos;
- `24` final answers;
- `12` Sol paired judgments;
- `12` later Opus paired reviews.

Candidate generation is `60` calls. Primary Sol judging is `12` calls. Opus is
a separate external review and must not regenerate candidate answers.
