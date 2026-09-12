# Swappable SQLite law-level retrieval probe — Origin

Status: **frozen; not run**

## Decision at stake

Decide whether a small repository-local SQLite FTS5 retriever improves exact
authority retrieval over AltBench's current lexical retriever, and measure how
much a correct law-level source subset can improve the same unchanged plugin.
This is a retrieval mechanism probe. It cannot promote an application default.

## Discussion summary

The full-clean Luna experiment supplied all 13 complete Regulation B, FCRA,
and Regulation V sources to four questions. All required law was present, but
the final answers still made selection and application errors. The later
rule-family boundary audit found that several questions need more than one
process or law route. The W1C source-graph probes did not produce a reusable
three-question graph result. The user then authorized the bounded handoff
`sqlite-law-level-retrieval-experiment.handoff-prompt.md` on 2026-08-24.

The priority is to separate two small causes before adding a learned router,
semantic retrieval, graph retrieval, or answer replay: retrieval ranking over
the full corpus, and upstream selection of the correct law set.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `jit-luna-four-question-full-clean-context-v1` | All required authority was present, but answer errors remained. | Direct four-question run. | It did not measure retrieval. |
| `jit-rule-family-router-boundary-audit-v1` | Six of eight old families contain multiple process routes. | Complete no-model audit. | It did not test a working router. |
| `w1c-oracle-source-graph-v3` | Only counteroffer reached a supported graph; control led 92.0 to 88.5. | Preserved terminal record. | No pooled three-question graph result. |
| Existing plugin host | A ready `retriever` command can be discovered, resolved, invoked, and provenance-checked. | Focused host and Memory tests. | Technical readiness is not quality evidence. |

## Unresolved question

Does SQLite FTS5 improve required-authority recall without law filtering, and
does correct law-level narrowing remove material retrieval noise?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Learned multi-label router | Test only if the Oracle known-law arm exceeds global SQLite. |
| Different chunking | Test only after a documented chunk-boundary miss. |
| Semantic, cross-encoder, graph, or cross-reference expansion | These add factors before the smallest lexical contrasts are known. |
| Answer replay | Retrieval must first show useful recall and exact provenance. |
