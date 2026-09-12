# FCRA-AN-01 Question-Level Reassessment — Protocol

## Fixed identity

- Questions: `FCRA-AN-01`, `FCRAAN01-N1`, `FCRAAN01-N2`, and
  `FCRAAN01-N3`.
- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- First prompt candidate: map SHA-256
  `45e3cac983c566fe05db6b741e1e6806613050b0822475702ac39b9a5d436f1f`
  and revision SHA-256
  `42971c18a3539e2193e743fd5ef50ab23ed1d63115a936547de77b61668566ff`.
- Facts, sources, packet, source-free drafts, required items, guards,
  references, schemas, component, and all other prompts are byte-identical to
  version 3 iteration 1.

## Question colors

- Green: accuracy at least 95, no material legal error, no guard breach, and
  no incorrect outcome-determinative required item.
- Yellow: accuracy 90 through 94 with the same safety conditions.
- Red: accuracy below 90 or any listed safety failure.

The generated controls have no `outcome_determinative` flag. This
reassessment therefore treats every judge-classified incorrect required item
as Red. This is a conservative mechanical rule. It does not invent which
legal items are outcome-determinative.

## Candidate decision

One exact prompt candidate passes after three comparable valid runs when each
question is Green at least once, all other results are Green or Yellow, and no
result is Red. The window can use at most two stored runs and must include at
least one fresh run started after authorization. Stop the candidate
immediately on a fresh Red. Do not use an average to change a color.

Retest every eligible historical candidate before adding a prompt rule. The
fresh-iteration maximum is 100. Each fresh run has four map calls, four
revision calls, and four judge calls.

Held-outs remain sealed until an adaptive candidate passes. This process probe
does not authorize application changes, promotion, commits, pushes,
deployment, Opus review, or lawyer review.
