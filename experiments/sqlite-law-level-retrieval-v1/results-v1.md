# Swappable SQLite law-level retrieval probe — Results, Version 1

Status: **complete; does not advance**

## Decision

S1, the Oracle known-law SQLite arm, is the observed retrieval leader. Its mean
primary recall is `0.283333`, compared with `0.227778` for global SQLite and
`0.097222` for current lexical retrieval. It is not a consistent leader:
current lexical leads W1C-COUNTEROFFER, and S1 exceeds S0 on only FCRA-AN-01.

Do not promote or default-enable the plugin. Both SQLite arms are weak in
absolute terms. A documented chunk-boundary miss and severe 8,000-character
budget effects support one smaller chunking-versus-ranking probe before a
router, semantic retriever, graph, or answer replay.

## Integrity

All 12 planned result sets completed once. All 120 candidates passed exact
source-ID, offset, text, and text-hash validation. Eight SQLite calls used the
real `PluginCatalog` → `resolve_plugins` → `retrieval_candidates` path and
produced 28 host trace events. There were zero model calls, network calls,
retries, replacements, exclusions, missing cells, or protocol deviations.

- Raw results SHA-256: `dbd72e32edba89c61f633f2fa7b7ec536d191036342b79b1e031fd725725142a`.
- Host trace SHA-256: `1e31abda58c9744712d1b74e6beb2923a716192b8eeb76f7e906cd0cf780015f`.
- Analysis SHA-256: `ec7130cabe83b3e6247021771e286bd53f70c35caa53da5634407cf4483d5802` before this results-only update.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| 12 unique result sets | 12 | 12 | Pass |
| Exact candidate provenance | All candidates | 120/120 | Pass |
| No model or network calls | 0 | 0 | Pass |
| S0 above L0 | Positive mean primary recall delta | `+0.130556` | Pass, but mixed 2 positive/2 negative |
| S1 above S0 | Positive mean primary recall delta | `+0.055555` | Pass, but only 1 positive/3 equal |
| Adequate absolute retrieval | No numeric promotion gate; inspect all metrics | Leader `0.283333` | Does not advance |

## Absolute retrieval ranking

| Rank | Configuration | Recall ≤8K chars | R@1 | R@3 | R@5 | R@10 | P@10 | MRR | Unrelated rate |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | S1 SQLite known-law Oracle | 0.283333 | 0.080556 | 0.241667 | 0.283333 | 0.452778 | 0.300000 | 0.833333 | 0.700000 |
| 2 | S0 SQLite global | 0.227778 | 0.080556 | 0.213889 | 0.255555 | 0.286111 | 0.225000 | 0.800000 | 0.775000 |
| 3 | L0 current lexical global | 0.097222 | 0.000000 | 0.000000 | 0.013889 | 0.097222 | 0.150000 | 0.604167 | 0.850000 |

S1 has the strongest full metric profile. Its absolute recall remains low.

## Consistency by matter and model

| Question | L0 | S0 | S1 | Question leader |
|---|---:|---:|---:|---|
| W1C-DENIAL | 0.000000 | 0.200000 | 0.200000 | S0/S1 tie |
| W1C-COUNTEROFFER | 0.166667 | 0.111111 | 0.111111 | L0 |
| RB-02 | 0.000000 | 0.600000 | 0.600000 | S0/S1 tie |
| FCRA-AN-01 | 0.222222 | 0.000000 | 0.222222 | L0/S1 tie |

S1 does not lead every matter. There is no model dimension because the probe
used no model.

## Paired causal contrasts

| Contrast | Mean primary delta | Positive | Negative | Equal | Interpretation |
|---|---:|---:|---:|---:|---|
| S0 minus L0 | +0.130556 | 2 | 2 | 0 | SQLite improves the mean but is not consistent. |
| S1 minus S0 | +0.055555 | 1 | 0 | 3 | Law narrowing removes material FCRA noise only in this set. |

The S1-S0 primary gain occurs entirely on FCRA-AN-01 (`+0.222222`). At 10
candidates, that question improves from `0.111111` to `0.777778`. The other
three primary cells are equal. W1C-COUNTEROFFER has no law-filter contrast
because its frozen route includes all three laws and therefore all 13 sources.

