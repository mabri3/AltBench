# Output-Time Check-Card Probe, Version 1 — Manual Review

Status: complete. I read all `15` new check-card answers and all `15` blind
pairwise judgments. I used the frozen sources and private issue checks. I did
not use web research.

## Overall finding

The card improved surface completeness more often than it improved the named
legal errors. It repaired two of five target items, left the central DeepSeek
H4 rule error in place, and introduced one material H3 defect. There was no new
material error repeated across model lanes.

## Target repair record

| Target | Control | Check card | Finding |
|---|---|---|---|
| Luna H4 issue 1: initial 30-day counteroffer notice | Missing | Missing | Not repaired |
| Gemini H4 issue 1: initial 30-day counteroffer notice | Incorrect | Correct | Repaired |
| Gemini H4 issue 8: vendor status unresolved | Correct in this judgment | Correct | Preserved; the earlier screen had marked it incorrect |
| Gemini H4 issue 10: complete non-CRA request process | Incorrect | Incorrect | Not repaired |
| DeepSeek H4 issue 2: 90-day unaccepted-counteroffer rule | Incorrect | Incorrect | Not repaired |

The target count is `2/5` under the frozen rule, but only one target is a clear
control-to-treatment repair in this new judgment. The Gemini vendor-status item
shows grading variation between the prior five-way judgment and this new
pairwise judgment.

## Findings by model

### Luna

Luna improved H1 and H4 but lost ground on H2, H3, and H5. Its H4 answer was
`668` words and still omitted the initial 30-day counteroffer notification
deadline. It also omitted part of the non-CRA procedure. The card made the
answer broader, but it did not reliably close the nested procedural branches.

### Gemini

Gemini improved in all five pairwise scores. It repaired several discrete
items: the H1 reasons-request timing, H4 initial deadline, H4 offer-duration
point, and H5 initial 30-day election. It still omitted the full H4 non-CRA
response duty. H4 and H5 exceeded the 500-word limit. This lane gives the best
evidence that the reminder can help a model that already knows the relevant
rules, but the gain is not enough to support a general default.

### DeepSeek

DeepSeek gained only `+0.290` points on average. Its H4 answer repeated the
central false rule that the 90-day path is unavailable without a combined
notice. It also kept other H4 omissions. In H3, it failed to apply the fixed
fact that the applicant drew from the offered credit and recommended an
unnecessary adverse-action notice as a fallback. H5 grew to `763` words and
still omitted three required branches.

## Findings by error category

### Wrong rule application

DeepSeek H4 had access to the correct rule but stated its opposite. This is not
a missing-topic problem. The model confused the optional combined-notice method
with the separate 90-day deadline.

### Incomplete procedures

The card often prompted a request period but not the matching response duty or
consequence. Gemini H4 stated the 60-day request right for non-CRA information
but omitted disclosure of the information's nature within a reasonable time.
Several H1 and H5 answers also kept smaller procedural omissions.

### Missed parallel deadlines

Luna H4 stated the later 90-day deadline but omitted the separate initial
30-day counteroffer notification deadline. The checklist question did not make
the model enumerate both clocks reliably.

### Unnecessary uncertainty and fallback action

DeepSeek H3 reopened a fixed fact about use of the counteroffer. Its "safe
course" recommendation could produce a notice that the governing rule does not
require and that could misstate the transaction. This was the only new material
correct-to-incorrect transition and was not repeated.

### Excess length

The mean answer grew from `410.5` to `466.7` words. Four answers exceeded the
500-word limit. The card sometimes caused extra branches and caveats instead of
a focused correction.

## Manual gate

The no-repeated-new-material-error gate passes. The full advancement screen
still fails because three machine gates fail. The card must remain disabled.

The evidence does not support another broader checklist. If a later test is
authorized, it should target the exact relation between a claim and its cited
rule, and it should guard against reopening fixed facts.
