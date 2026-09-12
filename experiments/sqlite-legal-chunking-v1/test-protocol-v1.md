# SQLite legal-structure chunking probe — Test Protocol, Version 1

Status: **frozen; not run**

## Decision question

Does legal paragraph or legal subparagraph chunking materially improve
required-authority recall over the current 1,800-character chunker when the
SQLite BM25 ranker and all retrieval inputs remain fixed?

## Decision objective and target population

- Objective: identify whether chunking is a primary, secondary, or unsupported
  cause of the prior retrieval failure. No legal answer is generated.
- Target matters: W1C-DENIAL, W1C-COUNTEROFFER, RB-02, and FCRA-AN-01.
- Target models: none. This is a deterministic no-model mechanism probe.
- Source-selection condition: reuse the exact supplied known-law subsets from
  the prior S1 arm for every chunker. W1C-COUNTEROFFER therefore still uses all
  three laws and all 13 sources.
- Observed retrieval-leader rule: highest mean per-question required-authority
  recall within the first 8,000 returned source characters. Break an exact tie
  with recall at 10, then precision at 10.
- Consistency rule: report every question. A treatment is broad only if it
  clears the material-improvement gate below.

## Primary hypothesis

At least one legal-structure chunker will improve mean primary recall by at
least `0.10`, improve at least three of four questions, cause no question-level
recall loss, and recover at least one non-split qrel that the current chunker
misses.

The `0.10` threshold is 14% of the current arm's `0.716667` remaining recall
headroom. The breadth and no-loss conditions prevent one short or repeated
authority unit from deciding the result.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Chunking is only a secondary boundary problem. | Structured chunks recover one or more of the three split qrels, but all net gains stay within that set and the broad gate fails. | Exact split-unit transition table plus non-split transitions. |
| Query construction or BM25 rank is the main problem. | Structured chunks do not clear the broad gate and do not produce a clean split-only gain. | Per-question recall and qrel transitions under identical queries and source subsets. |
| Smaller units only move more text under budget. | Recall rises because more short candidates fit, without better ranks for legal authority. | Report rank, returned characters, budget position, and qrel coverage for every hit. |
| A new implementation changes more than chunking. | The new current-mode control differs from the frozen prior S1 candidates. | Mandatory byte-level control-parity preflight. |

## Experimental unit and eligibility

The experimental unit is one question-chunker result set. There are four
frozen, previously tested questions, three chunkers, and one deterministic
retrieval per cell: 12 cells total. Repetitions are not scored. These matters
test the mechanism; they do not establish new-question legal generalization.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| C0-current-1800 | Exact current chunk algorithm and 1,800-character maximum, through the proposed experiment plugin. | Control. |
| P1-legal-paragraph | Split at deterministic top-level legal paragraph boundaries; preserve each complete paragraph where possible; use the frozen current hard-split fallback only when one paragraph exceeds 1,800 characters. | Boundary rule only. |
| S1-legal-subparagraph | Split at deterministic legal paragraph and nested subparagraph markers; preserve each complete subparagraph where possible; use the same fallback only when one unit exceeds 1,800 characters. | Boundary granularity only. |

The implementation must use a new, disabled experiment plugin, proposed ID
`sqlite-legal-chunking`. It must not modify the frozen
`sqlite-law-retrieval` plugin. All three modes must share one code path for
query tokenization, SQLite FTS5 schema, BM25 ordering, tie-breaking, result
serialization, and provenance.

`legal-boundary-grammar-v1.md` fixes the exact regular expressions and
precedence rules. They are law-neutral and were written before implementation
and before inspecting source text at the named qrel spans. A structured
boundary cannot drop legal text, duplicate, reorder, normalize, or rewrite
source text. Blank-line separators follow the explicit grammar rule.

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Questions and facts | Exact `questions-v1.json` hash from `sqlite-law-level-retrieval-v1`. |
| Candidate authority | Exact 13 source files and hashes from the prior experiment. |
| Law selection | Exact prior `routes-v1.json`: denial Reg B+FCRA; counteroffer Reg B+FCRA+Reg V; RB-02 Reg B; FCRA-AN-01 FCRA. |
| Qrels | Exact 47 qrels and 80% interval-coverage rule from the prior experiment. |
| Query construction | Exact current stop words, tokenization, deduplication, and OR expression. |
| Ranker and tie-break | SQLite FTS5 `bm25(chunks)`, ascending rank, source order, then start offset. |
| Result and budget | Ten candidates; reuse the prior analyzer's exact 8,000-character rule, including truncation of the boundary candidate when it crosses the budget. |
| Other aids, draft, history | None. |
| Provider, model, effort, judge | None. |

