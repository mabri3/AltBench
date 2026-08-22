# Luna four-question full-clean-context JIT prompt accuracy loop — Origin

Status: **complete before calls**

## Decision at stake

Find the first small general branch-map prompt version, if any within 100
completed iterations, that gives all four full-clean-context Luna Medium
answers a Sol legal-accuracy score greater than `95` in the same iteration.

## Discussion summary

The completed full-clean-context run held map v8 and revision v19 fixed and
gave every question the same 13 complete cleaned authority sections. It scored
`94.550` mean aggregate. Sol reported three material legal errors, and manual
review found a consequential counteroffer notice-substitution error that Sol
missed. The user then authorized another bounded prompt-training loop and
selected only the JIT branch-map prompt as editable.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `jit-luna-four-question-full-clean-context-v1` | Accuracy was `94/96/96/91`; all needed authority was present. | Direct four-question full-context evidence. | One sample per question; counteroffer judge false negative. |
| Prior curated-context prompt loop | Map v8 and revision v19 reached `97/96/97/99` accuracy. | Same questions, model, judge, prompts, and drafts. | Authority context differed and the run was not simultaneous. |

## Unresolved question

Can a small domain-general map-selection rule prevent wrong neighboring
subsections, irrelevant conditional branches, and contradictory independent
duties when the full cleaned authority remains in context?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Change revision v19 | The user selected only the branch-map prompt. |
| Curate the authority | Full clean context is the fixed experiment input. |
| Change the judge after its false negative | That would change the measurement instrument during training. Preserve the known limitation and use manual review. |
