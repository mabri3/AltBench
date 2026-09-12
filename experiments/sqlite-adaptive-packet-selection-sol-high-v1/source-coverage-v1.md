# SQLite Adaptive Packet Selection Sol High V1 — Source Coverage, Version 1

Status: **pass by exact frozen reuse**

This experiment does not build new authority or qrels. It reuses the exact
questions, B0 and A1 packets, selectable units, qrels, 80% rule, and feasibility
record from `sqlite-adaptive-packet-selection-v1`. All 40 hashes in that
experiment's complete manifest were verified before this experiment was made.

## Candidate separation

The treatment reads only the prior `selection-candidate-inputs-v1.json`,
`resolved-prompts-v1.json`, and `selection-schema-v1.json`. The runner has no
path to private qrels, feasibility-selected IDs, prior selected packets,
analysis, scores, evaluator packages, or answer keys.

## Gate

**Pass.** Candidate-visible content and evaluator-private content remain
separate. The prior prompt-construction review remains applicable without a
new review because no prompt or resolved message changes.