## Source and evaluator gate

All 47 qrels retain the exact candidate-source coverage recorded in
`source-coverage-v1.md`. The plugin and runner cannot read qrels, required
items, Oracle packets, prior outputs, or results. Raw candidates and host
traces must freeze before the analyzer reads private qrels.

## Primary endpoint and planned analysis

- Primary endpoint: mean binary required-authority-unit recall within the
  first 8,000 returned source characters, macro-averaged over four questions.
- Primary contrasts: P1 minus C0 and S1 minus C0.
- Named diagnostic endpoint: recovered status, rank, coverage, and budget
  position for:
  - `W1C-DENIAL:RB-ADVERSE-CONTENT`;
  - `W1C-COUNTEROFFER:RBP-SCORE-CONTENT`;
  - `RB-02:RB-ADVERSE-CONTENT`.
- Secondary endpoints: recall and precision at 1, 3, 5, and 10; MRR;
  unrelated-chunk rate; relevant-source diversity; returned characters;
  chunks indexed; index and query latency; and exact provenance.
- Report positive, negative, and equal question cells for both contrasts.
  Four fixed matters do not support a general statistical claim.
- Report every qrel transition. Gains on the two repeated adverse-content
  qrels count as two matter-specific evaluations but one distinct authority
  span; show both counts.

## Evaluation

There is no model judge or blind answer pair. The frozen analyzer uses the
same private exact-span qrels and coverage rules as the prior probe. Manual
review audits all 12 result sets, all candidates, every qrel transition, every
partial overlap, all treatment-caused losses, and the three named split units.

## Failure, retry, and replacement rules

- Usable result: a result set with valid exact-source candidates, including an
  honest empty list.
- Unusable result: missing cell, invalid source ID or offset, changed candidate
  text, overlap or gap in a source partition, malformed plugin response,
  control-parity failure, or incomplete trace.
- Failure: stop the setup or run. No automatic retry.
- Replacement and exclusion: none. Preserve the failed attempt and do not pool
  a repaired version.
- If C0 candidates differ from the frozen prior S1 candidates for any question
  after ignoring timing fields and plugin identity, classify V1 as a failed
  setup. Do not run P1 or S1.

## Expected resources

Resource measures are descriptive and have no decision weight.

| Item | Expected |
|---|---:|
| Model calls | 0 |
| Network calls | 0 |
| Retrieval result sets | 12 |
| Plugin processes | 16: four pre-freeze control-parity probes plus 12 scored cells. |
| Tokens | 0 |
| Monetary cost | 0 |
| Manual review | All candidates and 141 qrel-cell evaluations |

## Decision and stopping rules

Apply the first matching rule to the best structured arm:

1. **Broad material improvement:** mean primary recall delta is at least
   `+0.10`; at least three of four question deltas are positive; no question
   delta is negative; and at least one newly recovered qrel is outside the
   three named split evaluations. Keep that chunker as a disabled experimental
   option and seek separate authorization for a matched answer-quality test.
2. **Secondary chunking problem:** the broad gate fails; at least one named
   split evaluation changes from missed to recovered; no qrel changes from
   recovered to missed; and every net new recovery is one of the three named
   split evaluations. Record chunking as secondary. Do not continue chunking
   work; test query construction or reranking next.
3. **No useful chunking improvement:** every other valid result. Stop chunking
   work. Treat ranking or query selection as the next main hypothesis.

If both structured arms satisfy the same rule, select the observed retrieval
leader by the frozen ranking rule. A failed setup produces no mechanism result.
No result can promote a product default or a router.

## Authorized scope

Authorized: the disabled experiment plugin, focused tests, four deterministic
control-parity probes, freeze, 12 deterministic scored cells, analysis, manual
review, and control-plane updates. Not authorized: source or qrel changes,
automatic retries, application-host or starter-Harness changes, dependencies,
model or network calls, answer replay, promotion, commit, push, deployment,
deletion, or changes to the completed prior experiment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Prior source-to-score coverage identified by exact artifact and hash.
- [x] Legal marker grammar pre-registered before implementation and before
  source-text inspection at named qrel spans.
- [x] Source partitions prove exact non-separator coverage for every mode.
- [x] Candidate/evaluator separation verified in code and paths.
- [x] C0 parity with prior S1 passes on all four questions.
- [x] Twelve-cell schedule and expected process counts reconcile.
- [x] Exact plugin, inputs, scripts, settings, and output paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen; not run`.
