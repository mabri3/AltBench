# FC18 Source Rule Graph and Applicability Ledger Probe — Origin, Version 1

Status: **designing**

This experiment follows three completed selected-failure probes. Sol High map generation improved Luna finals over stored Luna maps, but the current one-pass map still produced branch-selection and application errors. A compact relevance rewrite removed useful FC18-N2 structure. A narrower branch-admission mutation removed one counteroffer caveat and repaired FC-18, but it allowed direct collection after repurchase in one FC18-N2 prompt version and lowered strict quality. These results leave the largest unresolved cause at graph construction: one call must extract rules, relate clauses, select branches, apply facts, and prepare final instructions.

The decision is whether a bounded source-first intermediate representation is worth testing. The treatment uses only the union of the frozen official source sections to build a clause-anchored typed source rule graph. A separate source-only audit checks every node and edge. At question time, a new Sol High call creates an applicability ledger from the frozen question, facts, and the graph. The final Luna call receives the same frozen final-stage messages as the control, with only the intermediate work replaced.

The graph idea is limited to the relevant Rule Graph and diagnostic-checklist concepts in LegalGraphRAG: explicit rule relationships, evidence anchoring, and atomic checks. This experiment does not build its retrieval, embeddings, community detection, multi-agent system, GPU stack, or a generalized graph engine.

This is one matched mechanism probe on four frozen cells, with the two FC18-N2 cells treated as sensitivity views of one matter. It does not establish adaptive stability, unseen transfer, production legal validity, or lawyer approval.

## Decision at stake

Does the source-first graph plus applicability ledger improve intermediate legal work and survive into Luna's final answer compared with the current one-pass question-specific branch map?

## Prior disagreement and limits

The prior experiments show both a real map-quality signal and serious transfer risk. A stronger intermediate artifact may help, but extra development calls and a stable-looking graph could also preserve a wrong interpretation. The protocol therefore isolates graph construction from question-time application, audits the graph without question information, and reports graph-development calls separately.

## Sources consulted

- `experiments/jit-sol-map-branch-admission-prompt-ablation-v1/` and its frozen maps, messages, schemas, evaluator packages, and results.
- `experiments/jit-sol-map-relevance-prompt-ablation-v1/` and its results.
- `experiments/jit-sol-map-luna-final-adherence-v1/` and its results.
- LegalGraphRAG, arXiv:2605.28120, and its official repository. Only the Rule Graph and diagnostic-checklist ideas are used.
