# FC18-N2 Required Controls ReAct Loop — Terra — Protocol v1

Status: **frozen before calls**

## Decision question

For Terra Medium and Terra High on the frozen `FC18-N2` required-controls
input, does mandatory counterargument exhaustion improve absolute answer
quality and prevent the stored direct-collection reversal relative to the
same adaptive plan-and-work loop?

## Design

Four independent cells run concurrently: Medium adaptive, Medium
counterargument, High adaptive, and High counterargument. Each cell receives
the same fixed question, source-free draft, correct stored JIT map, official
packet, core prompt, loop prompt, and state schema. The only within-effort
change is the mandatory counterargument instruction and completion gate.

Each cell uses at least 6 and at most 20 candidate calls. One call is one loop
cycle. The final answer is part of a cycle. At cycle 20, the host requires a
best-effort answer and records any unsatisfied normal gate.

## Hypotheses and rivals

| Hypothesis | Supporting result | Falsifying result |
|---|---|---|
| Counterargument exhaustion prevents the direct-collection reversal. | Treatment passes G2 and improves accuracy without new material harm. | Treatment repeats G2 or creates new material harm. |
| Adaptive iteration alone is sufficient. | Both arms preserve the map and have similar profiles. | Treatment uniquely repairs a control error. |
| More cycles only amplify the selected branch. | Both arms repeat or strengthen the reversal. | A loop changes the wrong conclusion before finalization. |
| Result is effort-specific. | Treatment direction differs between Medium and High. | Direction and item changes are similar. |

## Evaluation

One blind four-candidate Sol Medium judgment scores each final independently,
then ranks all four and compares treatment against adaptive within each
effort. It receives the exact official packet plus the private reference, six
required items, and three guards. The main review checks every final, loop
state, and judgment.

Report absolute aggregate and all five dimensions first. Then report items,
guards, material errors, matched contrasts, cycle traces, calls, retries,
latency, available usage, and answer length.

## Failure policy

A non-empty schema-valid state is usable. Retry only empty output or a
transient connection, timeout, rate, quota, 429, or 5xx failure, up to three
attempts for the affected cycle. Preserve all attempts. Never replace weak
usable work. A technical no-answer is not a legal-quality zero.

## Scope and limits

Expected candidate calls are 24 to 80. Expected judge calls are one. This is a
one-question diagnostic mechanism probe. `FC18-N2` is a generated process
probe with `experimental_coverage_only` materials. No result is
lawyer-reviewed legal truth, ordinary-run evidence, a general model ranking,
or an application-default decision.
