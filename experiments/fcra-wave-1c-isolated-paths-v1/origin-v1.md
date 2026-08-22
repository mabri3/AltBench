# Wave 1C isolated legal paths versus combined VALL — Origin

Status: **frozen**

## Decision at stake

Decide whether a configuration-defined, separate-law analysis and verification
flow produces better combined Regulation B, FCRA, and Regulation V answers than
the current combined VALL verifier baseline.

## Discussion summary

The first combined-law Wave 1C runs showed errors where similar names hid
different legal mechanisms. Examples included Regulation B adverse action,
FCRA adverse action, and FCRA permissible purpose. The user proposed treating
each law's rules, casebook, and playbook as an independent block, verifying each
block, and combining the blocks only at the end. On 2026-08-20, the user
authorized the smallest implementation and fresh runs with GPT Luna and Gemini
3.7 Flash, with Sol Medium as judge.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Wave 1C combined VALL v3 | Luna VALL scored 94.300; Gemini VALL scored 87.867. New material errors remained. | Frozen six-cell replication with blind Sol scoring and manual review. | It did not isolate legal paths. |
| Wave 1B question-first v5 | The corrected FCRA and Regulation V aids passed both validators and independent legal review. | Exact-source and authored-aid gates passed. | Regulation B remained a separate material set. |
| Packet inspection | Combined VALL packets contain all laws and all selected aids in one 12,555–14,880-word context. | Direct file measurement. | Size alone does not prove the error cause. |

## Unresolved question

Does separate-law analysis, same-law verification, and controlled integration
reduce cross-law collisions for all three Wave 1C matters and both target
models?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Add more cross-references to every rule | It may increase the same mixed-law context that we are testing. |
| Change the main AltBench application | The current evidence only requires an experiment-local probe. |
| Test one question only | The user authorized all three issue families, and the failure may depend on the legal branch. |
