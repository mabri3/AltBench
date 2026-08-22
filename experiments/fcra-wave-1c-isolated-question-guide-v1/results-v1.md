# Wave 1C isolated question guide — Results, Version 1

Status: **failed setup; no hypothesis result**

## Decision

Do not run this frozen version. The isolation gate found a foreign question ID
in the reused `FCRA-AN-01` candidate authority packet. No quality leader or
guide effect can be reported.

## Integrity

The five guides, three-arm schedule, Luna Medium candidate, Sol Medium judge,
and 15 planned calls froze. The first preflight attempt found an unavailable
optional schema package. After replacing that dependency with local structural
validation, the second attempt found that the frozen `FCRA-AN-01` authority
packet starts with `# W1C-DENIAL — fcra analysis packet`. This packet was also
used by the prior stored FCRA control and multi-entry result. Candidate calls:
`0/10`. Judge calls: `0/5`. No output, retry, replacement, or deviation exists.

## Frozen gates

| Gate | Required | Observed | Result |
|---|---|---|---|
| Source and stored-answer parity | Exact prior files | Passed hash checks | Pass |
| Question isolation | No foreign question ID, exact question, or fact | Foreign `W1C-DENIAL` ID in `FCRA-AN-01` authority | **Fail** |
| Models and calls | Luna Medium, Sol Medium, 15 successes | Frozen; no calls made | Not reached |

## Cause

This is a verified setup defect in the preexisting FCRA single-law packet. Its
operative legal text is FCRA material, but its heading names another benchmark
question. Ignoring the heading would weaken the user-required isolation gate.
Correcting it only for the new arm would break source parity with both stored
comparators.

## Limits

The gate stopped before candidate work. There is no evidence about whether
isolated guide content repairs the prior degradation.

## Next decision needed

Either create a new version limited to the three combined-law matters, or
correct the FCRA packet and regenerate all FCRA comparator arms under the same
corrected source. Do not pool either repair with this failed setup.
