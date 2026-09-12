# Cross-Model Claim Adjudication V1 — Results, Version 1

Status: **failed setup; no legal calls**

## Decision

Version 1 has no legal result. The first DeepSeek provider probe returned HTTP
400 because the AltBench bridge sent strict server-side `json_schema` mode.
The run stopped before Kimi and before all eight legal adjudications. Version 2
keeps the causal design fixed and changes only the structured-output transport
to the proven `json_object` mode with the schema supplied in the prompt.

## Integrity

- Frozen inputs and source separation passed.
- Live catalogs contained both exact models.
- DeepSeek probe attempt 1 failed with HTTP 400.
- Zero usable probes and zero legal adjudications completed.
- No candidate answer or legal decision exists for Version 1.
- No retry was allowed because HTTP 400 was not a frozen retryable condition.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Valid setup | Both schema probes pass | DeepSeek probe failed | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| No valid configuration | — | — | — | — | — | — |

No configuration was produced.

## Consistency by matter and model

Not measured.

## Paired causal contrasts

Not measured.

## Required items and critical errors

Not measured.

## Resource measurements

One failed provider request. No legal calls and no Sol calls.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| DeepSeek schema rejection | Probe | Complete | None | None | Prior successful JSON-object runner | Model unavailable | Verified setup failure |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Cross-model adjudication improves selection | Eight legal decisions | None | Setup stopped before treatment | Unknown |

Separate verified observations, supported causes, plausible causes, contradicted
causes, and unknowns.

## Where the method went wrong

The generic AltBench raw-output bridge bypassed PlayMaker's strict-schema to
JSON-object fallback. DeepSeek rejected the strict format before generating
content. This was a transport mismatch, not a legal or model-quality result.

## Limits

No legal inference is allowed from this version.

## Next step

Run Version 2 with the proven JSON-object transport. Do not pool Version 1's
failed probe with Version 2's legal results.
