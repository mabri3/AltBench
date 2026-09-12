# JIT rule-family boundary and router audit — Test Protocol, Version 1

Status: **complete**

## Decision question

Are the eight old JIT question families valid single router destinations, or
must they be split into smaller process routes that can be selected together?

## Decision objective and target population

- Objective: define the smallest process-route catalog supported by the
  existing public question facts.
- Target: 8 seed families and their 40 frozen neighbors, for 48 questions.
- Route boundary: stable actor, initiating event, required output, and clock
  origin.
- Local translator work: apply fixed facts, test the route trigger, select
  content, apply exceptions, and reach the result.
- Router work: select every process translator needed by the question.

## Primary hypothesis

At least one old family contains more than one process signature, and at least
one question needs more than one translator. A single-label router over the
old family names is therefore too coarse.

## Rival hypotheses

| Rival | Different prediction | Distinguishing observation |
|---|---|---|
| Old families are already narrow enough. | Each family has one route bundle. | Any family has two or more bundles. |
| One question needs only one translator. | Every question has one route. | Any question needs two or more independent legal process routes. |
| Family width fully explains prior failures. | Same-route questions are stable and route-change questions always fail. | A same-route failure or a route-change pass contradicts the claim. |

## Experimental unit and eligibility

The unit is one public seed or neighbor question. All 48 existing question
records are included. FC-17 is included for boundary analysis even though its
prompt loop did not complete. No answer text, reference answer, required item,
guard, or evaluator packet is eligible as routing input.

## Method

1. Read each public question and fixed facts.
2. Assign one or more process signatures.
3. Define one translator ID for each unique stable signature.
4. Run the deterministic validator over the frozen labels.
5. Report family bundle counts and multi-route question counts.
6. Reuse only published Green/Red held-out outcomes for a small post-hoc
   diagnostic. Do not treat that diagnostic as causal proof.

## Primary endpoints

- Exact coverage of all 48 question IDs.
- Zero unknown or duplicate translator assignments.
- Number of old families with more than one route bundle.
- Number of questions that need more than one translator.
- Translator support count, including singleton routes that need more data.

## Decision rule

- Keep an old family intact only if all six questions use the same route
  bundle under the boundary rule.
- Split an old family when actor, initiating event, required output, or clock
  origin changes.
- Keep a negative trigger example in the same translator when it tests the
  same process but reaches “not triggered.”
- Use multi-label routing when one question asks for independent legal duties.
- A passing label audit permits a later raw-text router experiment. It does
  not validate automatic extraction, answer quality, or legal correctness.

## Expected resources and stopping rule

| Item | Expected |
|---|---:|
| Candidate-model calls | 0 |
| Judge-model calls | 0 |
| New legal answer reviews | 0 |
| Deterministic audit runs | 1 frozen rerun, after one design dry run |

Stop after the exact 48-question route table passes integrity checks and the
result is recorded. Do not build application routing, mutate prompts, or run
answer models.

## Authorized scope

Authorized: a new experiment record, question-only label audit, deterministic
validator, results, and control-plane updates.

Not authorized: prompt mutation, candidate or judge calls, use of private
evaluator material, application changes, promotion, commit, push, or deploy.
