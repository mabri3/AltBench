# Luna JIT with supplied full Regulation B, Regulation V, and FCRA texts — Results, Version 1

Status: **failed input-size gate; no legal-quality result**

## Decision

The complete three-file packet cannot be used unchanged in the current JIT
active-context path. Every Luna map input exceeded the provider's hard
1,048,576-character limit. Source reduction or external source access is
required before a wider multi-question test can run.

This result establishes a delivery limit, not a legal-quality failure. No map,
answer, or judge score exists.

## Integrity

- Source coverage passed for all 30 required items and 14 guards.
- The frozen bundle contained only the three user-supplied files.
- Four map calls started in parallel and were rejected on attempt 1.
- The errors were marked non-retryable. No retry or replacement occurred.
- No revision or judge call ran because no usable map or answer existed.
- No missing answer was converted into a zero score.

## Input-size result

| Question | Actual characters | Maximum | Excess | Excess rate |
|---|---:|---:|---:|---:|
| W1C-DENIAL | 1,076,327 | 1,048,576 | 27,751 | 2.58% |
| W1C-COUNTEROFFER | 1,076,512 | 1,048,576 | 27,936 | 2.60% |
| RB-02 | 1,075,852 | 1,048,576 | 27,276 | 2.54% |
| FCRA-AN-01 | 1,076,713 | 1,048,576 | 28,137 | 2.61% |

## Judge dimensions

Not available. There were no final answers to score.

| Question | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| W1C-DENIAL | — | — | — | — | — | — |
| W1C-COUNTEROFFER | — | — | — | — | — | — |
| RB-02 | — | — | — | — | — | — |
| FCRA-AN-01 | — | — | — | — | — | — |

## What the result means

The raw legal texts contain enough law, but the packet plus question, facts,
source metadata, map prompt, and schema does not fit the provider request.
At least 28,138 characters must be removed merely to fit the largest observed
map input. That is not a safe operating target: the revision stage must also
carry the generated map and stored draft. A practical reduced packet needs
more headroom.

The result supports reducing the active packet or keeping full files outside
active context behind bounded read/search operations. It does not show how
much legal quality changes after either repair.

## Cause classification

| Layer | Evidence | Finding |
|---|---|---|
| Input availability | All scored provisions were present. | Missing authority is contradicted. |
| Delivery | Provider returned exact `input_too_large` errors for all four maps. | Verified primary failure. |
| Selection, application, transfer | No generation occurred. | Unknown and untested. |
| Evaluation | No final existed and no judge ran. | Correctly not scored. |

## Next discriminating test

Create one new frozen condition that keeps all three source files unchanged in
the filing cabinet but sends only complete issue-relevant sections to active
context. Preserve v24/v19, questions, facts, drafts, Luna Medium, judge, and
one-run schedule. The result would show whether a bounded section packet fits
and preserves legal quality. Do not trim only 28,138 characters arbitrarily;
that would provide too little revision-stage headroom and could remove law
without a coverage plan.
