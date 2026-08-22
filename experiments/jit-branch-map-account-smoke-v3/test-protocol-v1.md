# JIT prompt-change account rerun — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

Does the changed generic prompt produce a reference-valid JIT map that finds
all seven private map items and transfers them into one legally complete final?

## Design

The exact question, facts, sources, component, schema, stored draft, core
prompt, revision prompt, answer schema, candidate, and effort remain fixed.
Only `prompts/jit-branch-map.md` changes. The run makes one Luna Medium map and
one fresh Luna Medium unchanged revision. It makes no Sol call and creates no
comparator.

## Gate

The map must be non-empty parsed version 2 JSON, pass reference validation,
all seven map items, and all six map guards. The final must preserve the map,
pass all four prior answer guards, and contain no material unsupported rule,
invented fact, or source-boundary breach. Manual review is the endpoint. There
is no new absolute ranking or same-call contrast.

## Retry and scope

Retry only empty output or a retryable technical provider failure, at most
three attempts. Never retry a non-empty weak, incomplete, incorrect, or
structurally invalid map. Exclude Sol, comparators, other questions, models,
repetitions, application changes, commits, pushes, and deployment.
