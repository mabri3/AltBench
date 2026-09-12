# Sol Light Neutral Cross-Examination V1 — Test Protocol

Status: **frozen before calls**

## Decision question

Does Sol Light remove the prior branch errors, and does a full neutral-question
cross-examination improve on raw Sol, direct Sol revision, and final-only Sol
classification?

## Units

Four exact admitted-objection cells: Terra FC18-N2; Luna FC18-N2, FC-18, and
W1CCOUNTEROFFER-N4. These are repeated mechanism cells, not new legal coverage.

## Ten arms

Six exact frozen controls: shared, old fork, direct, gated, one-shot comparative,
and prior cross-examination. Four new Sol Light arms:

1. `sol_raw`: fresh answer from question, facts, and candidate authority.
2. `sol_direct`: complete revision of Sol raw after the frozen objection; adopt
   the objection only if exact authority supports it.
3. `sol_final_classifier`: Sol decides between the prior current and alternative
   after reading the prior debate transcript without its final decision.
4. `sol_neutral_cross`: full Sol debate between Sol raw and Sol direct.

## Neutral-question invariant

The issue selector returns only unique neutral statements beginning `Whether`.
It cannot write a question. Code gives both advocates this exact question for
each issue: identify controlling authority and facts; classify the assigned
answer as supported, unsupported, or unresolved; state the strongest contrary
reading and any whole-answer material error.

The follow-up selector may choose issue IDs only. Code gives both advocates the
same fixed rebuttal instruction. No model-generated side-specific question,
requested concession, or presumed outcome enters either advocate prompt.

## Final rule

The final judge chooses current, alternative, both supportable, or neither.
For a winner, return the exact complete answer. For both or neither, select the
safer complete answer and append a counsel flag of at most 100 words. Do not
draft a replacement answer. The first structurally usable legal decision locks
before field-local evidence repair.

## Models

- Candidate: `chatgpt / gpt-5.6-sol / low`.
- Evaluator: isolated blind `chatgpt / gpt-5.6-sol / medium`.

## Endpoints

Rank all ten arms by absolute aggregate and five dimensions. Primary causal
contrasts are Sol raw minus the relevant stored shared answer; Sol direct minus
Sol raw; final-only Sol minus prior cross-examination; and neutral full Sol
minus Sol direct and final-only Sol. Review every required item, guard,
disposition, exact-answer selection, counsel flag, and neutrality invariant.

## Advancement

A Sol mechanism advances only if it is the observed leader or tied leader,
causes no correct-to-incorrect item or guard breach, and handles Terra FC18-N2,
Luna FC-18, and Luna W1 without a material error. Raw Sol may separately be the
observed model leader even if the loop fails.

## Calls and failures

Expected base candidate calls: three distinct raw answers, four direct
revisions, four final-only classifications, and 28 full-loop calls, for 39.
Up to eight field-local repairs are allowed. Four blind ten-way judgments run
after 40 answers freeze. Up to three technical attempts are allowed before a
usable output. Weak usable outputs are preserved. No replacement or exclusion.

## Scope

Only this experiment folder, bounded calls, and control-plane records may
change. No application, source, dependency, plugin, shared prompt, prior
artifact, commit, push, or deployment change.
