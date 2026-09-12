# W1C Oracle Source Graph V3 — Test Protocol

Status: **frozen after no-call preflight**

## Question and hypothesis

Questions and fixed facts are exactly those in
`experiments/w1c-oracle-source-graph-v1/inputs/questions-v1.json` for
W1C-DENIAL, W1C-COUNTEROFFER, and W1C-ACCOUNT. Candidate-visible authority is
the exact reused V2 packet named in `v3-config.json`. Private required items
and guards are the exact V1 evaluator controls and never enter candidate calls.

Primary hypothesis: an all-supported source graph plus a fresh applicability
ledger improves the matched Luna Medium final answer without reducing
accuracy, coverage, source support, or guard performance.

Rivals: graph construction may fail source closure; strict audit repair may not
reduce defects; the ledger may not transfer to the final; or the graph may add
no quality beyond fresh Sol High analysis.

## Models and arms

- Initial graph, repair, audit, and control analysis: `chatgpt / gpt-5.6-sol / high`.
- Treatment ledger: `chatgpt / gpt-5.6-sol / high`.
- Final answer: `chatgpt / gpt-5.6-luna / medium`.
- Blind judge: `chatgpt / gpt-5.6-sol / medium`.

Control sends exact question/facts and the exact authority packet to a fresh
Sol High structured analysis, then sends that analysis to Luna Medium.
Treatment sends the same inputs to a fresh Sol High applicability ledger that
also receives the passing graph, then sends that ledger to Luna Medium. Final
prompt, schema, question, facts, authority, output limits, and judge are held
constant. Each arm has isolated history.

## Graph eligibility and repair

The graph schema is strict. Nodes and edges have `additionalProperties: false`.
Every node and edge review has an ID, status (`supported`, `revise`, or
`reject`), finding ID, reason, required change, and exact authority anchors.
An audit may request `required_additions`; each addition must name a stable ID,
kind, reason, anchors, and the existing item that requires it. New graph IDs
are valid only when named in that field. Every supported prior node and edge
must remain byte-for-byte identical. Only the immediately preceding graph and
audit may enter a repair.

One initial graph and at most three genuine repairs are allowed per question.
Every version is audited. Only a graph with every node and edge supported is
eligible. Stop after two consecutive repairs do not reduce the defect set, a
supported item changes, an unauthorized item is added, source closure fails,
or the maximum is reached.

## Attempts, retries, and timeout

Each call uses `run-v3/<call-key>/attempt-N/`. Messages and schemas alone are
not completion. A completed attempt must have non-empty model output, valid
JSON, and schema validation. Incomplete attempts are preserved as stopped or
interrupted and never overwritten. Resume reuses only completed valid attempts
and starts the next attempt number. A weak but usable result is never replaced.

The coarse emergency timeout is 15 minutes per provider call. Retry only for
timeout, connection failure, rate limit, provider unavailable, empty output, or
malformed output under the frozen rule. All retries and errors are append-only.

## Answer and evaluation

Answer calls run only for passing graphs. The blind judge randomizes neutral
Candidate A/B labels, scores each independently, then compares them. Dimensions
are legal accuracy 30%, material issue coverage 25%, practical usefulness and
actionability 20%, source support and traceability 15%, and communication
quality 10%. Report all five dimensions, weighted aggregate, every required
item and guard, material errors, graph-to-ledger adherence, intermediate-to-
final adherence, calls, tokens, latency, and answer length after each pair.

## Maximum calls

Per question: up to 4 graph builds, 4 audits, 2 intermediate calls, 2 finals,
and 1 judge. Maximum total: 24 graph calls and 15 answer/judge calls. A failed
graph receives no answer calls. No paid call is permitted before the manifest
verifies every execution-critical artifact and all no-call tests pass.

## Exclusions and limits

This test does not decide production defaults, legal truth beyond the frozen
source and reviewed controls, lawyer approval, model stability beyond three
matters, or general graph coverage. It excludes application changes,
promotion, replication, commits, pushes, deployment, and outside review.
