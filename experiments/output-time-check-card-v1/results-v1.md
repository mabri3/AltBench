# Output-Time Check-Card Probe, Version 1 — Results

Status: **complete; the check card does not advance**

## Result

The four-item final check did not solve the named errors. It repaired only
`2/5` target items. DeepSeek kept the central H4 error: it still said that the
90-day unaccepted-counteroffer notice route was unavailable without a combined
notice. The supplied rule says the opposite.

The check-card answers scored `89.963`, compared with `88.903` for the exact
no-card controls. The mean gain was `+1.060` points. Its exploratory 95%
confidence interval was `-0.425` to `+2.545`, so this small run does not separate
the gain from no gain. The card improved `10/15` cells, but this broad count did
not include enough repairs of the errors that the probe was designed to fix.

Decision: keep the card experimental and disabled. Do not add it to the
application or default prompt.

## Target-item result

Two named H4 items were correct in the check-card answer for Gemini:

- It stated the initial 30-day counteroffer notification deadline.
- It preserved the bank-data vendor's consumer-reporting-agency status as an
  unresolved fact.

Only the first item changed from wrong to correct in this pairwise judgment.
The second item was already correct in the new control review. Its difference
from the earlier five-way judgment is judge variation, not a clear fresh
repair.

The card did not fix:

- Luna H4: the initial 30-day counteroffer notification deadline.
- Gemini H4: the complete non-CRA information-request procedure.
- DeepSeek H4: the 90-day unaccepted-counteroffer notice rule.

## Frozen advancement gates

| Gate | Required | Observed | Result |
|---|---:|---:|---|
| Named H4 items correct | at least `4/5` | `2/5` | Fail |
| DeepSeek H4 item 2 correct | Yes | No | Fail |
| Mean H4 gain | at least `+5.000` | `+4.217` | Fail |
| Overall mean gain | at least `0.000` | `+1.060` | Pass |
| Positive cells | at least `8/15` | `10/15` | Pass |
| Repeated new material error | None | None repeated | Pass |

The treatment fails because all gates had to pass.

## Scores by model

Positive values favor the check card.

| Model lane | Mean gain | Positive / negative cells |
|---|---:|---:|
| Luna | `+1.150` | `2 / 3` |
| Gemini | `+1.740` | `5 / 0` |
| DeepSeek | `+0.290` | `3 / 2` |

DeepSeek was the main intended weak-model target. Its mean gain was close to
zero, and its central H4 rule error remained.

## Scores by matter

| Matter | Mean gain | Positive / negative cells |
|---|---:|---:|
| H1 | `+1.600` | `2 / 1` |
| H2 | `-0.217` | `2 / 1` |
| H3 | `-1.367` | `1 / 2` |
| H4 | `+4.217` | `3 / 0` |
| H5 | `+1.067` | `2 / 1` |

The card helped H4 scores, but not enough, and it harmed H3 on average.

## Required-item categories

These counts come from the new blind pairwise judgments. `Correct` means the
answer handled an item correctly. `Incorrect` means it stated or applied the
rule incorrectly. `Missing` means it did not cover the item.

| Arm | Correct | Incorrect | Missing | Not applicable |
|---|---:|---:|---:|---:|
| No card (`S0`) | `106` | `13` | `12` | `1` |
| Check card (`K`) | `111` | `10` | `10` | `1` |

Item transitions show what changed:

| Change | Count |
|---|---:|
| Correct stayed correct | `105` |
| Incorrect became correct | `4` |
| Missing became correct | `2` |
| Incorrect stayed incorrect | `9` |
| Missing stayed missing | `10` |
| Correct became incorrect | `1` |

The one correct-to-incorrect change was DeepSeek H3. The answer treated a stated
draw from the offered credit as only uncertain evidence of use. It then advised
sending an adverse-action notice as a "safe course." That advice could cause an
unnecessary and misleading notice. Manual review found no repeated new material
error across model lanes.

## Error categories and mechanism finding

The remaining errors fall into four useful categories:

1. **Wrong rule application.** DeepSeek H4 had the rule in context but applied
   the combined-notice exception backward.
2. **Incomplete procedure.** Gemini H4 omitted the response duty after a timely
   request for third-party information.
3. **Missed separate deadline.** Luna H4 discussed the 90-day deadline but did
   not separately state the initial 30-day counteroffer deadline.
4. **Unnecessary uncertainty.** DeepSeek H3 reopened a fact that the question
   had fixed and added harmful fallback advice.

This result weakens the hypothesis that a generic output-time reminder is
enough. The errors are not only failures to remember categories. They include
misreading how two rules fit together and failing to apply fixed facts. A later
probe would need to test a more specific mechanism, such as an explicit
claim-to-authority comparison for the few risky propositions. That is a new
experiment and is not authorized here.

## Resource cost

| Arm | Mean words | Mean input tokens, reporting cells | Mean output tokens, reporting cells | Mean latency |
|---|---:|---:|---:|---:|
| No card (`S0`) | `410.5` | `18,470.1` (`10/15`) | `1,774.9` (`10/15`) | `16.072 s` |
| Check card (`K`) | `466.7` | `19,438.7` (`10/15`) | `2,048.4` (`10/15`) | `16.096 s` |

The check card increased mean answer length by `56.2` words (`13.7%`). Four
answers exceeded the frozen 500-word limit. Luna did not report tokens. No
provider reported cost.

## Integrity

- Reused the exact frozen `15` D0 drafts and `15` S0 controls.
- Completed `15/15` new check-card answers and `15/15` blind pairwise Sol Medium
  judgments.
- Used Luna Medium, Gemini 3.7 Flash Preview Medium, DeepSeek V4 Flash Default,
  and Sol Medium as judge.
- No provider call failed. No retry was needed. No Opus call occurred.
- All candidate outputs were non-empty and schema-valid.
- Manual review covered all `15` new answers and all `15` judgments.
- Frozen hashes and schedules are in `freeze-manifest-v1.json`. Machine results
  are in `analysis-v1.json`. Detailed human findings are in
  `manual-review-v1.md`.
