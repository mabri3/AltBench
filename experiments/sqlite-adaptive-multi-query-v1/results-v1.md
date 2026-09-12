# SQLite Adaptive Multi-Query Retrieval V1 — Results, Version 1

Status: **complete — adaptive retrieval leads, but does not advance**

## Decision

Adaptive retrieval is the absolute retrieval leader. Mean required-authority
recall increased from `0.283333` to `0.583333`, an exact change of `+0.300000`.
It improved all four questions. Mean span precision increased from `0.199500`
to `0.397423`.

The treatment does not advance to a repeated replication. It fully retrieved,
then omitted, the material `RB-02:RB-STAGED-SYSTEM` authority unit. This fails
the frozen no-material-loss gate. The result is useful but is not stable or
production-ready.

## Recall by question

| Question | B0 BM25 | A1 adaptive | Change |
|---|---:|---:|---:|
| W1C-DENIAL | 0.200000 | 0.533333 | +0.333333 |
| W1C-COUNTEROFFER | 0.111111 | 0.333333 | +0.222222 |
| RB-02 | 0.600000 | 0.800000 | +0.200000 |
| FCRA-AN-01 | 0.222222 | 0.666667 | +0.444445 |
| **Mean** | **0.283333** | **0.583333** | **+0.300000** |

## Advancement rule

| Gate | Required | Observed | Result |
|---|---|---|---|
| Mean recall change | At least +0.10 | +0.300000 | Pass |
| Questions improved | At least 3 of 4 | 4 of 4 | Pass |
| Questions worsened | None | None | Pass |
| Material authority loss | None | One: `RB-02:RB-STAGED-SYSTEM` | **Fail** |
| Non-split gain | At least one | 15 non-split gains | Pass |
| Exact provenance | Every span | Every span verified | Pass |
| Valid packets | 4 of 4 | 4 of 4 | Pass |

The numeric gate passed. The complete advancement rule failed because the
manual no-material-loss gate failed.

## Authority-unit transitions

There were 47 paired transitions:

| Transition | Count |
|---|---:|
| recovered → recovered | 8 |
| missed → recovered | 16 |
| missed → missed | 21 |
| recovered → missed | 2 |

### All 16 gains

- `W1C-DENIAL:RB-COMPLETE-TIMING`
- `W1C-DENIAL:FCRA-NOTICE-TRIGGER`
- `W1C-DENIAL:FCRA-SCORE-CROSSREF`
- `W1C-DENIAL:FCRA-CRA-CONTENT`
- `W1C-DENIAL:FCRA-REPORT-RIGHTS`
- `W1C-COUNTEROFFER:RB-ACTION-TIMING`
- `W1C-COUNTEROFFER:FCRA-NOTICE-TRIGGER`
- `W1C-COUNTEROFFER:FCRA-SCORE-CROSSREF`
- `W1C-COUNTEROFFER:FCRA-CRA-CONTENT`
- `W1C-COUNTEROFFER:RBP-GENERAL-CONTENT`
- `RB-02:RB-COMPLETE-TIMING`
- `RB-02:RB-ADVERSE-CONTENT`
- `FCRA-AN-01:FCRA-NOTICE-TRIGGER`
- `FCRA-AN-01:FCRA-SCORE-CROSSREF`
- `FCRA-AN-01:FCRA-CRA-CONTENT`
- `FCRA-AN-01:FCRA-REPORT-RIGHTS`

### Both losses

- `W1C-COUNTEROFFER:RBP-COVERAGE`: exact-qrel loss, but not a material rule
  loss. The final packet contained the substantially overlapping applicability
  rule in 12 C.F.R. § 1022.72(a).
- `RB-02:RB-STAGED-SYSTEM`: material loss. The full authority was present in
  intermediate results with coverage `1.0`, but the model omitted it from the
  final packet.

## Named split authority units

| Unit | B0 coverage | A1 coverage | Result | Failure stage |
|---|---:|---:|---|---|
| `W1C-DENIAL:RB-ADVERSE-CONTENT` | 0.000000 | 0.000000 | missed → missed | Intermediate-to-final transfer; intermediate coverage 1.000000 |
| `W1C-COUNTEROFFER:RBP-SCORE-CONTENT` | 0.000000 | 0.149505 | missed → missed | Partial retrieval or selection |
| `RB-02:RB-ADVERSE-CONTENT` | 0.000000 | 1.000000 | missed → recovered | Recovered |

Adaptive search recovered one of the three named split units. It did not solve
the split-unit problem consistently.

## Search and read trace

### W1C-DENIAL

Searches:

1. `adverse action notice completed application 30 days reasons principal reasons credit score key factors separate notice combine document`
2. `credit score adverse action notice numerical score key factors number of inquiries separate principal reasons FCRA notice`
3. `adverse action based on consumer report notice timing application denied creditor FCRA`
4. `Regulation B record retention applications adverse action notices records 25 months`
5. `§ 1002.9(a)(1) completed application 30 days written adverse action notice specific reasons creditor name address federal agency`
6. `§ 1681g(f)(1) credit score disclosure key factors number of inquiries date score range contact information`
7. `§ 1002.12(b)(1) 25 months application adverse action records notification specific reasons`

Source reads: none.

### W1C-COUNTEROFFER

Searches:

