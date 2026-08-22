# Narrow-Authority Verifier and Teaching-Aids Factorial — Test Protocol, Version 1

Status: **authorized; preflight in progress**

## Decision question

Across clean and corrected-oracle authority, do existing rules, casebook,
playbook, or all three add useful legal quality to verifier alone?

## Primary hypotheses

1. `VALL - V` improves mean aggregate quality by at least two points across
   both doses, is positive in at least 16 of 24 dose-cells, and causes no
   repeated material legal loss.
2. Corrected oracle improves quality or aid effectiveness by reducing context
   without removing any scored authority.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Verifier saturates the useful signal | R, C, P, and ALL remain near V | Small aid deltas and no net repairs |
| One focused aid helps but combined context dilutes it | VR, VC, or VP beats VALL | Stable single-aid advantage over VALL |
| Clean context contains useful surrounding law | Clean equals or beats oracle | Nonpositive oracle-clean contrasts |
| Added aids cause unsupported expansion | More new incorrect rules or branches | Correct-to-incorrect transitions rise |
| Effects are model- or matter-specific | Signs differ by lane or question | Large heterogeneity without stable mean gain |

## Experimental unit and eligibility

There are 12 model-question cells: H1, H2, H3, and H5 across Luna, Gemini, and
DeepSeek. Each cell has two authority doses and five aid arms. These are
repeated benchmark matters, so the result tests mechanism stability, not
new-question generalization.

## Arms and causal contrasts

| Aid arm | Candidate input and process | Changed factor |
|---|---|---|
| V | Authority, shared source-free draft, verifier, ledger, final revision | No teaching aid |
| VR | V plus matched rule summary in both calls | Rules |
| VC | V plus casebook in both calls | Casebook |
| VP | V plus playbook in both calls | Playbook |
| VALL | V plus all three aids in both calls | Combined aids |

Each arm runs once under `clean` and once under `oracle`. The primary aid
contrast is `VALL - V`, pooled across both doses. Planned secondary contrasts
are `VR - V`, `VC - V`, and `VP - V` within each dose. The authority main
effect is `oracle - clean`, averaged across aid arms. The planned interaction
is `(VALL - V)oracle - (VALL - V)clean`.

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Questions | Exact H1, H2, H3, and H5 |
| Draft | One fresh source-free D0 per lane-question, shared across all ten conditions |
| Clean authority | Cleaned §§ 1002.2 and 1002.9 files |
| Oracle authority | Corrected narrow §§ 1002.2 and 1002.9 files |
| Verifier and revision | Same prompts, topics, audit standards, and 500-word limit |
| Provider, model, effort | Luna Medium; Gemini 3.7 Flash Medium; DeepSeek V4 Flash Default |
| Calls | One draft call per cell; two same-model calls per dose-aid condition |
| Judge | One blind ten-way Sol Medium judgment per model-question cell |

## Source and evaluator gate

Both authority doses must independently cover all `32/32` scored items. Aids
are labeled non-authority and all legal claims must be verified against the
active dose. Private checklists, source maps, arm names, and expected answers
are withheld.

## Primary endpoints and planned analysis

- Aid primary endpoint: paired `VALL - V` aggregate over 24 dose-cells.
- Authority primary endpoint: paired `oracle - clean` aggregate over 60
  matched aid-cells.
- Interaction: difference between the VALL gains under each authority dose.
- Secondary endpoints: required-item transitions, dimensions, preferences,
  material errors, source support, calls, tokens, latency, and length.
- Aid gate: mean `+2.0`, at least `16/24` positive, at least eight net new
  correct items, and no repeated material treatment-caused error.
- Authority result is descriptive unless it reaches mean `+2.0`, at least
  `40/60` positive, and no dose-specific missing-authority or material-loss
  pattern.
- Report paired standardized effects and exploratory paired 95% intervals.

## Evaluation

Each Sol judgment sees all ten answers behind neutral labels. It scores each
independently before ranking. Frozen rotations balance positions as far as 12
cells permit. Manual review covers all 120 ledgers, 120 finals, 12 judgments,
and every correct-item loss.

## Failure, retry, and replacement rules

- Preserve any non-empty answer, including malformed or over-limit output.
- Retry once only for a connection, timeout, rate-limit, or service-
  unavailable failure before usable content.
- Do not retry or replace weak usable answers.
- A no-answer is unpaired for contrasts that require it and is never scored as
  legal-quality zero.
- Do not exclude observed cells or outliers after results are known.

## Expected resources

| Item | Expected |
|---|---:|
| Source-free draft calls | `12` |
| Verifier calls | `120` |
| Revision calls | `120` |
| Total candidate calls | `252` successful calls |
| Judge calls | `12` successful judgments plus one schema dry probe |
| Opus calls | `0` |

## Advancement and stopping rule

VALL advances only if every aid gate passes. A single aid can support a focused
replication only if its planned contrast independently meets the same quality
and no-harm gates. Passing does not authorize application integration or
default use. A failed source or schema preflight stops calls. A valid null
parks the tested implementation.

## Authorized scope

The user authorized this H1/H2/H3/H5 clean-versus-oracle factorial. Allowed
work is experiment-local artifacts, temporary external callers, model calls,
judgments, analysis, and control-plane updates. Application code, shared
prompts, provider adapters, saved Harness configuration, commits, pushes,
deployment, promotion, and Opus are not authorized.
