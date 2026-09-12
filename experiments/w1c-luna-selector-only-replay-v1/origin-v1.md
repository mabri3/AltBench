# W1C Luna Selector-Only Replay V1 — Origin

Status: **ready for no-call preflight**

## Decision at stake

Decide whether one fresh Luna Medium comparison can select the legally better
of two exact stored answers after an earlier verifier treatment helped one
Wave 1C matter and harmed two others.

## Discussion summary

On September 1, 2026, the user proposed a three-agent pattern: one answer, one
challenge, and one Luna agent that chooses the answer a lawyer would most
likely use. The user then asked to make the probe faster by reusing old failed
tests and running only the final selection step, especially where a later
answer became worse.

The nearest clean record is
`experiments/fcra-wave-1c-independent-law-verifier-v1/`. It already contains
two exact Luna Medium answers for each original Wave 1C combined-law matter,
one blind paired Sol Medium judgment per pair, and complete manual review.
The treatment harmed denial and account review but improved counteroffer.

## Prior evidence

| Matter | Control | Statement A | Delta | Frozen preferred answer |
|---|---:|---:|---:|---|
| W1C-DENIAL | 94.750 | 88.250 | -6.500 | control |
| W1C-COUNTEROFFER | 81.350 | 90.650 | +9.300 | Statement A |
| W1C-ACCOUNT | 91.650 | 89.050 | -2.600 | control |

Manual review confirmed all three pair directions. Denial and account contain
treatment-caused material legal errors. Counteroffer contains a material
repair with remaining omissions.

## Unresolved question

Can a fresh Luna Medium selector recover the frozen preferred answer in all
three pairs when it sees the question, fixed facts, complete clean official
authority, and the two answers under new neutral labels?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Generate new answers and a new challenge | It adds calls and answer variance that are not needed to test selection. |
| Reuse near-neighbor drafts and finals | Several original drafts lack same-call blind scores, so the target answer is less clean. |
| Add another Sol judge | The exact answer pairs already have same-call blinded profiles and complete manual review. |
| Let the selector merge or rewrite | That would test synthesis, not selection, and could discard correct content. |

