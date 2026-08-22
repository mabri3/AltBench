# JIT counteroffer map-prompt legal-accuracy loop — Origin

Status: **complete before calls**

## Decision at stake

Determine whether one small, generic map-prompt rule can repair the verified
counteroffer legal-application failure and reach `95` Sol legal accuracy.

## Discussion summary

The four-matter JIT v16 transfer test found that Luna JIT scored `81.750` on
`W1C-COUNTEROFFER`, including `68` legal accuracy. Both Luna and Gemini maps
identified 15 U.S.C. § 1681a(k)(1)(B)(iv), but treated that independent FCRA
branch as uncertain because Regulation B treats an accepted counteroffer as
outside its adverse-action definition. Revision v16 preserved the map error.
The user authorized a counteroffer-only Luna Medium prompt loop, with every
iteration scored by Sol Medium, until legal accuracy reaches `95` or 100
iterations complete.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `jit-revision-v16-answerable-rest-v1` | Luna map found but misapplied the independent FCRA branch; final preserved it. | Exact input-to-map-to-final-to-judge trace. | One Luna sample. |
| Same experiment, Gemini lane | Gemini repeated the branch error and added an unavailable exception. | Same-input model replication of the map failure. | Different provider behavior. |
| Prior isolated answer | Definite FCRA treatment scored `97` accuracy and `95.900` aggregate. | Matched matter and authority. | Historical answer path, not this prompt contrast. |

## Unresolved question

Will a generic instruction to decide independent definitions, alternatives,
and exceptions separately cause a fresh Luna map to close the FCRA branch and
produce a final answer with legal accuracy of at least `95`?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Change revision v16 | The previous error already existed in the map. |
| Add research or authority | The exact controlling authority was present. |
| Add a legal rule for counteroffers | It would overfit to this matter. |
| Change component code | A prompt-only test is smaller and directly authorized. |
