# Wave 1C v2: Combined Regulation B and FCRA VALL smoke — Results, Version 1

Status: **complete**

## Decision

The combined materials are eligible for the later routing-only test. They are
not ready for product promotion. Mean VALL quality was **81.917** across three
usable answers. The source package was complete for every scored item, but the
verifier missed material supplied branches in all three matters. The account
answer breached the permissible-purpose guard.

## Integrity

- Candidate: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: `gpt-5.6-sol / medium`.
- Completed: 3 drafts, 3 verifiers, 3 revisions, and 3 judgments.
- Attempts: 9 candidate and 3 judge. No retries, provider errors, timeouts,
  malformed wrappers, missing cells, or replacements.
- All three final revisions are nonempty and reviewable. The manual audit
  corrects one inconsistent judge `answer_usable=false` field without changing
  that judgment's scores or findings.
- Frozen input hashes passed before every run phase.

## Absolute quality

| Matter | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| W1C-DENIAL | 85.900 | 84 | 84 | 88 | 86 | 92 |
| W1C-COUNTEROFFER | 80.950 | 82 | 69 | 92 | 76 | 93 |
| W1C-ACCOUNT | 78.900 | 78 | 72 | 82 | 80 | 91 |
| **Mean** | **81.917** | **81.333** | **75.000** | **87.333** | **80.667** | **92.000** |

Communication and practical usefulness were strongest. Coverage was weakest.
The 6-point legal-accuracy range and 15-point coverage range show meaningful
matter variation at `n=3`; no stability claim is made.

## Required items and critical errors

| State | Count |
|---|---:|
| Correct | 8 |
| Partial | 9 |
| Not addressed | 2 |
| Incorrect | 0 |
| Guards passed | 11 |
| Guards breached | 1 |

The breach is the missing 15 U.S.C. § 1681b permissible-purpose check in the
account answer. Other repeated misses were the complete CRA disclaimer and
complete notice-content enumeration.

## Cause evidence

| Error | Input coverage | Verifier evidence | Final evidence | Cause status |
|---|---|---|---|---|
| Missing account permissible purpose | A24-A26, R8, matched C16-C17, P5 all delivered | Not identified | Not addressed; guard breached | Verified verifier selection failure |
| Missing specific-terms exception | A19, R5, C6 delivered | Not identified | Not addressed | Verified verifier selection failure |
| Incomplete CRA disclaimer/dispute right | A5-A6 and R2 delivered in all applicable packets | Not completely identified | Omitted across answers | Verified verifier coverage failure |
| Major source-free draft errors | Authority absent by design | Correctly identified in counteroffer and account | Most were repaired | Verified draft weakness with successful repair |
| Generic denial reasons replace exact values | Exact facts and Reg B aids delivered | Suggested generic labels | Exact values lost | Verified revision loss prompted by ledger wording |

No systematic corpus error was found. The first common failure is that the
verifier did not exhaust the required branches in the large combined context.
The revision usually followed the verifier: it repaired identified errors and
preserved omissions that were not identified.

## Resources

| Measure | Observed |
|---|---:|
| Successful calls | 12 |
| Candidate input tokens | 138,268 |
| Candidate output tokens | 9,608 |
| Candidate total tokens | 147,876 |
| Candidate latency | 55.344 seconds |
| Judge latency | 243.985 seconds |
| Total recorded model latency | 299.328 seconds |
| Run wall time | About 307 seconds |
| Final answer words | 499; 386; 526 |
| Combined packet characters | 86,537; 102,837; 91,532 |
| Estimated packet tokens | 21,635; 25,710; 22,883 |
| Preparation time before run | About 404 seconds from experiment creation to first call |
| Total time to decision | About 14 minutes |
| Reported monetary cost | Not provided by candidate or judge interfaces |

The full question-specific packets had complete required-source recall by
construction. No packet outside the frozen reference route was delivered.
Runtime and context size do not discount the quality result.

## Hypothesis disposition

| Hypothesis | Observation | Status |
|---|---|---|
| Passed combined materials can support usable answers. | 3/3 usable; mean 81.917. | Supported |
| A systematic corpus defect blocks routing. | Every miss had candidate-visible authority and reviewed aids. | Contradicted |
| Source-free draft anchoring is the main limit. | Verifier repaired many draft errors, but missed supplied branches. | Partly supported, not primary |
| Context selection or transfer is the first common failure. | Missed branches were present but not identified; revisions preserved them. | Supported |

## Limits

This is one sample per matter, one candidate model, one judge, and three issue
families. There is no Raw comparison, repetition, outside-lawyer answer review,
or causal estimate. The packets include complete reference routes and are much
larger than a later routed packet should be.

## Next step

The next planned test is Wave 2A routing only: route labeled questions from
packet-index text without answer calls. The key observation is whether a small
index selects every required packet, especially PK-PERMISSIBLE and the
counteroffer exception packet, without loading unrelated material. Wave 2A is
not authorized by this result and must not start without user direction.
