# Wave 1A: Regulation B + FCRA source extraction fidelity — Origin

Status: **frozen**

## Decision at stake

Wave 1B needs a stable, traceable source form for an offline FCRA corpus that
can sit beside frozen Regulation B materials. Wave 1A selects no legal-answer
treatment. It decides only whether the current source extractor is adequate
for the bounded corpus work.

## Discussion summary

The accepted direction on 2026-08-20 requires the next answer questions to
combine Regulation B and FCRA. The user approved the rapid-waves plan in
`experiments/fcra-rapid-experiment-waves-v1.md`, then authorized Wave 1A and
approved keeping Trafilatura for future experiments. The plan requires a
bounded comparison before a new FCRA corpus skill is built.

## Prior evidence

| Evidence | Observation | Limit |
|---|---|---|
| `src/altbench/sources.py` | The current loader uses a dependency-free visible-text parser. | It had not been compared on mixed US Code, eCFR, XML appendix, and CFPB pages. |
| `experiments/fcra-rapid-experiment-waves-v1.md` | Source extraction is Wave 1A; no answer calls are allowed. | It does not select a broader retrieval architecture. |

## Exclusions

This experiment does not answer a legal question, create an FCRA corpus,
change the browser application, or claim that either extractor improves legal
quality.
