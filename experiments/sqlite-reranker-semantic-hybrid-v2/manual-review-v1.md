# SQLite reranker, semantic, and hybrid comparison V2 — Manual Review

Status: **complete**

## Review coverage

Reviewed all 16 result cells, 160 returned candidates, 188 qrel-cell
evaluations, every primary gain and loss, all four question profiles, and the
three named split evaluations. `qrel-review-v1.json` preserves the full detail
omitted from the primary summary JSON. All candidate provenance is exact.

## Treatment review

### R1 cross-encoder

R1 is negative on every question. It gains only
`W1C-DENIAL:FCRA-SCORE-FIELDS`. It loses eight C0 recoveries, including the
principal-reasons and actual-factors units for denial and RB-02. Because the
input pool included BM25 ranks 1–128 and the prior diagnostic placed every
qrel's 80% point by rank 108, candidate absence does not explain these losses.

### S1 semantic

S1 shows a law-family split. It improves FCRA-AN-01 from `0.222222` to
`0.444444` within budget, gaining notice trigger, score cross-reference, CRA
content, and report rights. It drops denial to zero and RB-02 to zero. It also
loses core Regulation B and Regulation V units. This is not a broad gain.

### H1 hybrid

H1 is the best treatment. It preserves C0's denial and counteroffer primary
recall and improves FCRA-AN-01 to `0.333333`. It still lowers RB-02 from
`0.600000` to `0.200000`. Equal-weight fusion therefore reduces but does not
solve the semantic scorer's Regulation B harm.

## Named split review

All 12 named qrel-arm evaluations remain missed. No treatment returns the
combination of exact chunks needed to reach 80% for Regulation B adverse-
action content or Regulation V score content in its top ten.

## Loss review

The treatment-caused losses are real under the frozen instrument. Candidate
text and intervals match the source pool, and the same 80% interval and
8,000-character rules were recomputed independently. No loss is caused by a
missing source, changed chunk, malformed candidate, or evaluator-only law.

The experiment supports scorer mismatch with the target legal units. It does
not establish why the general models assign those scores. Model training
domain, long-query handling, and legal-unit granularity remain plausible but
untested causes.

## Manual decision

Confirm the frozen decision: C0 BM25 is the observed leader. No treatment
advances. Stop the exact cross-encoder, semantic model, and equal-weight hybrid.
Do not run answer quality or promote a plugin from these results.
