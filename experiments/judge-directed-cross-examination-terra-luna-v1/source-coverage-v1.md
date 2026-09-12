# Source Coverage — Version 1

Status: **passed before calls**

This experiment reuses the exact four questions, source packets, map-source
records, evaluator authority, required items, and critical guards frozen in
`comparative-branch-resolution-terra-luna-v1`.

| Check | Result |
|---|---|
| Four question packets unchanged | Pass by stored SHA-256 |
| Candidate map sources unchanged | Pass by stored SHA-256 |
| Evaluator authority unchanged | Pass by stored SHA-256 |
| Required item IDs unchanged | Pass |
| Critical guard IDs unchanged | Pass |
| Candidate has no private items, guards, references, scores, or judgments | Pass |
| Exact source quotes can be checked by source ID | Pass |
| Fixed fact IDs can be checked against each frozen question | Pass |

The new candidate prompts receive only the frozen question, facts, public
candidate source records, admitted objection, and the two stored candidate
answers. Sol Medium alone receives private evaluator material.
