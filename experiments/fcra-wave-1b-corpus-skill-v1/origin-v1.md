# Wave 1B: Offline FCRA corpus skill — Origin

Status: **frozen**

## Decision at stake

Whether AltBench has a reproducible, source-traceable offline FCRA corpus suitable for Wave 1C preparation.

## Discussion summary

The approved wave plan at `experiments/fcra-rapid-experiment-waves-v1.md` requires a small FCRA corpus skill after Wave 1A selected visible-text extraction. The user authorized Wave 1B on 2026-08-20. This is an offline artifact experiment, not a legal-answer experiment.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Wave 1A extraction fidelity | Visible text preserved every marked unit on 7/7 pages. | Direct fixture and replay evidence. | It did not test corpus structure. |
| Rapid experiment wave plan | Requires a map, rules, examples, playbook, packets, relations, and lint. | Approved plan. | Does not establish answer quality. |

## Unresolved question

Can the bounded frozen sources produce the required corpus artifacts twice with identical schema, source links, and packet boundaries?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Start Wave 1C from raw text | Wave 1C requires the Wave 1B corpus artifact first. |
| Add retrieval or an app feature | Those are later waves and are not authorized. |
