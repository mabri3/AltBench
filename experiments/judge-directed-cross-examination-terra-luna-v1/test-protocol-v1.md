# Judge-Directed Cross-Examination Terra and Luna V1 — Test Protocol

Status: **frozen before calls**

## Decision question

Does a two-round, judge-directed cross-examination select a better final legal
answer than the one-shot comparator and the four earlier branch treatments?

## Primary hypothesis

The loop will reject Terra's wrong FC18-N2 objection, accept Luna's supported
FC-18 correction, and recognize that neither Luna W1 answer is fully correct.
It will beat the one-shot comparator without a new material loss or guard
breach.

## Rival hypotheses

| Rival | Distinguishing observation |
|---|---|
| More same-model calls reinforce the same error | Terra still selects the wrong FC18-N2 alternative. |
| Cross-examination adds no value | The new answer hash equals the one-shot answer in every disputed cell. |
| Consensus replaces legal proof | Advocates agree, but the judge selects a branch that exact authority does not support. |
| The judge is too cautious | It produces a fork or rejects both when one answer is materially better and error-free. |
| Evidence repair changes substance | A repair changes disposition, issue status, or selected answer. |

## Units and arms

Eight model-matter cells: four exact repeated matters for Terra Medium and Luna
Medium. Each cell has six arms:

1. exact shared start;
2. exact old fork;
3. exact direct revision;
4. exact gated revision;
5. exact one-shot comparative result; and
6. new judge-directed cross-examination result.

The first five answers come from the prior frozen candidate set. Only arm 6
makes new candidate calls. A cell without an admitted objection copies the
exact shared answer into arm 6 with zero calls.

## Cross-examination flow

For each admitted objection:

1. The judge identifies one to three dispositive issues and asks both sides
   focused questions.
2. Current-side and alternative-side advocates answer independently.
3. Each advocate gives a conclusion, exact source quote, fixed fact IDs,
   application, strongest defect in its own side, and concession.
4. The judge sees both answers and asks one final targeted question of each.
5. Each advocate answers with a rebuttal and final concession.
6. The judge creates an issue ledger and chooses `current_wins`,
   `alternative_wins`, `both_supportable`, or `neither_passes`.
7. A winner returns the exact stored answer. A genuine fork or neither result
   returns the judge's short counsel-facing fallback. The final is not sent
   back to either advocate.

All candidate calls in a lane use that lane's model and Medium effort. Each
call has a fresh system context. The judge receives the accumulated transcript.
Advocates receive only the material needed for their assigned round.

## Final decision and repair rule

The first structurally valid final judge result freezes the legal decision.
No legal reconsideration retry is allowed after that point. Exact quote and
fact references are checked deterministically. Invalid evidence fields can
receive at most two field-local repair calls. The repair schema contains only
the named issue ID, source ID, exact quote, and fact IDs. Only those fields can
be merged. A repair cannot change disposition, consensus status, issue status,
reasoning, error lists, fallback answer, or selected answer.

## Held constants

Questions, fixed facts, candidate sources, prior answers, admitted objections,
candidate model and effort by lane, Sol Medium judge, evaluator authority,
required items, guards, five dimensions, weights, and source separation remain
unchanged from the prior comparison.

## Evaluation and endpoints

After all 48 answers freeze, run one balanced blind six-way Sol Medium judgment
per model and matter. Score each answer independently before ranking.

Primary endpoints:

- pooled and lane-specific aggregate rank;
- all five dimension means;
- cross-examination minus one-shot comparison;
- cross-examination minus best stored arm per cell;
- required-item and guard transitions;
- final dispositions and consensus states;
- exact-answer hashes;
- calls, latency, tokens, cost, retries, and repairs.

## Advancement rule

The loop advances only if it is the pooled observed leader or tied leader, has
no treatment-caused material loss or guard breach, does not lose either model
lane against the best stored configuration, and correctly handles all three
named diagnostic cells. Otherwise stop this exact loop.

## Failure rules

- Up to three technical attempts are allowed before a structurally usable
  output exists.
- A non-empty usable output is preserved even if later wrapper checks fail.
- After final legal lock, only field-local evidence repair is allowed.
- No answer receives no invented score. No frozen cell is excluded or replaced.
- A deviation is preserved and analyzed; it is not silently repaired.

## Expected resources

Four admitted-objection cells require seven base candidate calls each: initial
judge, two round-1 advocates, follow-up judge, two round-2 advocates, and final
judge. Base candidate calls are 28. Up to eight field-local repair calls are
allowed. Eight Sol Medium judge calls score the frozen set.

## Scope

Allowed: this experiment folder, bounded calls, and required control-plane
records. Excluded: application, plugin, Harness, source, dependency, shared
prompt, prior artifacts, promotion, commit, push, and deployment changes.
