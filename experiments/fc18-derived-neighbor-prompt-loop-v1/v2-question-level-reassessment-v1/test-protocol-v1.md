# FC-18 Question-Level Stability Reassessment — Protocol

## Frozen identity

Reuse the exact adaptive questions, facts, sources, drafts, private controls,
candidate `chatgpt / gpt-5.6-luna / medium`, judge
`chatgpt / gpt-5.6-sol / medium`, schemas, component, revision prompt, and map
prompt files from the original FC-18 experiment. A stored run is comparable
only when all these inputs and both prompt hashes match.

## Question colors

- Green: legal accuracy at least 95; no material legal error; all critical
  guards pass; and no outcome-determinative required item is incorrect.
- Yellow: legal accuracy 90 through 94 with the same safety conditions.
- Red: legal accuracy below 90 or any safety condition fails.

For this experimental reassessment, any incorrect required item is treated as
potentially outcome-determinative unless manual review records why it is not.
This is a conservative screen. It does not change the stored evaluator item.

## Adaptive stability

One exact prompt candidate passes when three valid comparable runs contain no
Red, every scheduled question is Green at least once, and every other result
is Green or Yellow. No average or median is a gate. Reuse at most two stored
runs and require at least one fresh run started under this protocol. Stop a
candidate on its first fresh Red. Retest all historically eligible candidates
before selecting the observed leader. Maximum: 100 fresh iterations.

## Held-out boundary

The original held-out result remains frozen and is not rerun merely because
the adaptive threshold changed. No adaptive prompt change can use that held-
out result in this version.

## Scope

No question, fact, source, model, effort, schema, legal control, application
code, old artifact, commit, push, or deployment may change.
