# Wave 1A: Regulation B + FCRA source extraction fidelity — Results, Version 1

Status: **complete; advances**

## Decision

Keep the current AltBench visible-text loader for Wave 1B. It passed all seven
frozen pages. Trafilatura 2.0.0 reduced page noise, but it failed every page's
required heading or current-navigation unit. Do not route Trafilatura output
into the FCRA corpus skill.

## Integrity

The successful result is frozen replay version 2. It verified all seven raw
source hashes and made 14 local extraction calls, with zero candidate and zero
judge calls. Version 1 is preserved as a failed setup: replay mode referenced
an undefined live-response variable before it produced an extraction result.
The correction changed no raw page, mark, URL, extractor option, or arm.

## Frozen gates

| Gate | Current loader | Trafilatura 2.0.0 |
|---|---:|---:|
| Required units present | 35/35 | 27/35 |
| Units in required order | 7/7 pages | 0/7 pages |
| Repeat extraction identical | 7/7 pages | 7/7 pages |
| Provenance and raw hashes | 7/7 pages | 7/7 pages |
| Overall result | Pass | Fail |

## Observations

Trafilatura removed the US Code title headings, the headings for all three
eCFR section pages, the Appendix C heading, and two CFPB current/navigation
units. It also removed 10 of 11 measured page-noise markers. This is a real
noise improvement, but it cannot select the arm because completeness is the
first gate.

## Limits and next step

This is a seven-page extraction screen, not a legal-answer quality test or a
claim about all federal-source formats. Direct eCFR presentation URLs were
blocked in this environment; the official eCFR renderer/versioner endpoints
were used instead. The next permitted step is Wave 1B: an offline FCRA corpus
skill, only after separate authorization.
