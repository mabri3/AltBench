# Luna four-question JIT prompt accuracy loop — Test Protocol, Version 1

Status: **frozen before calls**

## Decision and stopping rule

Run sequential prompt iterations until all four questions score at least `95`
legal accuracy in one completed iteration or 100 iterations complete. Report
all five dimensions after every iteration.

## Experimental unit

One iteration contains four fresh Luna maps, four fresh Luna revisions, and
four fresh absolute Sol judgments. Calls within each stage run in parallel.
Iterations are sequential because the next generic prompt rule depends on the
prior maps, finals, and judgments.

## Fixed factors

- Questions: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, `FCRA-AN-01`.
- Exact facts, packets, stored Luna drafts, component, map schema, core prompt,
  answer schema, word limits, required items, and guards from the completed
  v6/v17 replication.
- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Fresh client or ephemeral context and unique artifacts for each logical call.
- No research, comparator, other model, or application call.

## Prompt-change rule

Iteration 1 is a fresh baseline with map v6 and revision v17. If any question
has accuracy below `95`, inspect input, map, final, and judgment. Change only
one main generic prompt behavior for the next iteration. A new rule must not
contain question IDs, named laws, citations, case facts, or private evaluator
language. Do not change the component, schemas, authority, facts, draft, core
prompt, models, efforts, or judge.

## Evaluation

Each Sol call sees one neutral Candidate A, one question and packet, and that
question's private items and guards. It returns legal accuracy, material issue
coverage, practical usefulness/actionability, source support/traceability, and
communication quality, plus item states, guard states, material findings, and
fact changes. The weighted aggregate uses `30/25/20/15/10` weights.

## Failure rules

- Preserve and score any non-empty usable final, including wrapped text.
- Use a non-empty invalid map as a best-effort handoff.
- Retry only empty output or a retryable technical failure, up to three
  attempts per logical call.
- Never retry, replace, or exclude a weak usable answer.
- Do not score no-answer as zero. Preserve the incomplete iteration and stop.
- A failed preflight makes no model call and no hypothesis claim.

## Expected resources and scope

Each completed iteration uses 12 successful calls. The maximum is 1,200
successful calls plus bounded technical retries. Resource use has no weight in
the accuracy stop rule. Authorized changes are versioned JIT prompt files,
experiment-local records and scripts, and control-plane updates. Promotion,
application edits, commits, pushes, deployment, and external communication are
excluded.
