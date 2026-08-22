# JIT branch map account compilation smoke test

Status: **complete; does not pass promotion gate**

## Decision

Determine whether the standalone JIT component can generate one structurally
valid, source-grounded, legally useful branch map before AltBench tests the map
inside an answer workflow.

## Scope

One Luna Medium call receives the clean stored `W1C-ACCOUNT` question, six
fixed facts, and deterministically split source units. It receives no draft,
answer, human guide, private checklist, judge material, or other question.
There is no Sol call and no application integration.

## Result

The one Luna call produced useful JSON but missed the separate FCRA
permissible-purpose issue and the 60-day free-report detail. The version 1
exact-quote gate also rejected two useful paraphrases. The live component was
simplified to version 2 after the frozen run. No second model call ran.

Read `results-v1.md` and `manual-review-v1.md` first.
