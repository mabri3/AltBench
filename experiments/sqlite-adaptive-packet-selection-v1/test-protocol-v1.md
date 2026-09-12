# SQLite Adaptive Packet Selection V1 — Test Protocol

Status: `frozen; not run`

## Decision and hypotheses

Decision question: Can one selection-only `chatgpt / gpt-5.6-luna / medium`
call per question preserve the stored adaptive-retrieval gains while correcting
the material intermediate-to-final transfer loss?

The primary hypothesis is that Luna can use a complete frozen candidate pool,
the stored B0 packet, and the stored A1 packet to build a better 8,000-character
packet without new retrieval. The budget-feasibility rival predicts that no
adequate packet exists in the stored material. The model-selection rival
predicts that an adequate Oracle packet exists, but Luna omits unique authority
or fails its final coverage check.

## Stage 1 — private feasibility gate

Before private analysis, form non-overlapping exact atomic units only from
stored B0 spans, all successful adaptive BM25 results, and all accepted
adaptive reads. Unit boundaries come only from those stored span boundaries.
Validate source IDs, offsets, exact text, hashes, and allowed source subsets.

After `selectable-units-v1.json` freezes, a separate private analyzer may read
the 47 exact prior qrels. It enumerates every subset of qrel-overlapping units
within 8,000 characters. The conservative adequate-packet rule requires every
exact qrel recovered by B0 or A1, explicitly requires
`RB-02:RB-STAGED-SYSTEM`, and requires recall at least equal to A1 for each
question. This is stricter than a subjective material-only screen.

If any question lacks an adequate packet, stop without model calls. Oracle unit
IDs and private calculations never enter candidate inputs.

## Stage 2 — selection-only treatment

Run Stage 2 only after Stage 1 passes. B0 and A1 are exact stored packets and
are not rerun. S1 receives the exact question, stored B0, stored A1, and every
frozen selectable unit. There are no search or read tools. Luna returns one
ordered unit-ID list. The runner validates IDs, uniqueness, and the 8,000-
character limit, then reconstructs exact text from frozen units.

There is one independent primary call per question. The four calls may run
concurrently. A weak valid packet is preserved without retry. One retry is
allowed only after a provider, empty-output, or malformed-wrapper technical
failure produces no valid packet. Fabricated IDs, duplicate IDs, or an
over-budget selection are treatment failures and are not retry reasons.

## Endpoints

Primary: macro mean qrel recall under the unchanged 80% cumulative interval-
coverage rule. Compare stored B0, stored A1, and new S1.

Secondary: recall by question; exact B0→S1 and A1→S1 transitions; all gains and
losses; manual review of every recovered→missed unit; three named split units;
`RB-02:RB-STAGED-SYSTEM`; precision; unrelated-text rate; packet characters;
source diversity; calls; latency; reported tokens; reported cost; failures;
and exact provenance.

## Advancement rule

S1 advances only to repeated adaptive-retrieval replication if Stage 1 passes,
S1 equals or exceeds A1 recall on every question, S1 has no material loss
against B0 or A1, S1 recovers `RB-02:RB-STAGED-SYSTEM`, S1 preserves A1's broad
improvement over B0, and all four packets are valid with exact provenance.

This one-run-per-question probe cannot establish stability or production
readiness.

## Boundaries

No new retrieval, query, chunk, rank, source, route, graph, router, semantic
model, reranker, legal answer, judge, application change, plugin change,
Harness change, dependency, commit, push, or deployment is allowed.

## Preserved procedural deviation

During initial schema orientation, the root agent read only the private qrel
container keys and four per-question counts before the selectable-unit output
existed. It did not read qrel IDs, labels, source IDs, offsets, text, or hashes.
The builder has no private-data path, and focused tests prove that all unit
boundaries and bytes derive only from allowed stored inputs. This departure is
reported and does not change the predeclared construction algorithm.
