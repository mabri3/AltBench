# JIT reference-contract repair account rerun — Protocol

Status: **ready for no-call preflight**

## Decision question

Does the repaired map contract let the exact account JIT path reach a usable
final answer, and what is that answer's absolute legal-quality grade?

## Hypothesis and rivals

Primary hypothesis: separate fact references for gaps and non-blocking
reference diagnostics prevent wrapper compliance from suppressing usable map
work, allowing revision v2 to produce a gradeable final.

Rivals: the map can still omit permissible purpose; revision can still lose a
correct branch; or revision can add unsupported content. A malformed or empty
map can reduce context but must not prevent a best-effort answer attempt.

## Frozen design

Hold the exact version 5 question, fixed facts, 19-source packet, stored draft,
map prompt, revision v2 prompt, core prompt, answer schema, Luna Medium model,
Sol Medium judge, private items, guards, and scoring weights fixed. Change only
the component contract and the run rule needed for graceful degradation.

Run one Luna map logical call. Retry only empty output or a retryable technical
failure, at most three attempts. Do not retry weak usable work. Pass every
readable map to revision and record unknown-reference warnings. If the map is
unreadable or empty after the allowed attempts, send an explicit unavailable-
map diagnostic and still make one Luna revision call from the draft, facts,
and authority. Grade any usable final once with Sol. No comparator, other
answer, other question, other model, or repetition.

## Endpoints and screen

Report the absolute weighted aggregate, all five dimension scores, all six
required-item states, all four guard states, errors, omissions, citations,
changed facts, map review, calls, latency, tokens and cost when reported, and
answer length.

The final passes the one-matter screen only if all six required items are
correct, all four guards pass, and manual review finds no unsupported legal
rule, invented fact, or source-boundary breach. The absolute score remains a
reported observation even if the screen fails.