1. `completed application counteroffer acceptance action taken notice unfavorable terms consummation`
2. `adverse action counteroffer applicant accepts creditor notice`
3. `section 615(a) adverse action notice credit report reasons consumer report`
4. `risk-based pricing notice materially less favorable substantial proportion most favorable APR same type loan`
5. `risk-based pricing notice before consummation contents credit score exception`
6. `Regulation B record retention applications adverse action notices preserve records`

Source reads:

- `FULL02` 0–6200 — rejected because it exceeded 4,000 characters.
- `FULL08` 1500–3700 — accepted.
- `FULL12` 0–6800 — rejected because it exceeded 4,000 characters.
- `FULL03` 1200–4700 — accepted.

### RB-02

Searches:

1. `automated system adverse action notice reasons principal factors credit report not used application denied`
2. `adverse action notice specific reasons principal reasons factors relied upon Regulation B`
3. `record retention application adverse action notice records automated decision Regulation B`
4. `credit information report score not obtained adverse action notice requirement`
5. `creditor required to obtain credit report or use particular information application automated system may consider relevant information Regulation B`
6. `creditor may use any information obtained and may choose not to obtain credit report adverse action Regulation B`
7. `completed application automated processing adverse action notice 30 days specific reasons`

Source reads:

- `FULL01` 6374–8500 — accepted.
- `FULL02` 4446–8446 — accepted.
- `FULL02` 12096–16096 — accepted.
- `FULL03` 1342–4708 — accepted.

### FCRA-AN-01

Searches:

1. `adverse action notice consumer report credit score principal reasons adverse action key factors inquiries numerical credit score`
2. `numerical credit score adverse action notice score factors adverse factors number of enquiries 1681g(f)(1) (f)(2)`
3. `consumer report adverse action notice timing written electronic oral 1681m(a)`
4. `records retain preserve consumer report adverse action notice reasonable procedures compliance user consumer report`
5. `permissible purpose credit application consumer report records application purpose 1681b`

Source reads:

- `FULL08` 0–5500 — rejected because it exceeded 4,000 characters.
- `FULL07` 15305–18850 — accepted.
- `FULL05` 7000–8500 — accepted.
- `FULL06` 0–2500 — accepted.

## Failure location

Of the 23 authority units still missed by A1:

- 15 had full intermediate coverage and were omitted from the final packet.
  These are verified intermediate-to-final transfer failures.
- One had partial intermediate coverage. This is a partial retrieval or
  selection failure.
- Seven had no exact intermediate coverage. These remain planning or
  query-to-retriever failures. The frozen trace does not support a narrower
  causal claim for all seven.

The evaluation completed correctly. No failure occurred in qrel scoring or
transition recomputation.

## Precision, packet size, and sources

| Question | A1 chars | Precision | Unrelated rate | Source diversity |
|---|---:|---:|---:|---:|
| W1C-DENIAL | 7,564 | 0.506081 | 0.493919 | 3 |
| W1C-COUNTEROFFER | 7,699 | 0.488635 | 0.511365 | 7 |
| RB-02 | 7,792 | 0.229723 | 0.770277 | 3 |
| FCRA-AN-01 | 6,683 | 0.365255 | 0.634745 | 2 |
| **Mean** | **7,434.5** | **0.397423** | **0.602576** | — |

B0 mean precision was `0.199500`. B0 mean unrelated-text rate was `0.800500`.

## Resources and integrity

| Question | Calls | Searches | Reads | Packet chars | Session latency |
|---|---:|---:|---:|---:|---:|
| W1C-DENIAL | 3 | 7 | 0 | 7,564 | 43.747 s |
| W1C-COUNTEROFFER | 3 | 6 | 4 | 7,699 | 59.986 s |
| RB-02 | 4 | 7 | 4 | 7,792 | 37.348 s |
| FCRA-AN-01 | 5 | 5 | 4 | 6,683 | 55.265 s |
| **Total** | **15** | **25** | **12** | **29,738** | **196.347 s summed** |

The sessions ran concurrently. The longest session was 59.986 seconds. All
four packets were valid on attempt 1. No model fallback, retry, legal-answer
call, judge call, or network call occurred. Three oversized read requests were
rejected by the frozen tool limit; each session continued.

The provider returned latency only. It did not return token or monetary-cost
metrics for these calls. Tokens and cost are therefore **unavailable**, not
zero.

Every selected span was reconstructed from the frozen source using its source
ID and offsets. Exact text and SHA-256 hashes matched. The 94 qrel-cell results
and all 47 transitions passed independent recomputation. The focused suite
passed: `9 passed`.

The full repository suite passed: `167 passed`. The frontend production build
passed. A browser demo was not run because no application behavior changed.

## Limits

This is one adaptive run for each of four questions. It is not stability
evidence. Luna was given the correct law subset. Therefore, the result is an
upper-bound retrieval test, not evidence that a working law router exists.
The experiment does not measure legal-answer quality.

## Next step

Do not repeat this treatment unchanged. If another experiment is authorized,
change only final packet selection. Reuse the stored intermediate candidate
pool and test whether an 8,000-character packet can preserve the important
retrieved units, especially `RB-02:RB-STAGED-SYSTEM`, without reducing recall.
This would separate packet-budget feasibility from the model's coverage check.
Do not add a scorer, graph, router, semantic model, or larger architecture for
this result.

## Simple explanation

The model found many better pages. Then it forgot to put some important pages
in the final folder. One forgotten page was important enough to fail the rule.
The next useful test is about packing the folder, not finding a new cabinet.
