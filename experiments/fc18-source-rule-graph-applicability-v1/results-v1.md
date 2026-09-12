# FC18 Source Rule Graph and Applicability Ledger Probe — Results, Version 1

Status: **failed setup; no hypothesis result**

## Decision

No causal graph-quality or final-quality result is valid. The required source-only graph audit returned `revise`, with 20/74 nodes and 10/43 edges requiring revision or rejection. The protocol required an audit-ready graph before candidate calls. Preserve this run for diagnosis. Do not promote the source graph, applicability ledger, or any final-stage configuration.

## Integrity

The graph builder, graph audit, four control maps, four treatment ledgers, and eight Luna finals completed on attempt 1. The first judge wave failed because concurrent Codex processes collided on output paths. A second judge instrument failed schema validation. A third failed on missing array item schemas. The fourth sequential judge pass completed all eight judgments on attempt 1 with the required model and effort. These judge setup failures do not repair the graph-audit failure.

## Provisional diagnostic comparison

The following values are preserved to show why the setup should not be repeated unchanged. They are not a valid treatment ranking.

| Cell | Control final aggregate | Treatment final aggregate | Delta | Treatment legal harm |
|---|---:|---:|---:|---|
| FC-18 | 96.200 | 98.550 | +2.350 | None found in the corrected judge. |
| FC18-N2 parallel-duty | 98.400 | 63.200 | -35.200 | Direct collection and third-party collection errors. |
| FC18-N2 required-controls | 97.600 | 64.700 | -32.900 | Direct collection error and guard breach. |
| FC18-N1 | 98.750 | 74.950 | -23.800 | Continued post-notice collection error and guard breach. |

The provisional intermediate comparison had the same sign: treatment deltas were +1.800, -35.000, -31.150, and -25.050 in the same cell order.

## Root cause

The graph was not a small, reviewed source rule graph. It contained 74 nodes and 43 edges across the shared source texts. The audit identified non-atomic nodes, locator mismatches, rejected support relationships, and wrong edge directions. The treatment then applied the graph in a way that repeatedly separated the permitted repurchase exception from the continuing post-notice collection prohibition. The FC-18 gain does not distinguish a good graph mechanism from a graph that happened to help one question.

## Hypothesis disposition

| Hypothesis | Status |
|---|---|
| Source-first graph improves intermediate legal work and Luna finals | **Untestable in this version; setup failed before the required graph freeze gate.** |
| Failures are sample variation | **Unknown.** The invalid graph prevents causal comparison. |
| Extra development calls explain any gain | **Unknown.** Calls are recorded, but the graph was not audit-ready. |
| Correct graph but weak Luna transfer | **Not supported as the main explanation for the harmed cells; errors were already present in the treatment ledger.** |
| Frozen graph preserves a mistaken interpretation | **Plausible and supported diagnostically by the audit defects and repeated ledger error, but not a valid experiment conclusion.** |
| Treatment overfits FC18-N2 or loses FC-18/FC18-N1 | **Plausible diagnostic pattern; not a causal result.** |

## Resources

Fresh candidate calls: 18 completed (1 graph, 1 audit, 4 control maps, 4 ledgers, 8 finals). Judge attempts: 24 across four instrument versions; 8 valid v4 judgments. The graph builder and audit used high effort. No monetary cost was reported. Detailed latency, usage, and all attempts are in `candidate-manifest-v1.jsonl`, `judge-manifest-v1.jsonl`, `judge-manifest-v2.jsonl`, `judge-manifest-v3.jsonl`, and `judge-manifest-v4.jsonl`.

## Next test

Do not rerun this graph. Build a new version only after reducing the graph to the four matters' controlling source clauses, splitting every audited non-atomic node, correcting rejected edges, and requiring an independent audit status of `supported` before any question-time calls. Keep the applicability ledger separate from graph construction. The next version must also use the sequential judge wrapper and the corrected schema from v4 from the start.
