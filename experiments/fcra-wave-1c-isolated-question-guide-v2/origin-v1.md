# Wave 1C isolated question guide clean rerun — Origin

Status: **complete**

## Decision at stake

Whether a physically isolated, question-scoped verifier guide improves legal
quality over a clean authority-only verifier baseline.

## Discussion summary

The multi-entry guide exposed all combined-law entries to every question and
caused foreign-fact contamination. A first isolated rerun then stopped before
calls because the reused `FCRA-AN-01` authority packet had a `W1C-DENIAL`
heading. The user directed a corrected packet and a full five-question clean
rerun. This version regenerates every candidate artifact and reuses no answer.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Multi-entry guide | Foreign denial facts appeared in counteroffer and account verifier records. | Exact input-to-output trace | Invalid test of physical guide isolation. |
| Isolated version 1 preflight | Found foreign `W1C-DENIAL` heading in `FCRA-AN-01`. | Fail-closed exact-message scan | No model call and no hypothesis result. |

## Unresolved question

Does the guide still cause degradation when every answer path is regenerated
from a clean, singular question context?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Reuse stored drafts or answers | The user requested a full clean regeneration. |
| Drop FCRA-AN-01 | The user requested all five questions. |
| Add more models or repetitions | Outside the authorized causal contrast. |
