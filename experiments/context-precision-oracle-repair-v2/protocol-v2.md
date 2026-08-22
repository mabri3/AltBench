# Corrected-Oracle Playbook Probe v2

## Purpose

Repair the defective oracle source packet from Context Dose Experiment v1 and
measure the rules-plus-playbook contrast at that corrected dose.

This is not a repair of version 1 in place. It is a separate experiment. Its
results must not be pooled with version 1.

## Frozen comparison

- Matters: H1 through H5 from version 1.
- Candidate lanes:
  - `chatgpt / gpt-5.6-luna / medium`
  - `antigravity / gemini-3.7-flash-medium / medium`
  - `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`
- Arm A: corrected oracle plus `matched-rule-summary-v2.md`.
- Arm B: the exact Arm A material plus `adverse-action-playbook-v1.md`.
- Primary judge: blinded `gpt-5.6-sol / medium`.
- Candidate calls: 30.
- Primary judgments: 15.
- Opus calls from this context: 0.

## Corrected oracle

The packet includes these complete scored units and their official
interpretations:

- 12 C.F.R. § 1002.2(c), including the counteroffer and acceptance rule.
- 12 C.F.R. § 1002.2(e) and (f), including inquiry, prequalification,
  completed-application, and reasonable-diligence rules.
- 12 C.F.R. § 1002.9 general comments and subsections (a), (b), and (c).

The freeze script extracts each block verbatim from the full version 1 source.
It then asserts the exact operative text used by the five private checklists.

## Hypothesis and screen

The narrow hypothesis is that Arm B improves required-issue coverage at the
corrected oracle dose.

Report:

- B-minus-A aggregate and five dimension deltas.
- Pair signs, lanes, matters, and required-issue status counts.
- Standardized paired effect `dz`.
- Candidate calls, tokens, latency, and reported cost.
- Citation resolution against the supplied packet and matched rules.

The pre-frozen practical screen is:

- mean coverage delta at least `+2.0` points; and
- absolute aggregate `dz` at least `0.723366`.

A result below the detectable-effect screen is treated as a null for promotion.
Manual review can also block promotion if Arm B causes a repeated material
legal error.

## Interpretation limit

This probe estimates only the corrected-oracle playbook contrast. It cannot
test whether the playbook effect changes monotonically across oracle, original,
and inflated context doses.

## Independent review handoff

Create 15 neutral JSON pairs and a separate withheld arm map. Do not call Opus.
The user will run Opus separately.

