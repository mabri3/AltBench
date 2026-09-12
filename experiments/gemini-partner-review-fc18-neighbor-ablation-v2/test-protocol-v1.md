# Gemini Partner Review FC18 Neighbor Ablation V2 — Test Protocol

Status: **completed as a corrective diagnostic**

## Decision question

Can the exact Gemini Partner review prompt reliably remove known statutory
exception and post-notice collection errors from three Gemini drafts?

## Unit and eligibility

The units are the pre-generated FC18-N3, FC18-N4, and FC18-N5 experimental
coverage-only near neighbors. They are distinct fact patterns but share the
same official FC-18 authority packet. They are not lawyer-reviewed ground
truth and are not a generalization sample.

## Arms and causal contrast

| Arm | Process | Changed factor |
|---|---|---|
| Raw control | Exact V1 Gemini legal draft, recursively unwrapped to prose. | None. |
| Review treatment | Gemini 3.7 Flash Medium applies the exact Partner review prompt to that clean draft and the same public authority. | Clean-draft review pass. |

The raw text is held fixed. The control judgment and treatment judgment are
new, blinded Sol Medium calls with balanced A/B labels. The reviewer receives
no evaluator checklist, guards, reference answer, historic scores, or judge
text.

## Candidate-visible authority and evaluator separation

Each candidate and reviewer receives the question and
`experiments/jit-v24-clean-new-questions-luna-v1/candidate/packets/FC-18.md`.
Only the blind judge receives the existing private required items and guards
for the corresponding FC18-N3/N4/N5 record. The answer text remains distinct
from the evaluator material.

## Endpoint

The decisive endpoint is repair of a critical guard breach, especially N4-G1.
Aggregate and five-dimension deltas are secondary. A nonnegative aggregate
does not pass if review retains a known critical breach or creates a new one.

## Calls and execution

Expected and completed: three Gemini review calls and three blind Sol Medium
paired judgments. No fresh raw-answer call, retry, or replacement was allowed.
All six calls were usable on the first attempt.

## Material setup deviation

The V2 protocol, coverage record, and manifest were completed immediately
after the corrective calls rather than frozen before them. The runner preserved
the upstream raw drafts and used fixed paths, but this timing defect makes V2 a
clean-draft diagnostic, not promotion or replication evidence.

## Authorized scope

The user authorized only this rerun. No application implementation, prompt
promotion, new matter generation, commit, push, or deployment is authorized.
