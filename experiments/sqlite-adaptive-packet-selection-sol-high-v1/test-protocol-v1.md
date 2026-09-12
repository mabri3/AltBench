# SQLite Adaptive Packet Selection Sol High V1 — Test Protocol, Version 1

Status: **frozen before treatment calls**

## Decision question

Did Luna Medium fail because selection requires greater model capability, or
because free-form selection is inadequate?

## Experimental unit and arms

The units are `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, and `FCRA-AN-01`.

- B0: stored original-query BM25 packet.
- A1: stored adaptive-retrieval packet.
- L1: stored Luna Medium selection packet. No new call.
- H1: one fresh independent `chatgpt / gpt-5.6-sol / high` selection call.

The primary matched contrast is H1 minus L1. H1 minus A1 and H1 minus B0 are
secondary. The only changed factor is selector model and effort.

## Held constant

Reuse the exact prior questions, B0 and A1 packets, 160 selectable units,
selection prompt, complete resolved messages, structured-output schema, source
IDs, offsets, text, hashes, 8,000-character limit, qrels, 80% interval-coverage
rule, and feasibility result. Do not rebuild or improve any input.

The prior prompt-construction review remains applicable because the prompt and
resolved candidate-visible messages are byte-for-byte reused.

## Separation and execution

H1 may see only the exact question, B0 packet, A1 packet, and selectable units
that L1 saw. It may not see qrels, authority labels, Oracle or feasibility
choices, evaluator packages, scores, answer keys, or Luna selections.

Four primary calls run concurrently. Output is one ordered unit-ID list. The
runner rejects fabricated IDs, duplicates, and packets over 8,000 characters.
It reconstructs exact frozen source text and provenance. A weak valid packet is
not retried. One retry is allowed only when a technical failure produces no
valid packet, and both attempts must remain in the trace.

## Evaluation

Freeze all four H1 packets and then combine them with stored B0, A1, and L1.
Apply the exact private qrels and interval calculations. Report recall,
precision, unrelated-text rate, characters, all gains and losses, all three
named split units, `RB-02:RB-STAGED-SYSTEM`, calls, latency, tokens, and cost.
Tokens or cost not returned are unavailable, not zero. Manually review every
H1 recovered-to-missed transition against B0, A1, and L1.

## Decision rule

`selection capability supported` requires H1 to equal or exceed A1 recall on
every question, cause no material loss against B0 or A1, recover staged-system
authority, preserve broad improvement over B0, and produce four exact valid
packets. Passing recommends a separate repeated pipeline test, not stability.

If H1 improves substantially over L1 but fails a gate, call it the observed
selection leader and do not advance. If H1 fails similarly to L1, stronger
capability alone fails and the next discriminating test is a candidate-visible
issue-to-unit ledger. If H1 is worse, retain A1 and stop escalation.

## Expected resources and boundaries

Expected: four primary selector calls, at most four technical retries, 16
packet cells, 188 qrel-cell evaluations, and 141 paired transitions. There are
no retrieval, legal-answer, judge, network, application, plugin, dependency,
commit, push, or deployment actions.
