# SQLite Adaptive Multi-Query Retrieval V1 — Test Protocol

Status: `frozen; not run`

## Decision and hypotheses

Decision question: Can `chatgpt / gpt-5.6-luna / medium` improve authority
retrieval by conducting several focused SQLite BM25 searches, inspecting exact
source text, and submitting a bounded source packet?

The primary hypothesis is that adaptive issue decomposition and neighboring
reads will recover authority that one full-question BM25 ranking misses. The
strongest rival is packet-planning or selection failure: Luna may find useful
text but fail to preserve all material branches in its final packet. A second
rival is query-to-retriever mismatch: even good plans may not cause lexical
BM25 to return useful passages.

## Experimental unit and contrast

There are four independent treatment sessions, one for each frozen question.
The matched control is the exact B0 packet in
`sqlite-issue-focused-query-v1`: original question, supplied known-law subset,
current 1,800-character chunks, SQLite FTS5 BM25, ten candidates, and the first
8,000 source characters.

Treatment receives the exact question, compact supplied-source index, and only
`list_sources`, `search_sources`, `read_source`, and `submit_packet`. It must
finish with exact source spans of at most 8,000 source characters. It cannot
produce a scored legal answer.

## Bounds and failure handling

Each attempt has at most six Luna calls, eight searches, four reads, and one
submission. Each search returns at most eight unchanged 1,800-character chunks;
each read returns at most 4,000 exact characters. Invalid operations return an
error and do not block later work. A technically usable non-empty packet is
preserved without retry. One second attempt is permitted only after a technical
provider, empty-output, or malformed-wrapper failure leaves no valid packet.
Weak planning, poor searches, bad selections, or an invalid model-submitted
packet are not retry reasons. Preserve both attempts.

All four sessions begin from isolated histories and may run concurrently. No
network research, semantic scorer, cross-encoder, hybrid, graph, legal-answer
call, judge, fallback model, or stronger model is permitted.

## Separation

Questions, source hashes, known-law subsets, control packets, model identity,
prompt, complete resolved initial prompts, tool contracts, response schema,
limits, schedule, runner, analyzer rules, and output paths freeze before calls.
Candidate code cannot read qrels or evaluator materials. All treatment packets
and complete call traces freeze before qrel analysis.

## Endpoints

Primary: macro mean required-authority recall in each final packet under the
frozen 80% cumulative interval-coverage rule.

Secondary: recall by question; all qrel transitions; selected-span precision;
unrelated-text rate; source diversity; packet characters; exact search queries;
reads; calls; reported tokens; latency; reported monetary cost; and technical
failures. Precision is the fraction of selected source characters overlapping
any question qrel. Unrelated-text rate is one minus that fraction. Source
diversity is the count of distinct selected source IDs.

## Advancement rule

Treatment advances only to repeated replication if mean recall exceeds B0 by
at least `0.10`, at least three questions improve, no question worsens, no
material recovered-to-missed transition occurs, at least one non-split unit is
newly recovered, every span has exact provenance, and all four packets are
valid. One run per question is not stability or production evidence.

Trace each important result through candidate input, model plan, searches and
reads, submitted packet, qrel evaluation, and matched B0 packet. Classify the
failure point as planning, retrieval, selection, intermediate-to-final
transfer, evaluation, or technical delivery.
