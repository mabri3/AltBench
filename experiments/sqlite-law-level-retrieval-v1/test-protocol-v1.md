# Swappable SQLite law-level retrieval probe — Test Protocol, Version 1

Status: **frozen; not run**

## Decision question

Which tested retriever has the highest required-authority recall on the four
frozen questions, and how much of any gain comes from law-level source
narrowing rather than the SQLite ranker itself?

## Decision objective and target population

- Objective: rank retrieval configurations. No legal answer is generated.
- Target matters: W1C-DENIAL, W1C-COUNTEROFFER, RB-02, and FCRA-AN-01.
- Target models: none. This is a deterministic no-model probe.
- Observed retrieval-leader rule: highest mean required-authority recall under
  the first 8,000 returned source characters. Break an exact tie with recall
  at 10, then precision at 10. Report all metrics even when a tie-break applies.
- Consistency rule: report every question. Do not call the leader consistent
  if another arm has higher primary recall on any question.

## Primary hypothesis

SQLite FTS5 over all sources has higher mean primary recall than current
lexical retrieval. Correct known-law narrowing gives a further recall gain.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Chunking, not ranking, drives a SQLite difference. | Misses cluster at qrel/chunk boundaries. | Manual boundary audit of every false negative. |
| Law narrowing only removes low-ranked noise. | S1 improves precision but not primary recall. | Compare S1 and S0 recall and precision per question. |
| Retrieval is already complete. | All three arms have equal strong recall. | Absolute metrics show no useful headroom. |
| The query lacks authority terms. | All lexical arms miss the same units. | Inspect false negatives against exact public question terms. |

## Experimental unit and eligibility

The experimental unit is one question-arm result set. There are four frozen
previously tested questions, three arms, and one deterministic retrieval per
cell. Repetitions are not scored. The questions are mechanism probes, not new
legal generalization evidence.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| L0-current-lexical-global | Existing `_lexical_candidates`, all 13 sources, 10 results. | Control. |
| S0-sqlite-plugin-global | Frozen SQLite plugin through the real host, all 13 sources, 10 results, 1,800-character chunks. | Retriever and chunking. |
| S1-sqlite-plugin-known-law | Same plugin, settings, query, manifest, and host call; supplied question-specific law subset. | Source subset only versus S0. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact copies from the full-clean freeze. |
| Candidate authority | Exact 13 source files and hashes from the same freeze. |
| Other aids | None. |
| Draft or history | None. |
| Provider, model, effort | None. |
| Calls and output budget | One deterministic retrieval; at most 10 candidates. |
| Evaluator | Exact private qrels, fixed 80% coverage and precision rules. |

## Source and evaluator gate

All qrels must pass `source-coverage-v1.md`. The plugin and runner cannot read
qrels, required items, guards, Oracle packets, prior answers, or results.

## Primary endpoint and planned analysis

- Primary endpoint: mean binary required-authority-unit recall under the first
  8,000 returned source characters.
- Secondary endpoints: recall and precision at 1, 3, 5, and 10; MRR;
  unrelated-chunk rate; relevant-source diversity; provenance; characters;
  process latency; and chunks indexed.
- Main contrast: S0 minus L0.
- Oracle law-selection contrast: S1 minus S0.
- Slices: all four questions separately. There is no model slice.
- Uncertainty: report positive, negative, and zero paired cells. Four fixed
  matters do not support a general statistical claim.

## Evaluation

There is no judge and no blind answer pair. The analyzer sees private qrels
only after raw outputs and host traces are frozen. Manual review audits every
qrel, false positive, false negative, and boundary effect. S1 is labeled an
Oracle ceiling and not a working router.

## Failure, retry, and replacement rules

- Usable result: a result set with valid exact-source candidates, including an
  honest empty list.
- Unusable result: missing cell, invalid source ID, invalid offset, changed
  text, malformed plugin response, or incomplete trace.
- Failure: stop the setup or run. No automatic retry.
- Replacement and exclusion: none. Preserve failure and do not pool a repair.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Model calls | 0 |
| Network calls | 0 |
| Retrieval result sets | 12 |
| SQLite plugin processes | 8 |
| Tokens | 0 |
| Monetary cost | 0 |
| Manual retrieval review | All 12 cells and all qrels |

## Quality selection and stopping rule

Rank absolute retrieval metrics first. S0 above L0 supports a global SQLite
gain. S1 above S0 supports testing a real multi-label router. Equal strong S0
and S1 parks routing for this corpus. Weak SQLite arms trigger a ranking versus
chunking probe. Complete strong arms move the next test downstream. Any source,
qrel, host-contract, separation, or provenance failure is a failed setup with
no hypothesis result. The plugin is not promoted or default-enabled.

## Authorized scope

Authorized: the new plugin directory, this new experiment directory, focused
tests, 12 deterministic retrieval cells, analysis, manual review, and required
control-plane updates. Not authorized: application-host or starter-Harness
changes, dependencies, model or network calls, existing experiment changes,
promotion, commit, push, deployment, or deletion.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] No-model and no-network boundary verified.
- [x] Plugin host envelope dry-probed.
- [x] Twelve-cell schedule verified.
- [x] Expected process counts reconcile.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen; not run`.
