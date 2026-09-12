# Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison — Results, Version 1

Status: **failed execution; no quality result**

## Decision

V1 produced no Medium-versus-Max quality result. One Max verifier completed.
Four Max verifiers reached the provider's 600-second timeout. The frozen
runner did not recognize the exact phrase `timed out` as retryable, so the
pre-registered retry did not occur. The remaining calls were cancelled before
revisions or judgments completed.

V1 is excluded from quality analysis. It is superseded by the independent,
fresh V2 run. No V1 output was pooled into V2.

## Integrity

The 195-artifact freeze and no-call preflight passed. Ten verifier calls
started. One returned usable schema-valid text, four timed out, and five were
cancelled. No revision or judge wave completed.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Complete Max arm | 10 verifiers and 10 finals | 1 verifier only | Fail |
| Complete paired evaluation | 10 judgments | 0 | Fail |
| Quality ranking | Complete paired cells | None | Not available |

## Quality, items, and causal contrast

No absolute ranking, item transition, guard transition, paired effect, or
consistency claim exists. The partial verifier output is diagnostic execution
evidence only.

## Resource measurements

Ten verifier calls started. One completed, four reached 600 seconds, and five
were cancelled. Tokens and cost were not reported. The incomplete call set is
not compared with Medium resource use.

## What went wrong

The first runner used five concurrent Luna Max calls and a 600-second timeout.
Max calls were much slower than the Medium precedent. The retry matcher
recognized `timeout` but not the provider's exact `timed out` text, so the
frozen transient retry did not run. Continuing the incomplete run would not
have produced a valid paired experiment.

## Limits

This is an execution failure, not legal-quality evidence. It says nothing
about Max answer quality, the two legal families, the judge, or transfer to
other questions.

## Next step

The replacement V2 run started all candidate calls fresh. It used concurrency
two, a 1,200-second timeout, and a retry matcher that includes `timed out`.
See `../w1c-neighbor-oracle-vall-luna-max-v2/results-v1.md`.
