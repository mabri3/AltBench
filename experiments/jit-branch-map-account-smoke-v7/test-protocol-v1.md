# JIT revision v3 frozen-map account rerun — Protocol

Status: **ready for no-call preflight**

## Decision question

Given the exact valid version 6 map, does revision prompt v3 preserve its
affirmative A25 permissible-purpose conclusion and produce a higher-quality
account answer without losing a correct item or breaching a guard?

## Design

Hold the exact version 6 question, facts, packet, source-free draft, valid map,
component, core prompt, answer schema, Luna Medium model, Sol Medium judge,
private items, guards, and score weights fixed. Change only the revision prompt
from version 2 to version 3.

Run one Luna revision and one absolute Sol score of any usable answer. Retry
only empty output or a retryable technical failure, at most three attempts. Do
not retry weak usable work. No new map, comparator, other question, other
candidate model, or repetition.

## Endpoints and rule

Report the absolute aggregate, five dimensions, six required items, four
guards, errors, omissions, citations, changed facts, latency, answer length,
tokens and cost when reported, and item transitions from the frozen version 6
answer. Separate cross-call score movement from item-level transfer evidence.

The prompt succeeds on this one-matter screen only if permissible purpose is
correct, no previously correct required item is lost, all four guards pass,
and no unsupported legal rule or invented fact is added.

