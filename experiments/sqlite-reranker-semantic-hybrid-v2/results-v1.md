# SQLite reranker, semantic, and hybrid comparison V2 — Results

Status: **complete; no treatment advances**

## Decision

Keep the unchanged BM25 ranking as the observed retrieval leader. Hybrid rank
fusion is second, but its mean required-authority recall within 8,000
characters is `0.211111`, below BM25's `0.283333`. Semantic ranking scores
`0.125000`. Cross-encoder reranking scores `0.080556`.

No treatment passes the frozen advancement rule. Do not test answer quality,
promote these exact methods, or default-enable either existing plugin from this
result. Stop this exact reranker, semantic scorer, and equal-weight fusion.

## Integrity

V2 reran both model-scored lanes from the frozen 444-chunk pool. It did not
reuse V1 output. R1 and S1 ran concurrently. S1 used the pinned cache under
strict offline mode. H1 was derived only after both outputs froze. Candidate
outputs froze before qrel access.

All 16 cells, 160 analyzed candidates, and 188 qrel-cell evaluations are
complete. Every candidate has valid source ID, offsets, exact text, text hash,
and unique cell identity. There were zero model API calls, paid calls,
replacements, exclusions, or scored-cell retries.

One deterministic builder invocation used system Python 3.9 and stopped before
writing output because the frozen script requires Python 3.10+. The unchanged
script then ran with the repository's Python 3.12 runtime. No candidate,
metric, or input changed.

## Absolute ranking

| Rank | Arm | Mean recall ≤8K | Mean R@10 | Mean returned chars |
|---:|---|---:|---:|---:|
| 1 | C0 BM25 | 0.283333 | 0.452778 | 16,284.25 |
| 2 | H1 RRF hybrid | 0.211111 | 0.436111 | 16,655.00 |
| 3 | S1 semantic | 0.125000 | 0.211111 | 16,382.75 |
| 4 | R1 cross-encoder | 0.080556 | 0.094445 | 16,269.25 |

BM25 leads both frozen recall endpoints. Hybrid nearly matches BM25 across all
ten complete candidates, but it places less useful text inside the first 8,000
characters.

## Results by question within 8,000 characters

| Question | C0 BM25 | R1 reranker | S1 semantic | H1 hybrid |
|---|---:|---:|---:|---:|
| W1C-DENIAL | 0.200000 | 0.066667 | 0.000000 | 0.200000 |
| W1C-COUNTEROFFER | 0.111111 | 0.055556 | 0.055556 | 0.111111 |
| RB-02 | 0.600000 | 0.200000 | 0.000000 | 0.200000 |
| FCRA-AN-01 | 0.222222 | 0.000000 | 0.444444 | 0.333333 |

R1 loses all four questions. S1 improves only FCRA and loses the other three.
H1 ties two questions, loses RB-02 by `0.400000`, and improves FCRA by
`0.111111`. No treatment is broad or consistent.

## Qrel transitions from BM25

| Treatment | Gains | Losses | Positive questions | Negative questions | Equal questions |
|---|---:|---:|---:|---:|---:|
| R1 cross-encoder | 1 | 8 | 0 | 4 | 0 |
| S1 semantic | 5 | 10 | 1 | 3 | 0 |
| H1 hybrid | 4 | 5 | 1 | 1 | 2 |

R1 gains denial FCRA score fields but loses eight previously recovered units.
S1 gains four FCRA notice units and one Regulation V exception, but loses ten
units, including core Regulation B reasons and staged-system authority. H1
keeps some semantic FCRA gains but loses both RB-02 reason units and two FCRA
score units.

## Named split units

None of C0, R1, S1, or H1 recovers any of the three named split evaluations in
the top ten or within 8,000 characters. Deeper availability did not make these
scorers promote the required combination of chunks.

## Frozen gate

| Treatment | Mean delta | At least +0.10 | Positive on 3+ | No negative question | Non-split gain | Advances |
|---|---:|---|---|---|---|---|
| R1 | -0.202777 | No | No | No | Yes | No |
| S1 | -0.158333 | No | No | No | Yes | No |
| H1 | -0.072222 | No | No | No | Yes | No |

## Mechanism findings

- **Verified:** the shared pool contains all qrels, so these losses are not
  caused by missing chunks.
- **Supported:** the tested scoring functions rank the frozen legal authority
  worse than unchanged BM25 for the primary endpoint.
- **Verified:** semantic ranking helps the FCRA-only question but harms every
  Regulation B question.
- **Verified:** equal-weight fusion reduces that semantic harm but does not
  remove it.
- **Unknown:** whether a legal-domain reranker, a shorter issue-focused query,
  another embedding model, or learned fusion would perform differently. This
  experiment does not distinguish those alternatives.

## Resources

R1 scored 392 input candidates across four questions. Its summed local scoring
time was `145,989.863` ms. S1 embedded 172 unique chunks once in `103,717.078`
ms; its four query-and-rank steps summed to `815.269` ms. The two lanes ran
concurrently. Hybrid fusion and merge were deterministic local operations.
Reported tokens and monetary cost were zero.

## Limits and next step

This is four previously tested questions, supplied known-law subsets, current
chunks, one general web cross-encoder, one small general embedding model, and
equal-weight reciprocal-rank fusion. It is a retrieval mechanism probe, not an
answer-quality or application-default test.

Do not continue by combining these same scorers differently without a new
diagnosis. The next useful work should inspect why BM25's successful legal
units score poorly under R1 and S1, then design one smaller discriminating
test. A reasonable candidate is an issue-focused query contrast using frozen
rankers, but that requires separate authorization and a predeclared query rule.
