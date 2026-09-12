# Wave 1C Oracle Source Graph Applicability Probe — Resumable Audit-Driven Repair Loop — Origin

Status: **frozen for execution after no-call preflight**

## Decision at stake

Whether a strict source graph repaired from exact audit findings can pass all-supported eligibility and improve matched Luna Medium answers when the only changed intermediate is a graph-led applicability ledger.

## Discussion summary

V2 was a failed setup. Its packet closure work and 21 no-call tests passed, but
the first DENIAL audit call was stopped after more than five minutes. V2 had a
designing protocol, an incomplete execution manifest, and no complete
resumable runner. V3 fixes these defects. It reuses the exact V2 authority
packets after hash and closure verification. It does not use the V2 graph as
candidate input.

Reused packet hashes: DENIAL `ced41c2b09f15e000fb6eda1d0d0c944b1612d2530aa85d35bec8d0175720e71`; COUNTEROFFER `30e35ba4009b190b4dc42202569f278c2d3c16c41c784f933396b6f45c370665`; ACCOUNT `c1c0fbf8a0f62b317817fbe7a2bf4ad84e2a959d9f844d0a7bf778ebf9daf503`.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| V2 stopped audit | No audit result or hypothesis result exists | Strong setup evidence | Does not test graph quality |
| V2 no-call gate | Packet closure and 21 focused tests passed | Strong contract evidence | V2 was not executable-ready |

## Unresolved question

Whether the corrected resumable audit-and-repair lifecycle can produce passing graphs and a valid matched answer comparison.

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Resume V2 | V2 has incomplete execution artifacts and must remain historical. |
| Add a graph quality score | Eligibility is binary: every node and edge must be supported. |
