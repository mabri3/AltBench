# JIT branch-map revision v2 account rerun — Protocol

Status: **ready for no-call preflight**

## Decision question

On the exact `W1C-ACCOUNT` input, does the updated JIT revision v2 path produce
a legally complete final answer, including FCRA permissible purpose, without
adding unsupported law or facts?

## Hypothesis and rivals

Primary hypothesis: if a valid map identifies a supported branch that affects
the analysis or recommendation, revision v2 will preserve it in the final.

Rivals: the stochastic map can omit the branch; the map can be structurally
invalid; or the final can still lose a correctly mapped branch.

## Frozen design

Hold the version 4 map prompt, component, resolved input, official packet,
stored draft, Luna model and effort, answer schema, Sol model and effort,
private items, guards, and scoring weights fixed. Change only the revision
prompt to the user-updated `jit-branch-map-revision-v2.md`.

Run one Luna map. If it passes version 2 reference validation, run one Luna
revision. If that returns a usable answer, run one Sol absolute grade. No
comparator, other answer, other question, or repetition.

## Endpoints and rules

Report the absolute weighted aggregate; all five dimension scores; all six
required-item states; all four guard states; legal errors, omissions,
citations, and changed facts; map items and guards; calls; latency; tokens and
cost when reported; and answer length.

The final passes the one-matter screen only if all six required items are
correct, all four guards pass, and manual review finds no unsupported legal
rule, invented fact, or source-boundary breach. The absolute grade remains a
reported result even if the screen fails.

Retry only empty output or a retryable technical failure, with at most three
attempts. Do not retry non-empty structurally invalid maps or weak usable work.
If an invalid map stops the path, preserve a failed upstream run and make no
revision or judge call.

