# FC18 Source Rule Graph and Applicability Ledger Probe — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

Does a frozen, clause-anchored, typed source rule graph plus a question-specific applicability ledger produce more legally correct and internally consistent intermediate work than the current one-pass question-specific Sol High branch map, and does that improvement survive into Luna Medium's final answer?

## Hypothesis and rivals

Primary hypothesis: source-first construction improves rule relationships, source anchoring, and applicability because question-time work is limited to applying facts to a reviewed source structure.

| Rival | Prediction | Discriminating observation |
|---|---|---|
| Sample variation | Fresh control and treatment maps remain similar or signs vary without graph-linked changes. | Blind intermediate scores and map diffs. |
| Extra development/review calls | Treatment wins only because it receives more model effort. | Report the two graph-development calls separately; compare intermediate and final endpoints, not resource-adjusted quality. |
| Correct graph, weak Luna transfer | Treatment ledger is correct but Luna loses or reverses it. | Map/ledger-to-final adherence and item transitions. |
| Consistent wrong graph | Audit accepts a mistaken interpretation and both treatment stages preserve it. | Source-only audit, item review, and control contrast. |
| FC18-N2 overfit | Treatment helps one FC18-N2 view but loses FC-18 or FC18-N1. | Per-cell quality, required items, and guard review. |

## Cells and units

Use the exact four frozen branch-admission cells: `fc18-future-route` (FC-18), `fc18-n1-scope` (FC18-N1), `fc18-n2-parallel-duty` (FC18-N2), and `fc18-n2-required-controls` (FC18-N2). The two FC18-N2 cells are sensitivity evidence for one matter, not two independent questions. No held-out question or answer is used. Derived questions remain `experimental_coverage_only`.

## Arms

| Arm | Intermediate process | Final process |
|---|---|---|
| Control | Exact frozen current per-cell Sol High branch-map messages. | Exact frozen final-stage messages with the fresh control map embedded. |
| Treatment | One frozen source graph built before the candidate run; one isolated source-only audit; a fresh Sol High applicability ledger for each question using only the graph, question, and facts. | Exact frozen final-stage messages with the applicability ledger embedded. |

The primary intermediate endpoint is a blind paired Sol Medium score for source anchoring, relationship correctness, branch completeness, exception handling, fact application, and internal consistency. The primary final endpoint is the existing five-dimension weighted score: accuracy 30%, coverage 25%, usefulness 20%, source support 15%, communication 10%. Required items, critical guards, unsupported additions, and intermediate-to-final adherence are safety findings.

## Held constant

Questions, facts, candidate-visible official sources, source boundaries, source IDs, final-stage messages, answer schema, evaluator packages, required items, guards, model identities, efforts, cell schedule, and one fresh candidate output per cell and arm. Control and treatment have one map/ledger call and one Luna call per cell. The treatment's source graph and audit are shared development artifacts, not question-specific aids.

## Exact models and calls

- Source graph construction: `chatgpt / gpt-5.6-sol / high`, one call.
- Source-only graph audit: `chatgpt / gpt-5.6-sol / high`, one isolated call with no questions, facts, evaluator materials, answers, items, or guards.
- Control maps and treatment ledgers: `chatgpt / gpt-5.6-sol / high`, four calls per arm.
- Finals: `chatgpt / gpt-5.6-luna / medium`, eight calls.
- Blind intermediate and final judges: `chatgpt / gpt-5.6-sol / medium`, four calls each.

Expected total is 26 fresh calls: 2 graph-development, 16 candidate, and 8 judge calls. Retry only unusable graph/ledger/final/judge outputs or listed transient provider failures, at most three attempts. Preserve every attempt. Never retry or replace a weak usable answer.

## Support and falsification

Support requires a treatment intermediate improvement, no treatment-caused material error or guard breach, preserved controlling FC-18 and FC18-N2 branches, and Luna retention of the improvement without unsupported new content. Falsification is no intermediate gain, no final transfer, any treatment-caused material error or guard breach, correct intermediate conclusions reversed by Luna, or treatment help limited to one FC18-N2 sensitivity view while losing FC-18 or FC18-N1.

The result can identify an observed quality leader. It cannot establish consistency, stability, unseen transfer, production validity, or a product default.

## Data separation and blindness

The source graph receives only source text. The audit receives source text, graph, and schema only. Candidate packets exclude evaluator packages, required items, guards, and reference answers. Judges receive neutral labels, score each candidate before comparison, and do not see provider, model, prompt, or arm identity. The graph-development audit is not a candidate judge and does not enter candidate history.
