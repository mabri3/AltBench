# FC18 Source Rule Graph and Applicability Ledger Probe — Manual Review, Version 1

Status: **failed setup; no hypothesis result**

## Setup disposition

The source-only graph audit completed on attempt 1 but returned `overall_status: revise`. It marked 20 of 74 nodes for revision and 8 of 43 edges for revision, including 2 rejected edges. The frozen protocol required a supported source graph before candidate calls. Because the graph was not audit-ready, the later candidate and judge outputs are preserved as diagnostic artifacts but cannot support a causal mechanism conclusion.

The audit findings were substantive: several nodes combined multiple statutory duties; some locators did not match the quoted subsection; one edge incorrectly applied a guideline rule to a card-issuer node; one edge incorrectly supported a furnishing duty from an adverse-action duty; and the collector-applicability edge had the wrong direction. These are not cosmetic defects.

## Preserved diagnostic review

The corrected sequential judge pass was valid as an instrument and completed 8 judgments on attempt 1. Treatment was Candidate A in `fc18-future-route` and `fc18-n2-required-controls`; it was Candidate B in both FC18-N2 parallel-duty and FC18-N1. The provisional final weighted aggregates were:

| Cell | Control | Treatment | Treatment minus control | Provisional finding |
|---|---:|---:|---:|---|
| FC-18 | 96.200 | 98.550 | +2.350 | Treatment led; all required items and guards passed. |
| FC18-N2 parallel-duty | 98.400 | 63.200 | -35.200 | Treatment caused direct-collection and third-party-collection errors. |
| FC18-N2 required-controls | 97.600 | 64.700 | -32.900 | Treatment caused direct-collection error and guard breach. |
| FC18-N1 | 98.750 | 74.950 | -23.800 | Treatment caused the existing-placement collection error and guard breach. |

The intermediate scores showed the same direction. The treatment led FC-18 by 1.800 aggregate points, but lost by 35.000, 31.150, and 25.050 points in the two FC18-N2 views and FC18-N1. This is a diagnostic pattern only because the source graph failed the required audit gate.

## Error ladder

1. **Input availability:** The graph builder received only the three shared official source texts. The question-time ledgers received the frozen question, facts, and graph. No evaluator package, required item, guard, or answer was sent to the graph builder or audit.
2. **Graph construction:** The graph was broad and not atomic enough. The audit found unsupported edge direction and source-locator mismatches.
3. **Applicability:** In all three harmed cells, the treatment ledger allowed or failed to block direct collection after notice. In FC18-N1 it also permitted continued calls under the earlier placement. In FC18-N2 parallel-duty it failed to apply the same restriction to a later collector.
4. **Final transfer:** Luna preserved the treatment ledger's wrong conclusion in both FC18-N2 views and FC18-N1. The FC-18 treatment transferred correctly.
5. **Delivery:** All candidate outputs were non-empty and schema-valid. No wrapper loss was found.
6. **Measurement:** The v1 judge wave failed because concurrent Codex processes cross-wrote output paths. The v2 wave failed because its schema omitted `additionalProperties: false`. The v3 wave failed because array schemas omitted `items`. The v4 sequential pass used a corrected schema and completed valid judgments. These failed instrument attempts remain preserved.

## Limits

Do not interpret the provisional scores as a treatment effect. This version does not establish source-graph quality, final quality, consistency, unseen transfer, adaptive stability, production validity, or lawyer approval.
