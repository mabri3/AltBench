# FC-13 Question-Level Stability Reassessment — Protocol

Reuse the exact FC-13 version 2 adaptive questions, facts, sources, drafts,
private controls, Luna Medium candidate, Sol Medium judge, schemas, component,
and prompt files. Compare stored runs only when the full frozen identity and
both prompt hashes match.

Green requires accuracy at least 95 and no material error, guard breach, or
incorrect outcome-determinative required item. Yellow requires accuracy 90
through 94 with the same safety conditions. Red is accuracy below 90 or any
safety failure. Because stored controls do not tag outcome-determinative items,
any incorrect item is conservatively Red unless manual review records why it
does not determine an outcome.

One exact prompt passes after three valid comparable runs when every question
is Green at least once, all other results are Green or Yellow, and no result is
Red. Reuse at most two stored runs and require at least one fresh run. Retest
every eligible historical candidate before selecting a leader. Stop a
candidate on its first fresh Red. A Yellow alone requires an unchanged repeat,
not a new rule. Maximum: 100 fresh iterations.

After adaptive stability, run the frozen held-outs once. Do not adapt on a
held-out failure in this version. No old artifact, question, source, model,
effort, schema, legal control, application code, commit, push, or deployment
may change.
