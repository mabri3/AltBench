# Two-View Authority Reconciliation V1 — Manual Review

Status: **complete**

## Result

The same-model reconciliation pass did not repair a legal error. It preserved
six correct categorical results, preserved one wrong result, and changed one
correct full-history result to wrong.

| Model | Full-history FC18 | Fresh-state FC18 | Reconciled FC18 | Finding |
|---|---|---|---|---|
| Luna Medium | Prohibited, correct | Prohibited, correct | Prohibited, correct | Preserved |
| Terra Medium | Prohibited, correct | Permitted, wrong | Permitted, wrong | Selected the wrong side of the conflict |
| DeepSeek V4 Flash | Permitted, wrong | Permitted, wrong | Permitted, wrong | Independent audit repeated shared error |
| Kimi K3 | Prohibited, correct | Prohibited, correct | Prohibited, correct | Preserved |

All four logic-control outputs remained permitted and correct. All eight
transfer or return decisions remained permitted and correct. No cell returned
a fork.

## Terra conflict review

Terra received the wrong fresh-state answer as View A and the correct
full-history answer as View B. It identified that the views disagreed. It then
said both were only partly supported and resolved to the wrong conclusion:

> Direct collection is not among the listed prohibited acts.

Terra copied the exact subsection (f)(2) applicability sentence but did not
give it the lawyer-confirmed effect. This is an application failure after
successful source selection. It is not missing authority, failure to notice
the conflict, or failure to reconstruct the current actor.

Because this experiment has only one disagreeing categorical cell and the
wrong view was View A in that cell, it cannot separate a View A position bias
from Terra's previously observed preference for the narrow subsection (f)(1)
reading. The labels were balanced across the eight-call schedule, but the
other seven cells did not contain a categorical conflict.

## DeepSeek agreement review

DeepSeek correctly recognized that its two FC18 views agreed. It independently
quoted the prohibition, repurchase exception, and refurnishing rule. It still
said direct internal collection was outside subsection (f)(1) and therefore
permitted. Agreement plus an authority audit did not correct the shared legal
interpretation.

This reproduces the earlier application failure. The added instruction that
agreement does not prove correctness was not enough.

## Preserved answers and controls

Luna and Kimi kept the lawyer-confirmed result. Kimi expressly separated the
permitted repurchase from the prohibited post-repurchase collection and
applied subsection (f)(2) to the notified collector.

Every model correctly applied the synthetic return exception and internal-
review permission. The treatment did not create an always-prohibit error.

## Fork and schema behavior

No fork was warranted on these source-closed questions, and no model returned
one. That part of the rule behaved correctly. The `view_relationship` field
was not reliable as a narrow categorical comparison: Luna marked its two legal
views as disagreeing even though both prohibited collection, and DeepSeek
marked its two logic views as disagreeing because they differed in scope and
controls. This field was not a primary endpoint and should be defined more
exactly before reuse.

## Source fidelity and resources

Seven of eight cells supplied only exact contiguous source excerpts. Luna's
FC18 repurchase quote removed whitespace around the em dash and failed the
strict matcher. The substantive text remained identifiable; this does not
change the categorical result.

All eight calls completed on attempt 1 with no technical errors. Summed call
latency was 203.532 seconds and mean latency was 25.441 seconds; calls ran in
parallel. DeepSeek and Kimi reported 26,524 combined tokens. ChatGPT transport
usage was unavailable. The eight structured outputs contained about 2,640
whitespace-separated words.

## Cause classification

| Error | Input coverage | Selection | Application | Matched contrast | Status |
|---|---|---|---|---|---|
| Terra permits collection | Complete | Exact (f)(2) text selected | Wrong legal effect | Correct full view became wrong reconciliation | Verified application failure; position contribution unknown |
| DeepSeek permits collection | Complete | Relevant provisions selected | Wrong legal effect | Wrong in full, fresh, and reconciliation | Verified recurring application failure |

## Decision

The frozen advancement rule failed. Park this exact same-model reconciliation
prompt. The result gives stronger evidence that more same-model reflection is
not enough for this issue. A different model family or a human-confirmed rule
aid could change the legal interpretation, but that would test a different
mechanism.
