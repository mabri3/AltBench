# Wave 1C original and single-law transfer — Protocol

Status: **frozen**

## Decision

Decide whether the verified-path and final field-accounting flow produces a
consistent legal-quality leader across Luna and Gemini on the two remaining
original Wave 1C matters and two Answerable Now single-law controls.

## Hypotheses

- Primary: Gemini's largest losses occur on multi-law transfer and shrink on
  authority-closed single-law questions.
- Rival 1: the gap is model-specific and remains large on single-law matters.
- Rival 2: question difficulty, not law count, explains the pattern.
- Rival 3: both models produce correct internal records, but prose conversion
  causes field loss.

## Units and schedule

The primary unit is one model-question final answer. The four questions are
W1C-DENIAL, W1C-ACCOUNT, RB-02, and FCRA-AN-01. Each gets exactly one Luna
Medium and one Gemini 3.7 Flash Medium candidate run: eight final answers.
One blind Sol Medium call per question scores both answers independently,
using balanced labels: four judgments.

Each candidate run uses a fresh source-free draft, one authority-closed
analysis and verification pair per legal path, integration, integration
verification, prose conversion, and final field accounting. The final call
returns an internal answer plus exact answer quotes for `result`, `timing`,
`content`, `exceptions`, `controls`, and `source_boundary`. The runner checks
that every field appears once and every quote occurs in the answer. Only the
ordinary prose answer is scored and shown.

Multi-law answers may use 700 words. Single-law answers may use 500 words.
The same limit applies to Luna and Gemini for a question.

## Endpoints

Report absolute weighted aggregate and all five dimensions: legal accuracy
30%, material issue coverage 25%, practical usefulness 20%, source support
15%, and communication 10%. Report required-item and critical-guard results,
model gaps by question, means by one-law versus multi-law matters, field-gate
status, calls, tokens, latency, and final length.

## Interpretation rules

The observed model leader is the higher mean across the four questions. A
consistent leader must win at least three questions, avoid a material legal
error, and not reverse direction between both single-law and both multi-law
groups. One run per cell gives direction only.

The law-count analysis is diagnostic. Different questions do not isolate law
count. A complete verified record followed by an incomplete final answer is a
transfer failure. A missing rule in the candidate packet is a setup failure,
not a model failure.

## Failure policy

Non-empty model text is usable even if an extra wrapper or field-accounting
format fails. Preserve and score the prose when it can be extracted. Do not
retry a weak or malformed-but-usable answer. A technical no-answer may retry
up to three times. Preserve all attempts. Judges see only frozen facts,
official authority, private controls, and blinded final prose.

## Gates and exclusions

Before calls, require exact model identities, packet word counts below 4,000,
candidate/evaluator separation, complete source mapping, a prior passing
review for RB-02, and a new independent source-grounded pass for FCRA-AN-01.
Application changes, repeated samples, prior-answer baselines, external
research, a deterministic legal compiler, and product promotion are excluded.
