# H5 Full-Authority Claim-to-Authority Pilot — Manual Review

Status: complete. I read the source-coverage map, all three ledgers, all three
final answers, and all three blind judgments.

## Main finding

With complete candidate authority, the verifier repaired every required-item
defect found by the new blind judgments. Final answers had `27/27` correct
items, and no correct control item was lost.

This contrasts with H4, where missing FCRA authority caused the verifier to
withhold expected content. Complete source coverage appears to be a necessary
condition for this mechanism.

## Model findings

### Luna

Luna repaired the missing sufficient-information/actual-reason branch. It
reached `9/9` correct and gained `+4.85`. Its final answer was the strongest and
most careful about late-notice remediation and unavailable-report uncertainty.

### Gemini

Gemini repaired the initial 30-day alternatives rule and reached `9/9`
correct, gaining `+2.55`. It exceeded the 500-word limit at `533` words. It
also suggested a 15-to-30-day response period without authority for that range
and did not clearly distinguish a timely replacement notice from mitigation
after an expired deadline.

### DeepSeek

DeepSeek repaired the missing actual-other-reason branch and reached `9/9`
correct, gaining `+8.00`. The answer still had smaller defects: it said the
30-day clock "continues" without explaining that an expired clock means a
past violation; it stated the consumer-report fallback too broadly; and it
added E-SIGN and record-retention points outside the supplied packet.

The important transfer result is positive. Unlike H4, DeepSeek's final H5
answer carried the ledger's required rules into the answer.

## Required-item transitions

| Change | Count |
|---|---:|
| Correct stayed correct | `24` |
| Incorrect became correct | `1` |
| Missing became correct | `2` |
| Correct became incorrect or missing | `0` |

## Interpretation

The experiment supports this narrower hypothesis:

> A claim-to-authority ledger can improve procedural legal answers when the
> candidate receives complete authority for every evaluated rule.

It does not yet show general transfer across matters. This is one question and
one repetition. The cost is also substantial: two candidate calls used about
`3.8×` the latency of the one-call control.

## Decision

The frozen screen passes and supports one larger replication. It does not
support application integration or default use. A replication must start with
a proposition-level candidate-source coverage check for every selected matter.
