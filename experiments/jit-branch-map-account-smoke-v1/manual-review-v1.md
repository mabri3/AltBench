# JIT branch map account compilation smoke test — Manual Review, Version 1

Status: **complete; map does not pass the substantive gate**

## Review coverage

The reviewer read the complete candidate-visible question, all 19 source
records, the resolved prompt and schema, the raw Luna output, the parsed map,
and all validation findings. No answer or judge artifact exists because this
was a map-only test.

## Required branch review

| Item | Finding | Evidence in map | Result |
|---|---|---|---|
| Regulation B adverse action, exceptions, and 30-day timing | Correct | I1-B1 through I1-B4 | Pass |
| Regulation B written content, actual reasons, and separate score factors | Correct | I1-B5, I1-B6, X3, AC4 | Pass |
| FCRA permissible-purpose paths under A25 and A26, with calibrated cross-reference use | A25 is omitted. A26 is cited only in the adverse-action definition branch. The map never decides whether report access had a permissible purpose. | I2-B1; no A24 or A25 use anywhere | **Fail** |
| FCRA section 615(a), CRA details, 60-day report right, dispute right, and score fields | The section 615(a), CRA, dispute, and score fields are present. The 60-day free-report period is not preserved in the rule or answer checks. | I2-B2 through I2-B5 and AC3 | **Partial / fail** |
| Regulation V requires an APR increase; § 1022.74(b) is separate | Correct | I3-B1 through I3-B3, X4, X5 | Pass |
| Combined written notice keeps Regulation B reasons separate from FCRA score factors | Correct | I4-B1, X3, AC4, AC5 | Pass |
| Product controls are operational | Correct | I4-B2, I4-B3, AC5 | Pass |

## Guard review

All six guards pass. The map does not apply the Regulation V rule without an
APR increase. It does not categorically reject the A26 path. It does not add a
material fact. It does not substitute FCRA score factors for Regulation B
reasons. It does not use outside law or private review text. It remains a map,
not a user-facing answer.

## Schema review

The version 1 validator marked the map invalid because two short paraphrases
were not exact substrings of the cited source. Both branches were otherwise
traceable to supplied source IDs. This was a mechanical false rejection. It
did not identify the real coverage omissions above.

## Manual gate

Fail. The map missed the known permissible-purpose issue and the 60-day notice
detail. The generic JIT mapping hypothesis is not established by this sample.
