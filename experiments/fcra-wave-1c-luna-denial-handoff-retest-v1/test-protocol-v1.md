# Wave 1C Luna denial handoff retest — Test Protocol, Version 1

Status: **frozen**

## Decision question

Does explicit closure of fixed facts and the combined-document handoff restore
Luna's denial quality without more sources or stages?

## Primary hypothesis

The 82.200 result was caused by sticky unresolved fields and a failed
interaction handoff. The repair should remove those three errors and return
the answer near the prior 93-point range.

## Rival hypotheses

| Rival | Different prediction | Discriminating observation |
|---|---|---|
| Luna instability | Similar or new material errors remain | Retest still loses materially |
| Packet topology requires path-local rule | Integration still fails despite explicit closure | Combined issue remains unresolved |
| Judge variation caused the historical gap | Contemporaneous rescoring narrows the answers | Three-way blind scores are close |

## Experimental unit and causal contrast

Run one fresh `chatgpt / gpt-5.6-luna / medium` answer on exact W1C-DENIAL.
Reuse the current legal packets, core prompt, 700-word limit, and eight-call
stage sequence. Change only two configuration rules:

- an express fixed fact cannot survive as an unresolved fact; and
- Comment 9(b)(2)-9 closes the combined-document handoff at integration.

Use one blind `gpt-5.6-sol / medium` call to score the retest, current 82.200
answer, and repaired 93.500 answer independently. The primary endpoint is the
retest's absolute aggregate and five dimensions. The contemporaneous
differences control some judge-call variation. One candidate run gives
direction only.

## Held constants

| Factor | Frozen value |
|---|---|
| Question and facts | Exact current W1C-DENIAL |
| Candidate authority and aids | Exact current Regulation B, FCRA, and interaction packets |
| Candidate | ChatGPT Luna, medium |
| Stage count | 8 |
| Word limit | 700 |
| Judge | Sol, medium; one blind call |
| Rubric | Current seven items, four guards, and five dimensions |

## Failure and stopping rules

Preserve a usable answer without quality retry. A technical no-answer may
retry up to three attempts. Pass the mechanism probe if the retest closes the
combined-document handoff, does not reopen either fixed fact, has no new
material error, and the blind judge prefers it to the current answer. Do not
promote an application change from one run.

Expected resources: 8 candidate calls, 1 final answer, and 1 judge call.

Authorized scope excludes application changes, new sources, new stages,
repeat samples, commits, pushes, deployment, and promotion.
