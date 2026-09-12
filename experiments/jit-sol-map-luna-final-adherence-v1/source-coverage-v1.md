# Sol High Map to Luna Medium Final Adherence — Source Coverage, Version 1

Status: **pass before calls**

## Coverage and reuse

This experiment reuses the exact six questions, candidate-visible authority
packets, private required items, guards, and reference records that passed the
source and separation gate in `jit-luna-map-terra-final-adherence-v1`.
Changing the map model does not change the scored legal universe.

| Cell | Candidate packet | Private controls | Coverage |
|---|---|---|---|
| W1C-ACCOUNT sensitivity | Frozen account packet | Frozen account items and guards | Pass |
| W1C-COUNTEROFFER strict | Frozen counteroffer packet | Frozen counteroffer items and guards | Pass |
| FC-18 strict | Frozen FC-18 packet | Frozen FC-18 items, guards, reference | Pass |
| FC18-N2 strict, two map versions | Frozen FC18-N2 packet | Frozen FC18-N2 items, guards, reference | Pass |
| FC18-N1 strict | Frozen FC18-N1 packet | Frozen FC18-N1 items, guards, reference | Pass |

## Candidate separation

- Map and final messages contain no private item, guard, or reference text.
- Treatment final messages receive only the fresh Sol map generated from
  candidate-visible material.
- Judge material does not enter candidate stages.
- No held-out answer is used.

FC18-N1 and FC18-N2 remain `experimental_coverage_only`. This is a process
probe, not lawyer-reviewed legal truth.

## Gate

Pass, subject to automated leakage and hash checks during freeze preparation.
