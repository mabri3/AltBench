# JIT rule-family boundary and router audit — Origin

Status: **complete**

## Decision at stake

Decide whether the existing question-family names are narrow enough to be
router destinations, or whether AltBench needs smaller process-specific
translator routes. Also decide whether a router can return one route or must
return several routes for one compound question.

## Discussion summary

The user described routing as taking a plane to a city and a translator as
taking a taxi to the final address. The concern was that a broad family makes
the translator perform city selection. That adds routing rules to the prompt
and causes prompt changes for one question to damage another question.

The earlier derived-neighbor experiments did create separate prompt lineages
for each named family. The remaining issue is the family boundary inside each
lineage. This audit uses the already-frozen seed and neighbor questions. It
does not create a prompt, run an answer model, or use private evaluator
material.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| FC-18 reassessment | One process family passed adaptive stability and two held-outs. | Direct stored result. | One model, one judge, generated neighbors. |
| CX-17, FC-13, and RB-02 held-outs | Several failures occurred when a held-out question changed the notice or dispute process. | Direct stored result. | Small post-hoc sample; one same-route held-out also failed. |
| FCRA and W1C prompt loops | Prompt repairs repeatedly moved failures across questions. | Repeated stored observations. | Does not isolate family breadth from model variance or answer integration. |
| Counteroffer adaptive set | The same compound three-law route bundle still failed to stabilize. | Direct counterexample to “boundary width is the only cause.” | Does not test separate translators plus integration. |

## Unresolved question

Can the 48 existing public question records be assigned to stable process
signatures defined by actor, initiating event, required legal output, and
clock origin? If yes, how many translator routes and multi-route questions
does the smallest supported catalog require?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Run a model router on raw prose | This would add cost before the route labels and family boundaries are known. |
| Make one translator for each question | This would overfit and would approach a question-indexed law book. |
| Keep each old family as one destination | Prior held-out and interference results already make this the disputed assumption. |
| Build application routing code | This audit must first show that a small route contract is coherent. |
