# FC18-N2 Required Controls ReAct Loop — Terra — Run Log v1

Status: **complete**

## Preflight

- Frozen artifact hashes: pass.
- Source coverage: pass as `experimental_coverage_only`.
- Candidate/evaluator separation: pass.
- Terra Medium and High identities: pass.
- Sol Medium judge identity and schema: pass.
- Four unique blind labels and two effort pairs: pass.
- Expected calls: 24 to 80 candidate calls and one judge call.

## Candidate run

All four cells ran concurrently. Medium adaptive and High adaptive completed
normally at cycle 6. Medium counterargument and High counterargument completed
normally at cycle 7 after two consecutive no-new-counterargument passes. All
26 candidate calls returned usable schema-valid states on attempt 1. There
were no retries, exclusions, replacements, or deviations.

## Judge run

One blind four-way Sol Medium call completed on attempt 1. Candidate labels
were revealed only after the judgment was frozen. There were no retries or
schema errors.

## Preserved presentation defect

High counterargument put a JSON object string inside `final_answer`. The text
was non-empty and legally usable. It was preserved and scored under the frozen
usable-output rule. It was not retried.
