# CX-17 JIT plus verifier paired experiment — Origin

Status: **frozen**

## Product decision

Decide whether a verifier derived from the JIT branch map improves the legal
answer enough to justify further testing as a disabled experimental stage.

## User request

On 2026-08-23, the user authorized a run on CX-17 and its existing near
neighbors. Luna Medium is the processing model and Sol Medium is the judge.

## Prior evidence

Map prompt v10 plus revision v24 passed three adaptive CX-17-family batches,
but failed held-out N4 at 92 legal accuracy. Earlier AltBench work also showed
that a useful intermediate record can be lost during final revision. A
verifier can therefore help by checking both source-to-map support and
map-to-answer transfer. It can also repeat or amplify a map error.

## Bounded treatment

Reuse the six frozen questions, source packet, source-free drafts, controls,
and reference answers. Generate one fresh JIT map and answer per question.
Then generate a source-grounded verifier ledger and one ledger-guided final
revision. Compare the exact JIT answer with that final revision in the same
blind Sol Medium judgment.

## Boundary

The five derived questions are `experimental_coverage_only`. No new question,
answer key, lawyer review, Opus review, router, application integration,
prompt promotion, deployment, commit, or push is authorized.
