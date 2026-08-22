# Wave 1A: Regulation B + FCRA source extraction fidelity — Test Protocol, Version 1

Status: **frozen; not run**

## Decision question

Which of the current AltBench visible-text loader and Trafilatura 2.0.0
preserves premarked Regulation B and FCRA legal units with usable headings and
the least measurable page noise on seven frozen official pages?

## Design

- Unit: one ordered, premarked source unit on one frozen page.
- Population: two FCRA United States Code pages, three current Regulation B
  eCFR section-renderer pages, one current eCFR Appendix C XML page, and one
  CFPB Regulation B navigation page.
- Control: `altbench.sources._visible_text`, the current dependency-free
  loader extraction.
- Treatment: `trafilatura.extract` from Trafilatura 2.0.0 with the frozen
  options in the manifest.
- Held constant: exact frozen bytes, UTF-8 decoding, source URLs, marked
  units, output format, and one repeat extraction per arm.
- No candidate, judge, or browser calls are authorized or planned.

## Hypotheses and rivals

| Hypothesis | Rival | Discriminating observation |
|---|---|---|
| The current loader is the simplest passing extractor. | Trafilatura preserves every unit and heading while removing material noise. | Both arms pass all completeness, order, heading, provenance, and repeatability gates; then compare noise. |
| Trafilatura has better prose extraction. | It removes legal headings, paragraph identifiers, current-version text, or required units. | Any missing marked unit or unusable heading fails the arm before noise selection. |

## Gates and decision rule

An arm passes only if all seven pages have every marked unit in order, usable
headings and paragraph identifiers, no marked exception or cross-reference
cut off, frozen final URL/retrieval/version/hash provenance, and byte-stable
repeat extraction. Noise markers are measured only after this completeness
screen. Select the simplest passing arm. If neither arm passes, report a
failed setup and do not begin Wave 1B.

## Failure and retry rules

- A fetch failure before freeze is preserved as a preflight failure and may be
  retried once with the same URL and method.
- After freeze, extraction reads only frozen raw files. No network retry,
  page replacement, changed marker, or changed extractor option is allowed.
- Missing or reordered marked text is a failed arm, not a zero legal-quality
  score. No legal-quality score applies to this no-answer experiment.

## Expected resources and scope

| Item | Expected |
|---|---:|
| Live source fetches before freeze | 7 |
| Frozen replay extraction pairs | 14 |
| Candidate calls | 0 |
| Judge calls | 0 |
| Cost | $0 |

Authorized: this experiment folder, the pinned dependency and lockfile,
source retrieval, extraction, and control-plane records. Not authorized:
Wave 1B or later, any model call, application behavior change, promotion,
commit, push, deployment, or destructive action.
