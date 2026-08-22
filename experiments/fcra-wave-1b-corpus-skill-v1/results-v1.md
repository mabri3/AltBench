# Wave 1B: Offline FCRA corpus skill — Results, Version 1

Status: **complete — pass**

## Decision

Keep the offline FCRA corpus artifact for Wave 1C preparation. The main and fresh-context builds are byte-identical and valid. This is not a legal-answer quality result and does not change the application default.

## Integrity

There were no model or judge calls. The two successful builds produced all 11 required artifacts, 12 anchored rules, and 3 packets. Their recursive output tree hash is `c479c0bb147867a3102f9218df901e08a326b907b258fe9b2101ed73414997d4`. The first fresh-context attempt failed before execution with exit 126 because the script lacked execute permission; it created no output. The file mode was corrected and the retry passed without changing source text or script content.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Frozen source manifest | 11 sources with URL, time, and hashes | preserved in both outputs | pass |
| Source anchoring | 12 rules and 2 regulatory examples have exact anchors | observed | pass |
| Packet contract | 3 packets and an index | observed | pass |
| Integrity | no unsupported proposition, contradiction, or answer leak | all zero | pass |
| Forward test | main and fresh outputs byte-identical | 11/11 files | pass |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| | | | | | | |

Not applicable. This experiment has no answer configurations or legal-quality scores.

## Consistency by matter and model

Not applicable. The target population is a deterministic corpus artifact, not matters or models.

## Paired causal contrasts

The only contrast was context: main versus fresh. At `n=11` files, every path and byte matched. This supports context independence but does not measure legal accuracy or retrieval value.

## Required items and critical errors

All 12 rule anchors, 3 packet boundaries, and 2 labeled regulatory examples matched. No unsupported proposition, contradiction, or held-out-answer leak was found.

## Resource measurements

Candidate calls: 0. Judge calls: 0. Successful offline builds: 2. Failed setup attempts: 1. External service cost after freeze: $0.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| | | | | |

Separate verified observations, supported causes, plausible causes, contradicted
causes, and unknowns.

## Where the method went wrong

The initial fresh test failed because the new script lacked execute permission. That failed setup remains in the run log. The retry validates corpus output, not legal completeness for all FCRA matters.

## Limits

The corpus is limited to 11 frozen sources and three named issue families. No model, lawyer, or judge tested whether it improves legal answers. The source snapshot can become stale.

## Next step

Do not begin Wave 1C without separate user authorization. If authorized, compare full context, rules-only corpus, and packets-only corpus on frozen matters. Do not add semantic retrieval, services, or application work from this result alone.
