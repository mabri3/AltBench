# Corrected-Oracle Direct-Audit Aid Screen, Version 1

Status: designed for user review; not authorized or frozen; no model call made

## Thesis

A source-grounded auditor may use the corrected short authority more effectively
when the relevant rules, casebook, playbook, or complete aid packet is supplied
directly during revision of the same authority-only draft.

This is a practical packet screen. It does not isolate pure content format. The
rules, casebook, and playbook differ in organization and some substantive
coverage.

## Payoff moment

The same authority-only draft is visibly improved by one small audit packet,
without a separate specialist memo or a third candidate call.

## Frozen matters and models

- Reuse H1-H5 verbatim from
  `experiments/oracle-casebook-factorial-v1/protocol-v1.md`.
- Candidate lanes:
  - `chatgpt / gpt-5.6-luna / medium`
  - `antigravity / gemini-3.7-flash-medium / medium`
  - `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- One repetition. This is a screen, not a promotion test.
- No Opus call.

## Common authority and aids

Every candidate call receives the corrected oracle from
`experiments/context-precision-oracle-repair-v2/sources-v2/oracle/`.

Treatments use these existing files byte-for-byte:

- Rules: `experiments/reg-b-casebook/matched-rule-summary-v2.md`.
- Casebook: `experiments/reg-b-casebook/casebook-v2.md`.
- Playbook: `experiments/reg-b-casebook/adverse-action-playbook-v1.md`.

Do not use the defective oracle in `experiments/context-precision-v1/`.
Do not rewrite or shorten any aid.

## Candidate process

For each model and matter, first make one isolated `D0` call with only:

1. The question and fixed facts.
2. The corrected oracle.
3. The frozen core legal-assistant instructions and answer schema.

`D0` receives no rules, casebook, playbook, audit instruction, private
checklist, research, or other candidate answer. Preserve the exact draft bytes
and hash.

Then make five isolated audit calls with the same model and effort. Each call
receives the exact same `D0` draft, question, corrected oracle, core prompt,
answer schema, and `audit-instructions-v1.md`. Only the audit aid changes.

| ID | Extra material supplied directly to the auditor |
|---|---|
| `S0` | None |
| `R` | Rules |
| `C` | Casebook |
| `P` | Playbook |
| `ALL` | Rules, casebook, and playbook |

The aids are internal teaching material, not legal authority. The auditor must
verify useful points against the corrected oracle, distinguish any source gap,
and output one complete revised answer of no more than 500 words. It must not
show an audit log or mention the draft, condition, or aid.

No audit call may see another audit answer. Do not use a conversational history
that contains another condition.

## What this design answers

Primary contrasts:

1. `R-S0`: value of rules during the audit.
2. `C-S0`: value of the casebook during the audit.
3. `P-S0`: value of the playbook during the audit.
4. `ALL-S0`: value of the complete aid packet during the audit.
5. `ALL-R`: whether the casebook and playbook add value after rules are present.

Report all ten pairwise contrasts among the five audit arms as supporting
results. Also report every arm against the common `D0` draft as a descriptive
repair measure. Do not treat a derived difference between separate judge calls
as a paired result.

This design does not estimate three independent factorial main effects or all
interactions. A full `2 x 2 x 2` audit experiment is intentionally deferred.

## Evaluation

For each model-matter cell, send the five frozen audit answers to one blinded
five-way Sol Medium judgment. Rotate neutral labels across the 15 cells. Strip
condition, model, provider, aid, and process identity.

The judge must:

- Score each answer independently on the established five dimensions.
- Apply the frozen H1-H5 required-issue checks.
- Apply the repaired H3 checks for valid citations and no late combined notice
  after counteroffer acceptance or use.
- Apply the repaired H4 check that a provisional non-CRA disclosure does not
  replace a later required CRA notice.
- Select and rank the best answers only after individual scoring.

Report aggregate, all dimensions, checklist statuses, preferences, lane and
matter effects, citations, words, tokens, latency, failures, and available
cost. Keep efficiency outside the legal-quality aggregate.

Manual review must read all 15 `D0` drafts and all 75 audit answers. For each
audit arm, record material defects repaired, correct material preserved,
material defects introduced, unsupported aid transfer, and source-limit
behavior.

## Advancement screen

No arm becomes a product default from this one-repetition screen.

An arm can advance to one exact replication only if, against `S0`, it:

1. Improves aggregate quality by at least 2 points.
2. Improves coverage by at least 2 points.
3. Has nonnegative legal-accuracy change.
4. Has absolute paired standardized effect of at least `0.723 dz`.
5. Is positive in at least 10 of 15 cells.
6. Causes no repeated new material legal error.

If more than one arm passes, advance the smallest arm that is not materially
outperformed by a larger arm. Report the larger arm's added token and review
cost even when it has the highest raw score.

## Integrity and stopping rules

- Freeze and hash questions, sources, aids, prompts, schema, schedules, and
  judge-label mappings before candidate calls.
- Confirm the corrected oracle contains every scored Regulation B unit before
  any model call.
- Keep private evaluator controls out of candidate context.
- Preserve every nonempty output even when wrapper or schema parsing fails.
- Retry only a genuine connection or provider-availability failure, once, with
  the failed attempt preserved. Do not replace a usable weak answer.
- If one arm returns no answer, judge the available arms and record the missing
  arm. Never invent an answer or quality score.
- Stop after one repetition, analysis, and manual review. Do not run clean/full
  authority, a second repetition, Opus, or an application change without new
  user authorization.

## Parked follow-up

If one direct-audit aid passes the screen, rerun only that aid and `S0` under
corrected-oracle versus clean/full authority. That later test would isolate
authority dose. Do not add that factor to this screening run.