## Required items and critical errors

S0 gained on W1C-DENIAL and RB-02, but lost on W1C-COUNTEROFFER and
FCRA-AN-01. S1 recovered the FCRA-AN-01 global-SQLite loss but did not exceed
L0 there. All qrel gains, losses, and partial overlaps are reviewed in
`manual-review-v1.md`.

## Resource measurements

| Arm | Mean returned chars | Mean elapsed ms | Total plugin-process ms | Mean chunks indexed |
|---|---:|---:|---:|---:|
| L0 | 9,000.00 | 1,604.837 | 0 | n/a |
| S0 | 16,199.50 | 137.162 | 544.141 | 172 |
| S1 | 16,284.25 | 86.742 | 342.786 | 111 |

Tokens and monetary cost were zero. Manual review covered 120 candidates and
141 question-arm qrel evaluations. These resource facts did not determine the
retrieval ranking.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Long chunks consume the 8K budget | FCRA-AN-01 S0/S1 | All qrels present in selected sources | S1 retrieved five additional qrels at ranks 7-10 | Primary S1 counted 2/9; R@10 counted 7/9 | S1 filtering changed rank, not chunk size | Missing authority | Verified |
| Fixed windows cut operative units | Denial L0, RB-02 L0, FCRA L0 | Exact qrels verified | Returned windows partially overlapped targets | Coverage ratios were 57%, 57%, and 18% | SQLite fully retrieved some corresponding spans | Ranking miss alone | Verified boundary contribution |
| Global-law noise suppresses FCRA | FCRA-AN-01 S0 | All FCRA qrels in global corpus | Non-FCRA and mortgage-score chunks ranked above core duties | Primary 0/9 | S1 primary 2/9 and R@10 7/9 | Query lacks FCRA terms | Supported law-filter effect |
| Most SQLite misses lack overlap | All questions | Every qrel mapped to plugin chunks | Top candidates often covered neighboring provisions | Most false negatives had zero overlap | S1 only partly repairs one question | Chunking explains all misses | Contradicted |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Global SQLite improves retrieval | S0 primary recall above L0 | Mean `+0.130556`; large RB-02 gain | Two negative cells | Supported on mean; inconsistent |
| Known-law narrowing removes noise | S1 above S0 | FCRA primary `+0.222222`, R@10 `+0.666667` | Three primary ties | Supported for FCRA only |
| Current plugin is adequate | Strong absolute recall | S1 leads all metrics | S1 primary recall is only `0.283333` | Rejected |
| Chunk boundaries contribute to misses | Partial or split authority units | Three qrels cross plugin chunks; several lexical windows are partial | Most misses have no overlap | Supported but incomplete cause |

Separate verified observations, supported causes, plausible causes, contradicted
causes, and unknowns.

## Where the method went wrong

The setup and execution stayed valid. The measurement exposed two design
limits rather than invalidating the run. First, three operative qrels cross a
plugin chunk boundary. Second, ten 1,800-character candidates can return about
16,000 characters while the primary endpoint scores only the first 8,000.
This correctly measures budgeted retrieval, but it makes rank and chunk length
interact. The next probe must change only chunking while keeping the SQLite
ranker, query, sources, qrels, and budget fixed.

## Limits

This is four previously tested consumer-credit questions, one frozen 13-file
corpus, one deterministic run, and one exact-qrel instrument. There is no model,
judge, legal-answer quality result, unseen-question evidence, learned router,
semantic comparison, or application-default evidence. S1 is an Oracle ceiling,
not a deployable selector.

## Next step

Run one no-model matched chunking probe. Keep SQLite FTS5, BM25, queries,
sources, law subsets, qrels, result limit, and 8,000-character budget fixed.
Compare the current 1,800-character chunks with generic legal-paragraph or
subparagraph chunks that do not use qrels. Improvement on the three split
qrels and on FCRA primary recall supports chunking as the next correction. No
improvement, with target chunks still ranked below budget, falsifies chunking
as the main cause and points to query/ranking work.

Do not promote the plugin. Do not build the learned router yet: even the
known-law Oracle arm is weak. Do not add semantic retrieval, reranking, graph,
cross-reference expansion, or answer replay before the smaller chunking
contrast.
